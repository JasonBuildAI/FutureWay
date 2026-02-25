
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.state_modeler_agent import StateModelerAgent
from agents.timeline_propagator_agent import TimelinePropagatorAgent
from agents.worst_case_agent import WorstCaseAgent
from agents.best_case_agent import BestCaseAgent
from agents.narrative_agent import NarrativeAgent
from agents.analysis_agent import AnalysisAgent
from memory.short_term_memory import ShortTermMemory
from memory.long_term_memory import LongTermMemory
from memory.episodic_memory import EpisodicMemory
from memory.semantic_memory import SemanticMemory

class SimulationService:
    def __init__(self):
        self.state_modeler = StateModelerAgent()
        self.timeline_propagator = TimelinePropagatorAgent()
        self.worst_case = WorstCaseAgent()
        self.best_case = BestCaseAgent()
        self.narrative = NarrativeAgent()
        self.analysis = AnalysisAgent()

        self.short_term_memory = ShortTermMemory()
        self.long_term_memory = LongTermMemory()
        self.episodic_memory = EpisodicMemory()
        self.semantic_memory = SemanticMemory()

        self.time_points = ["1m", "1y", "3y", "5y", "10y"]

    async def run_simulation(self, user_data):
        initial_state = await self.state_modeler.process(user_data)

        self.short_term_memory.add({"type": "initial_state", "data": initial_state}, importance=1.0)
        self.episodic_memory.add({"event": "initial_state_generated", "state": initial_state}, event_type="simulation_event", importance=0.9)

        normal_states = [{"time_point": "initial", "state": initial_state}]
        worst_states = [{"time_point": "initial", "state": initial_state}]
        best_states = [{"time_point": "initial", "state": initial_state}]

        for tp in self.time_points:
            prev_normal = normal_states[-1]["state"]
            normal_next = await self.timeline_propagator.process({
                "previous_state": prev_normal,
                "time_delta": tp,
                "personality": user_data["personality"]
            })
            normal_states.append({"time_point": tp, "state": normal_next})

            prev_worst = worst_states[-1]["state"]
            worst_next = await self.worst_case.process({
                "previous_state": prev_worst,
                "time_delta": tp
            })
            worst_states.append({"time_point": tp, "state": worst_next})

            prev_best = best_states[-1]["state"]
            best_next = await self.best_case.process({
                "previous_state": prev_best,
                "time_delta": tp
            })
            best_states.append({"time_point": tp, "state": best_next})

        all_states = normal_states + worst_states + best_states
        analysis = await self.analysis.process({"timeline_states": [s["state"] for s in all_states]})

        result = {
            "normal": normal_states,
            "worst": worst_states,
            "best": best_states,
            "success_probability": analysis["success_probability"],
            "collapse_probability": analysis["collapse_probability"],
            "summary": analysis["summary"]
        }

        self.long_term_memory.add({"type": "simulation_result", "data": result}, importance=0.8)

        return result
