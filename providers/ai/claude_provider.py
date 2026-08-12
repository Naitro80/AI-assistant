from typing import List, Dict

from anthropic import Anthropic

from providers.ai.base import AIProvider
from core.config_loader import Config

class ClaudeProvider(AIProvider):
    def __init__(self, model: str):
        self.client = Anthropic(api_key=Config.api_key("ANTHROPIC_API_KEY"))
        self.model = model

    def reply(self, messages: List[Dict[str, str]], system_prompt: str) -> str:
        response = self.client.messages.create(
            model=self.model,
            max_tokens=600,
            system=system_prompt,
            messages=messages,
        )
        return "".join(block.text for block in response.content if block.type == "text").strip()
