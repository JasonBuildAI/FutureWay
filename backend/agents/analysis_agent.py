
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from .base_agent import BaseAgent
import json
from services.deepseek_client import DeepSeekClient
from orchestration.prompt_engine import PromptEngine

class AnalysisAgent(BaseAgent):
    def __init__(self):
        super().__init__("Analysis", "Analyzes timelines for probabilities and summaries")
        self.llm_client = DeepSeekClient()

    async def process(self, input_data):
        states = input_data["timeline_states"]
        prob_prompt = PromptEngine.probability_prompt(states)
        prob_response = await self.llm_client.generate(prob_prompt)
        
        summary_prompt = PromptEngine.summary_prompt(states)
        summary = await self.llm_client.generate(summary_prompt)
        
        try:
            probabilities = json.loads(prob_response)
            return {
                "success_probability": probabilities.get("success_probability", 50),
                "collapse_probability": probabilities.get("collapse_probability", 50),
                "summary": summary
            }
        except json.JSONDecodeError:
            return {
                "success_probability": 50,
                "collapse_probability": 50,
                "summary": summary
            }
