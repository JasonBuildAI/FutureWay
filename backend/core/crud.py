
from sqlalchemy.orm import Session
from . import models, schemas
import uuid
from typing import Optional

def get_user(db: Session, user_id: str):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(id=str(uuid.uuid4()), username=user.username)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def create_decision(db: Session, decision: schemas.DecisionCreate):
    db_decision = models.Decision(
        id=str(uuid.uuid4()),
        user_id=decision.user_id,
        content=decision.content,
        age=decision.age,
        city=decision.city,
        personality=decision.personality,
        risk_preference=decision.risk_preference
    )
    db.add(db_decision)
    db.commit()
    db.refresh(db_decision)
    return db_decision

def create_timeline(db: Session, timeline: schemas.TimelineCreate):
    db_timeline = models.Timeline(
        id=str(uuid.uuid4()),
        decision_id=timeline.decision_id,
        success_probability=timeline.success_probability,
        collapse_probability=timeline.collapse_probability,
        summary=timeline.summary
    )
    db.add(db_timeline)
    db.commit()
    db.refresh(db_timeline)
    return db_timeline

def create_timeline_state(db: Session, state: schemas.TimelineStateCreate):
    db_state = models.TimelineState(
        id=str(uuid.uuid4()),
        timeline_id=state.timeline_id,
        branch_type=state.branch_type,
        time_point=state.time_point,
        state_json=state.state_json,
        narrative_text=state.narrative_text
    )
    db.add(db_state)
    db.commit()
    db.refresh(db_state)
    return db_state

def get_timeline(db: Session, timeline_id: str):
    return db.query(models.Timeline).filter(models.Timeline.id == timeline_id).first()

def get_timeline_states(db: Session, timeline_id: str):
    return db.query(models.TimelineState).filter(models.TimelineState.timeline_id == timeline_id).all()
