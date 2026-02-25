
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from .base_agent import BaseAgent
import json
from services.deepseek_client import DeepSeekClient
from orchestration.prompt_engine import PromptEngine

class StateModelerAgent(BaseAgent):
    def __init__(self):
        super().__init__("StateModeler", "Generates initial structured state models")
        self.llm_client = DeepSeekClient()

    async def process(self, input_data):
        prompt = PromptEngine.initial_state_prompt(
            age=input_data["age"],
            city=input_data["city"],
            personality=input_data["personality"],
            risk_preference=input_data["risk_preference"],
            decision=input_data["decision"]
        )
        response = await self.llm_client.generate(prompt)
        try:
            return json.loads(response)
        except json.JSONDecodeError:
            return {}
