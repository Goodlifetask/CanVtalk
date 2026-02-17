"""
Database models for Amicable platform.
"""
from sqlalchemy import (
    Column, String, Integer, DateTime, Boolean, Text, 
    ForeignKey, Enum, JSON, Float, Index
)
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
import enum
from database import Base


class UserRole(str, enum.Enum):
    """User role types."""
    USER = "user"
    THERAPIST = "therapist"
    ADMIN = "admin"


class SubscriptionTier(str, enum.Enum):
    """Subscription tier types."""
    FREE = "free"
    PREMIUM = "premium"
    THERAPIST = "therapist"


class SessionStatus(str, enum.Enum):
    """Mediation session status."""
    PENDING = "pending"  # Waiting for other party
    STORY_COLLECTION = "story_collection"  # Collecting individual stories
    ACTIVE = "active"  # Active mediation
    PAUSED = "paused"  # Temporarily paused
    COMPLETED = "completed"  # Successfully completed
    ESCALATED = "escalated"  # Escalated to therapist
    CANCELLED = "cancelled"  # Cancelled by user(s)


class ConflictType(str, enum.Enum):
    """Types of conflicts."""
    INTERPERSONAL = "interpersonal"
    FINANCIAL = "financial"
    BOUNDARIES = "boundaries"
    COMMUNICATION = "communication"
    FAMILY = "family"
    ROMANTIC = "romantic"
    ROOMMATE = "roommate"
    WORKPLACE = "workplace"
    FRIENDSHIP = "friendship"
    OTHER = "other"


class MessageRole(str, enum.Enum):
    """Message sender role."""
    USER = "user"
    AI_MEDIATOR = "ai_mediator"
    SYSTEM = "system"


class User(Base):
    """User account model."""
    __tablename__ = "users"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=True)
    role = Column(Enum(UserRole), default=UserRole.USER, nullable=False)
    subscription_tier = Column(Enum(SubscriptionTier), default=SubscriptionTier.FREE, nullable=False)
    
    # OAuth
    google_id = Column(String(255), unique=True, nullable=True, index=True)
    apple_id = Column(String(255), unique=True, nullable=True, index=True)
    
    # Subscription
    stripe_customer_id = Column(String(255), unique=True, nullable=True)
    subscription_expires_at = Column(DateTime, nullable=True)
    sessions_this_month = Column(Integer, default=0, nullable=False)
    
    # Metadata
    is_active = Column(Boolean, default=True, nullable=False)
    is_verified = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    last_login_at = Column(DateTime, nullable=True)
    
    # Relationships
    sessions_initiated = relationship("MediationSession", foreign_keys="MediationSession.initiator_id", back_populates="initiator")
    sessions_joined = relationship("MediationSession", foreign_keys="MediationSession.participant_id", back_populates="participant")
    messages = relationship("Message", back_populates="user")
    insights = relationship("BehavioralInsight", back_populates="user")


class MediationSession(Base):
    """Mediation session between two parties."""
    __tablename__ = "mediation_sessions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # Participants
    initiator_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    participant_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)  # Null until accepted
    
    # Session details
    status = Column(Enum(SessionStatus), default=SessionStatus.PENDING, nullable=False)
    conflict_type = Column(Enum(ConflictType), nullable=True)
    severity_score = Column(Integer, default=0, nullable=False)  # 0-10 scale
    
    # Stories (encrypted)
    initiator_story = Column(Text, nullable=True)  # Encrypted JSON
    participant_story = Column(Text, nullable=True)  # Encrypted JSON
    
    # AI-generated content
    ai_summary = Column(Text, nullable=True)
    common_ground = Column(JSON, nullable=True)  # List of common ground points
    suggested_solutions = Column(JSON, nullable=True)  # List of compromise solutions
    
    # Session management
    invite_code = Column(String(50), unique=True, nullable=False, index=True)
    started_at = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)
    escalated_at = Column(DateTime, nullable=True)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    initiator = relationship("User", foreign_keys=[initiator_id], back_populates="sessions_initiated")
    participant = relationship("User", foreign_keys=[participant_id], back_populates="sessions_joined")
    messages = relationship("Message", back_populates="session", cascade="all, delete-orphan")
    insights = relationship("BehavioralInsight", back_populates="session", cascade="all, delete-orphan")
    escalation_logs = relationship("EscalationLog", back_populates="session", cascade="all, delete-orphan")
    agreements = relationship("Agreement", back_populates="session", cascade="all, delete-orphan")
    
    __table_args__ = (
        Index("idx_session_status", "status"),
        Index("idx_session_participants", "initiator_id", "participant_id"),
    )


