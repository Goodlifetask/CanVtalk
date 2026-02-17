"""
WebSocket manager for real-time messaging.
"""
from fastapi import WebSocket, WebSocketDisconnect
from typing import Dict, List, Set
import json
import asyncio
from datetime import datetime
import uuid

from models import MessageRole


class ConnectionManager:
    """Manage WebSocket connections for real-time mediation."""
    
    def __init__(self):
        # session_id -> {user_id -> WebSocket}
        self.active_connections: Dict[str, Dict[str, WebSocket]] = {}
        # user_id -> Set of session_ids they're connected to
        self.user_sessions: Dict[str, Set[str]] = {}
    
    async def connect(self, websocket: WebSocket, session_id: str, user_id: str):
        """
        Accept and register a new WebSocket connection.
        
        Args:
            websocket: WebSocket connection
            session_id: Mediation session ID
            user_id: User ID
        """
        await websocket.accept()
        
        # Add to active connections
        if session_id not in self.active_connections:
            self.active_connections[session_id] = {}
        
        self.active_connections[session_id][user_id] = websocket
        
        # Track user's sessions
        if user_id not in self.user_sessions:
            self.user_sessions[user_id] = set()
        self.user_sessions[user_id].add(session_id)
        
        # Notify other party that user connected
        await self.broadcast_to_session(
            session_id,
            {
                "type": "user_connected",
                "user_id": user_id,
                "timestamp": datetime.utcnow().isoformat(),
            },
            exclude_user=user_id,
        )
    
    def disconnect(self, session_id: str, user_id: str):
        """
        Remove a WebSocket connection.
        
        Args:
            session_id: Mediation session ID
            user_id: User ID
        """
        if session_id in self.active_connections:
            if user_id in self.active_connections[session_id]:
                del self.active_connections[session_id][user_id]
            
            # Clean up empty session
            if not self.active_connections[session_id]:
                del self.active_connections[session_id]
        
        # Remove from user sessions
        if user_id in self.user_sessions:
            self.user_sessions[user_id].discard(session_id)
            if not self.user_sessions[user_id]:
                del self.user_sessions[user_id]
    
    async def send_personal_message(self, message: Dict, websocket: WebSocket):
        """
        Send a message to a specific WebSocket connection.
        
        Args:
            message: Message data
            websocket: Target WebSocket
        """
        await websocket.send_json(message)
    
    async def send_to_user(self, session_id: str, user_id: str, message: Dict):
        """
        Send a message to a specific user in a session.
        
        Args:
            session_id: Mediation session ID
            user_id: Target user ID
            message: Message data
        """
        if session_id in self.active_connections:
            if user_id in self.active_connections[session_id]:
                websocket = self.active_connections[session_id][user_id]
                await self.send_personal_message(message, websocket)
    
    async def broadcast_to_session(
        self, 
        session_id: str, 
        message: Dict,
        exclude_user: str = None,
    ):
        """
        Broadcast a message to all users in a session.
        
        Args:
            session_id: Mediation session ID
            message: Message data
            exclude_user: Optional user ID to exclude from broadcast
        """
        if session_id in self.active_connections:
            for user_id, websocket in self.active_connections[session_id].items():
                if user_id != exclude_user:
                    await self.send_personal_message(message, websocket)
    
    async def send_typing_indicator(
        self, 
        session_id: str, 
        user_id: str, 
        is_typing: bool
    ):
        """
        Send typing indicator to other party.
        
        Args:
            session_id: Mediation session ID
            user_id: User who is typing
            is_typing: True if typing, False if stopped
        """
        await self.broadcast_to_session(
            session_id,
            {
                "type": "typing_indicator",
                "user_id": user_id,
                "is_typing": is_typing,
                "timestamp": datetime.utcnow().isoformat(),
            },
            exclude_user=user_id,
        )
    
    async def send_ai_response_stream(
        self,
        session_id: str,
        chunks: List[str],
    ):
        """
        Stream AI response chunks to all users in session.
        
        Args:
            session_id: Mediation session ID
            chunks: List of response chunks
        """
        message_id = str(uuid.uuid4())
        
        # Send start marker
        await self.broadcast_to_session(
            session_id,
            {
                "type": "ai_response_start",
                "message_id": message_id,
                "timestamp": datetime.utcnow().isoformat(),
            }
        )
        
        # Stream chunks
        for chunk in chunks:
            await self.broadcast_to_session(
                session_id,
                {
                    "type": "ai_response_chunk",
                    "message_id": message_id,
                    "chunk": chunk,
                }
            )
            await asyncio.sleep(0.01)  # Small delay for smooth streaming
        
        # Send end marker
        await self.broadcast_to_session(
            session_id,
            {
                "type": "ai_response_end",
                "message_id": message_id,
                "timestamp": datetime.utcnow().isoformat(),
            }
        )
    
    async def send_screenshot_alert(self, session_id: str, user_id: str):
        """
        Alert both parties when screenshot is detected.
        
        Args:
            session_id: Mediation session ID
            user_id: User who took screenshot
        """
        await self.broadcast_to_session(
            session_id,
            {
                "type": "screenshot_detected",
                "user_id": user_id,
                "message": "Screenshot detected. Remember: this conversation is private and confidential.",
                "timestamp": datetime.utcnow().isoformat(),
            }
        )
    
    def get_session_users(self, session_id: str) -> List[str]:
        """
        Get list of connected user IDs for a session.
        
        Args:
            session_id: Mediation session ID
            
        Returns:
            List of user IDs
        """
        if session_id in self.active_connections:
            return list(self.active_connections[session_id].keys())
        return []
    
    def is_user_connected(self, session_id: str, user_id: str) -> bool:
        """
        Check if a user is connected to a session.
        
        Args:
            session_id: Mediation session ID
            user_id: User ID
            
        Returns:
            True if connected
        """
        return (
            session_id in self.active_connections and
            user_id in self.active_connections[session_id]
        )


# Global connection manager
connection_manager = ConnectionManager()
