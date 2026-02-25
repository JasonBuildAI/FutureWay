
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime
from enum import Enum

class BranchType(str, Enum):
    NORMAL = "normal"
    WORST = "worst"
    BEST = "best"

class TimePoint(str, Enum):
    INITIAL = "initial"
    ONE_MONTH = "1m"
    ONE_YEAR = "1y"
    THREE_YEARS = "3y"
    FIVE_YEARS = "5y"
    TEN_YEARS = "10y"

class MemoryType(str, Enum):
    SHORT_TERM = "short_term"
    LONG_TERM = "long_term"
    EPISODIC = "episodic"
    SEMANTIC = "semantic"

class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class DecisionBase(BaseModel):
    content: str
    age: Optional[int] = None
    city: Optional[str] = None
    personality: Optional[str] = None
    risk_preference: Optional[int] = None

class DecisionCreate(DecisionBase):
    user_id: str

class Decision(DecisionBase):
    id: str
    user_id: str
    created_at: datetime

    class Config:
        from_attributes = True

class TimelineBase(BaseModel):
    decision_id: str
    success_probability: Optional[float] = None
    collapse_probability: Optional[float] = None
    summary: Optional[str] = None

class TimelineCreate(TimelineBase):
    pass

class Timeline(TimelineBase):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True

class TimelineStateBase(BaseModel):
    timeline_id: str
    branch_type: BranchType
    time_point: TimePoint
    state_json: Dict[str, Any]
    narrative_text: Optional[str] = None

class TimelineStateCreate(TimelineStateBase):
    pass

class TimelineState(TimelineStateBase):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True

class SimulationRequest(BaseModel):
    username: str
    decision: DecisionBase

class SimulationResponse(BaseModel):
    timeline_id: str
    message: str
