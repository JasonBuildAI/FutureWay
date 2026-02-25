
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uuid

app = FastAPI(title="AI Parallel Timeline Simulator API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class DecisionInput(BaseModel):
    content: str
    age: Optional[int] = None
    city: Optional[str] = None
    personality: Optional[str] = None
    risk_preference: Optional[int] = None

class SimulationRequest(BaseModel):
    username: str
    decision: DecisionInput

class SimulationResponse(BaseModel):
    timeline_id: str
    message: str

@app.get("/")
async def root():
    return {"message": "AI Parallel Timeline Simulator API"}

@app.post("/api/simulate", response_model=SimulationResponse)
async def simulate(request: SimulationRequest):
    timeline_id = str(uuid.uuid4())
    return SimulationResponse(
        timeline_id=timeline_id,
        message="Simulation created (demo mode)"
    )

@app.get("/api/timeline/{timeline_id}")
async def get_timeline(timeline_id: str):
    sample_state = {
        "career": {"income": 20000, "position": "创业者", "growthRate": 0.1},
        "finance": {"cash": 80000, "debt": 20000},
        "mental": {"stress": 65, "happiness": 55},
        "relationships": {"familySupport": 70, "socialCircle": 50},
        "riskLevel": 60
    }
    
    timeline = {
        "id": timeline_id,
        "decision_id": str(uuid.uuid4()),
        "success_probability": 75,
        "collapse_probability": 25,
        "summary": "这是一个模拟时间线的总结"
    }
    
    states = []
    branches = ["normal", "worst", "best"]
    time_points = ["initial", "1m", "1y", "3y", "5y", "10y"]
    
    for branch in branches:
        for tp in time_points:
            states.append({
                "id": str(uuid.uuid4()),
                "timeline_id": timeline_id,
                "branch_type": branch,
                "time_point": tp,
                "state_json": sample_state,
                "narrative_text": f"{branch}分支在{tp}时间点的叙述"
            })
    
    return {"timeline": timeline, "states": states}

@app.get("/api/timeline/{timeline_id}/branches")
async def get_timeline_branches(timeline_id: str):
    return {"message": "Branches endpoint"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
