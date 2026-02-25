
from sqlalchemy import Column, String, Text, Integer, Float, DateTime, ForeignKey, Enum, JSON
from sqlalchemy.sql import func
from .database import Base
import enum

class BranchType(str, enum.Enum):
    NORMAL = "normal"
    WORST = "worst"
    BEST = "best"

class TimePoint(str, enum.Enum):
    INITIAL = "initial"
    ONE_MONTH = "1m"
    ONE_YEAR = "1y"
    THREE_YEARS = "3y"
    FIVE_YEARS = "5y"
    TEN_YEARS = "10y"

class MemoryType(str, enum.Enum):
    SHORT_TERM = "short_term"
    LONG_TERM = "long_term"
    EPISODIC = "episodic"
    SEMANTIC = "semantic"

class User(Base):
    __tablename__ = "users"
    id = Column(String(36), primary_key=True)
    username = Column(String(255), unique=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

class Decision(Base):
    __tablename__ = "decisions"
    id = Column(String(36), primary_key=True)
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    content = Column(Text, nullable=False)
    age = Column(Integer)
    city = Column(String(255))
    personality = Column(Text)
    risk_preference = Column(Integer)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Timeline(Base):
    __tablename__ = "timelines"
    id = Column(String(36), primary_key=True)
    decision_id = Column(String(36), ForeignKey("decisions.id"), nullable=False)
    success_probability = Column(Float)
    collapse_probability = Column(Float)
    summary = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Branch(Base):
    __tablename__ = "branches"
    id = Column(String(36), primary_key=True)
    timeline_id = Column(String(36), ForeignKey("timelines.id"), nullable=False)
    branch_type = Column(Enum(BranchType), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class TimelineState(Base):
    __tablename__ = "timeline_states"
    id = Column(String(36), primary_key=True)
    timeline_id = Column(String(36), ForeignKey("timelines.id"), nullable=False)
    branch_type = Column(Enum(BranchType), nullable=False)
    time_point = Column(Enum(TimePoint), nullable=False)
    state_json = Column(JSON, nullable=False)
    narrative_text = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class MemoryEntry(Base):
    __tablename__ = "memory_entries"
    id = Column(String(36), primary_key=True)
    user_id = Column(String(36), ForeignKey("users.id"), nullable=True)
    memory_type = Column(Enum(MemoryType), nullable=False)
    content = Column(JSON, nullable=False)
    importance_score = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    expires_at = Column(DateTime(timezone=True), nullable=True)

class AgentInteraction(Base):
    __tablename__ = "agent_interactions"
    id = Column(String(36), primary_key=True)
    simulation_id = Column(String(36), nullable=False)
    agent_from = Column(String(255), nullable=False)
    agent_to = Column(String(255), nullable=False)
    message_type = Column(String(255), nullable=False)
    content = Column(JSON, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class SimulationMetric(Base):
    __tablename__ = "simulation_metrics"
    id = Column(String(36), primary_key=True)
    timeline_id = Column(String(36), ForeignKey("timelines.id"), nullable=False)
    logical_consistency_score = Column(Float)
    causal_coherence_score = Column(Float)
    narrative_quality_score = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
