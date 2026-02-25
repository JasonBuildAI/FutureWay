
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
BASE_URL = "https://api.deepseek.com"

SYSTEM_PROMPT = "你是一个严谨的未来模拟引擎，必须保持现实逻辑与因果一致性，所有输出必须为严格 JSON，不允许输出多余文本。"

class DeepSeekClient:
    def __init__(self):
        self.client = OpenAI(
            api_key=DEEPSEEK_API_KEY,
            base_url=BASE_URL
        )

    async def generate(self, prompt, system_prompt=SYSTEM_PROMPT, temperature=0.7):
        response = self.client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            temperature=temperature,
            max_tokens=2000
        )
        return response.choices[0].message.content