class Message(Base):
    """Messages in a mediation session."""
    __tablename__ = "messages"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(UUID(as_uuid=True), ForeignKey("mediation_sessions.id"), nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)  # Null for AI/system messages
    
    # Message content (encrypted)
    role = Column(Enum(MessageRole), nullable=False)
    content = Column(Text, nullable=False)  # Encrypted
    
    # Screenshot tracking
    screenshot_attempts = Column(Integer, default=0, nullable=False)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    
    # Relationships
    session = relationship("MediationSession", back_populates="messages")
    user = relationship("User", back_populates="messages")
    
    __table_args__ = (
        Index("idx_message_session_created", "session_id", "created_at"),
    )


class BehavioralInsight(Base):
    """AI-generated behavioral insights for users."""
    __tablename__ = "behavioral_insights"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(UUID(as_uuid=True), ForeignKey("mediation_sessions.id"), nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    
    # Insights
    communication_patterns = Column(JSON, nullable=True)  # Analysis of communication style
    emotional_triggers = Column(JSON, nullable=True)  # Identified triggers
    suggestions = Column(JSON, nullable=True)  # Actionable suggestions
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    session = relationship("MediationSession", back_populates="insights")
    user = relationship("User", back_populates="insights")


class EscalationLog(Base):
    """Log of session escalations to therapists."""
    __tablename__ = "escalation_logs"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(UUID(as_uuid=True), ForeignKey("mediation_sessions.id"), nullable=False)
    
    # Escalation details
    severity_score = Column(Integer, nullable=False)
    reason = Column(Text, nullable=False)  # Why it was escalated
    detected_issues = Column(JSON, nullable=True)  # List of detected issues (abuse, violence, etc.)
    
    # Therapist referral
    therapist_contacted = Column(Boolean, default=False, nullable=False)
    therapist_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    session = relationship("MediationSession", back_populates="escalation_logs")


class Agreement(Base):
    """Mutual accountability agreements and legal disclaimers."""
    __tablename__ = "agreements"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(UUID(as_uuid=True), ForeignKey("mediation_sessions.id"), nullable=False)
    
    # Agreement type
    agreement_type = Column(String(50), nullable=False)  # "legal_disclaimer", "mutual_accountability"
    
    # Content
    agreement_text = Column(Text, nullable=False)
    
    # Signatures
    initiator_signed = Column(Boolean, default=False, nullable=False)
    initiator_signed_at = Column(DateTime, nullable=True)
    initiator_signature = Column(String(255), nullable=True)  # Electronic signature
    
    participant_signed = Column(Boolean, default=False, nullable=False)
    participant_signed_at = Column(DateTime, nullable=True)
    participant_signature = Column(String(255), nullable=True)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    session = relationship("MediationSession", back_populates="agreements")


class ScreenshotLog(Base):
    """Log of screenshot attempts for accountability."""
    __tablename__ = "screenshot_logs"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(UUID(as_uuid=True), ForeignKey("mediation_sessions.id"), nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    
    # Screenshot details
    screen_name = Column(String(100), nullable=False)  # Which screen was screenshotted
    detection_method = Column(String(50), nullable=False)  # How it was detected
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    
    __table_args__ = (
        Index("idx_screenshot_session_user", "session_id", "user_id"),
    )
