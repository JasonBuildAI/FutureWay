
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from .base_agent import BaseAgent
import json
from services.deepseek_client import DeepSeekClient
from orchestration.prompt_engine import PromptEngine

class WorstCaseAgent(BaseAgent):
    def __init__(self):
        super().__init__("WorstCase", "Generates worst-case timeline branches")
        self.llm_client = DeepSeekClient()

    async def process(self, input_data):
        prompt = PromptEngine.worst_case_prompt(
            previous_state=input_data["previous_state"],
            time_delta=input_data["time_delta"]
        )
        response = await self.llm_client.generate(prompt)
        try:
            return json.loads(response)
        except json.JSONDecodeError:
            return input_data["previous_state"]
