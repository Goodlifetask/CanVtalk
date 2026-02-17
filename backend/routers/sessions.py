"""
Mediation session API endpoints.
"""
from fastapi import APIRouter, Depends, HTTPException, status, WebSocket, WebSocketDisconnect
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_
from pydantic import BaseModel
from typing import List
from datetime import datetime
import uuid
import secrets

from database import get_db
from models import User, MediationSession, SessionStatus, ConflictType, Message, MessageRole, Agreement
from auth import auth_service
from websocket_manager import connection_manager
from execution.ai_mediator import ai_mediator
from execution.escalation_detector import escalation_detector
from execution.encryption import encryption_service

router = APIRouter()


# Pydantic schemas
class SessionCreate(BaseModel):
    story: str


class SessionJoin(BaseModel):
    invite_code: str
    story: str


class SessionResponse(BaseModel):
    id: uuid.UUID
    status: SessionStatus
    conflict_type: ConflictType | None
    severity_score: int
    invite_code: str
    created_at: datetime
    started_at: datetime | None

    class Config:
        from_attributes = True


class MessageCreate(BaseModel):
    content: str


class MessageResponse(BaseModel):
    id: uuid.UUID
    role: MessageRole
    content: str
    created_at: datetime

    class Config:
        from_attributes = True


@router.post("/sessions", response_model=SessionResponse, status_code=status.HTTP_201_CREATED)
async def create_session(
    session_data: SessionCreate,
    current_user: User = Depends(auth_service.get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Create a new mediation session."""
    # Check freemium limits
    if current_user.subscription_tier == "free":
        if current_user.sessions_this_month >= 2:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Free tier limit reached. Upgrade to premium for unlimited sessions.",
            )
    
    # Generate invite code
    invite_code = secrets.token_urlsafe(8)
    
    # Encrypt story
    session_key = encryption_service.generate_session_key()
    encrypted_story = encryption_service.encrypt(session_data.story, session_key)
    
    # Create session
    new_session = MediationSession(
        initiator_id=current_user.id,
        invite_code=invite_code,
        initiator_story=encrypted_story,
        status=SessionStatus.PENDING,
    )
    
    db.add(new_session)
    
    # Update user's session count
    current_user.sessions_this_month += 1
    
    await db.commit()
    await db.refresh(new_session)
    
    return new_session


@router.post("/sessions/join", response_model=SessionResponse)
async def join_session(
    join_data: SessionJoin,
    current_user: User = Depends(auth_service.get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Join an existing mediation session."""
    # Find session by invite code
    result = await db.execute(
        select(MediationSession).where(MediationSession.invite_code == join_data.invite_code)
    )
    session = result.scalar_one_or_none()
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Session not found",
        )
    
    if session.participant_id is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Session already has a participant",
        )
    
    if session.initiator_id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot join your own session",
        )
    
    # Encrypt participant story
    session_key = encryption_service.generate_session_key()
    encrypted_story = encryption_service.encrypt(join_data.story, session_key)
    
    # Update session
    session.participant_id = current_user.id
    session.participant_story = encrypted_story
    session.status = SessionStatus.STORY_COLLECTION
    session.started_at = datetime.utcnow()
    
    await db.commit()
    
    # Run AI analysis
    # Decrypt stories for AI processing
    initiator_story = encryption_service.decrypt(session.initiator_story, session_key)
    participant_story = encrypted_story  # Already have plaintext
    
    # Detect conflict type
    conflict_type = await ai_mediator.detect_conflict_type(initiator_story, join_data.story)
    session.conflict_type = conflict_type
    
    # Calculate severity
    severity_score, analysis = await escalation_detector.analyze_severity(
        initiator_story, join_data.story, []
    )
    session.severity_score = severity_score
    
    # Generate summaries and solutions
    summaries = await ai_mediator.summarize_perspectives(initiator_story, join_data.story)
    session.ai_summary = str(summaries)
    
    common_ground = await ai_mediator.find_common_ground(initiator_story, join_data.story)
    session.common_ground = common_ground
    
    solutions = await ai_mediator.generate_solutions(initiator_story, join_data.story, conflict_type)
    session.suggested_solutions = solutions
    
    # Update status
    session.status = SessionStatus.ACTIVE
    
    await db.commit()
    await db.refresh(session)
    
    return session


@router.get("/sessions", response_model=List[SessionResponse])
async def get_user_sessions(
    current_user: User = Depends(auth_service.get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get all sessions for current user."""
    result = await db.execute(
        select(MediationSession).where(
            or_(
                MediationSession.initiator_id == current_user.id,
                MediationSession.participant_id == current_user.id,
            )
        ).order_by(MediationSession.created_at.desc())
    )
    sessions = result.scalars().all()
    return sessions


@router.get("/sessions/{session_id}", response_model=SessionResponse)
async def get_session(
    session_id: uuid.UUID,
    current_user: User = Depends(auth_service.get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get a specific session."""
    result = await db.execute(
        select(MediationSession).where(MediationSession.id == session_id)
    )
    session = result.scalar_one_or_none()
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Session not found",
        )
    
    # Verify user is part of session
    if session.initiator_id != current_user.id and session.participant_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this session",
        )
    
    return session


@router.websocket("/sessions/{session_id}/ws")
async def websocket_endpoint(
    websocket: WebSocket,
    session_id: uuid.UUID,
    token: str,
    db: AsyncSession = Depends(get_db),
):
    """WebSocket endpoint for real-time mediation."""
    # Authenticate user from token
    try:
        payload = auth_service.decode_token(token)
        user_id = uuid.UUID(payload.get("sub"))
    except Exception:
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        return
    
    # Verify session access
    result = await db.execute(
        select(MediationSession).where(MediationSession.id == session_id)
    )
    session = result.scalar_one_or_none()
    
    if not session or (session.initiator_id != user_id and session.participant_id != user_id):
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        return
    
    # Connect to WebSocket
    await connection_manager.connect(websocket, str(session_id), str(user_id))
    
    try:
        while True:
            # Receive message
            data = await websocket.receive_json()
            message_type = data.get("type")
            
            if message_type == "message":
                # User message
                content = data.get("content")
                
                # Save to database (encrypted)
                session_key = encryption_service.generate_session_key()
                encrypted_content = encryption_service.encrypt(content, session_key)
                
                new_message = Message(
                    session_id=session_id,
                    user_id=user_id,
                    role=MessageRole.USER,
                    content=encrypted_content,
                )
                db.add(new_message)
                await db.commit()
                
                # Broadcast to other user
                await connection_manager.broadcast_to_session(
                    str(session_id),
                    {
                        "type": "message",
                        "role": "user",
                        "user_id": str(user_id),
                        "content": content,
                        "timestamp": datetime.utcnow().isoformat(),
                    },
                    exclude_user=str(user_id),
                )
                
                # Generate AI response
                # TODO: Implement AI response logic
                
            elif message_type == "typing":
                # Typing indicator
                is_typing = data.get("is_typing", False)
                await connection_manager.send_typing_indicator(
                    str(session_id),
                    str(user_id),
                    is_typing,
                )
            
            elif message_type == "screenshot":
                # Screenshot detected
                await connection_manager.send_screenshot_alert(
                    str(session_id),
                    str(user_id),
                )
    
    except WebSocketDisconnect:
        connection_manager.disconnect(str(session_id), str(user_id))
