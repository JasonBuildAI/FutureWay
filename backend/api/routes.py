
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.database import get_db
from core import crud, schemas
from services.simulation_service import SimulationService
import uuid

router = APIRouter()
simulation_service = SimulationService()

@router.post("/simulate", response_model=schemas.SimulationResponse)
async def simulate(request: schemas.SimulationRequest, db: Session = Depends(get_db)):
    user = crud.get_user_by_username(db, request.username)
    if not user:
        user = crud.create_user(db, schemas.UserCreate(username=request.username))
    
    decision_data = schemas.DecisionCreate(
        user_id=user.id,
        content=request.decision.content,
        age=request.decision.age,
        city=request.decision.city,
        personality=request.decision.personality,
        risk_preference=request.decision.risk_preference
    )
    decision = crud.create_decision(db, decision_data)

    simulation_result = await simulation_service.run_simulation({
        "age": request.decision.age or 25,
        "city": request.decision.city or "北京",
        "personality": request.decision.personality or "乐观",
        "risk_preference": request.decision.risk_preference or 50,
        "decision": request.decision.content
    })

    timeline = crud.create_timeline(db, schemas.TimelineCreate(
        decision_id=decision.id,
        success_probability=simulation_result["success_probability"],
        collapse_probability=simulation_result["collapse_probability"],
        summary=simulation_result["summary"]
    ))

    for branch_type, states in [
        ("normal", simulation_result["normal"]),
        ("worst", simulation_result["worst"]),
        ("best", simulation_result["best"])
    ]:
        for state_data in states:
            crud.create_timeline_state(db, schemas.TimelineStateCreate(
                timeline_id=timeline.id,
                branch_type=branch_type,
                time_point=state_data["time_point"],
                state_json=state_data["state"],
                narrative_text=""
            ))

    return schemas.SimulationResponse(
        timeline_id=timeline.id,
        message="Simulation completed successfully"
    )

@router.get("/timeline/{timeline_id}")
def get_timeline(timeline_id: str, db: Session = Depends(get_db)):
    timeline = crud.get_timeline(db, timeline_id)
    if not timeline:
        raise HTTPException(status_code=404, detail="Timeline not found")
    states = crud.get_timeline_states(db, timeline_id)
    return {"timeline": timeline, "states": states}

@router.get("/timeline/{timeline_id}/branches")
def get_timeline_branches(timeline_id: str, db: Session = Depends(get_db)):
    states = crud.get_timeline_states(db, timeline_id)
    branches = {}
    for state in states:
        if state.branch_type not in branches:
            branches[state.branch_type] = []
        branches[state.branch_type].append(state)
    return branches
