
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from .base_agent import BaseAgent
from services.deepseek_client import DeepSeekClient
from orchestration.prompt_engine import PromptEngine

class NarrativeAgent(BaseAgent):
    def __init__(self):
        super().__init__("Narrative", "Generates narrative descriptions for states")
        self.llm_client = DeepSeekClient()

    async def process(self, input_data):
        prompt = PromptEngine.narrative_prompt(
            state=input_data["state"],
            time_point=input_data["time_point"]
        )
        narrative = await self.llm_client.generate(prompt)
        return {"narrative": narrative}
