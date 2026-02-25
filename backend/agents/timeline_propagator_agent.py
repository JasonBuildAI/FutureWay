
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from .base_agent import BaseAgent
import json
from services.deepseek_client import DeepSeekClient
from orchestration.prompt_engine import PromptEngine

class TimelinePropagatorAgent(BaseAgent):
    def __init__(self):
        super().__init__("TimelinePropagator", "Propagates timeline state through time")
        self.llm_client = DeepSeekClient()

    async def process(self, input_data):
        prompt = PromptEngine.timeline_propagation_prompt(
            previous_state=input_data["previous_state"],
            time_delta=input_data["time_delta"],
            personality=input_data["personality"]
        )
        response = await self.llm_client.generate(prompt)
        try:
            return json.loads(response)
        except json.JSONDecodeError:
            return input_data["previous_state"]
