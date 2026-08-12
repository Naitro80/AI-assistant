from typing import List, Dict

from openai import OpenAI

from providers.ai.base import AIProvider
from core.config_loader import Config

class OpenAIProvider(AIProvider):

    def __init__(self, model: str):
        self.client = OpenAI(api_key=Config.api_key("OPENAI_API_KEY"))
        self.model = model

    def reply(self, messages: List[Dict[str, str]], system_prompt: str) -> str:
        full_messages = [{"role": "system", "content": system_prompt}] + messages
        response = self.client.chat.completions.create(
            model=self.model,
            messages=full_messages,
        )
        return response.choices[0].message.content.strip()
