from openai import OpenAI

from providers.tts.base import TTSProvider
from core.config_loader import Config

class OpenAITTSProvider(TTSProvider):
    def __init__(self, voice: str = "alloy"):
        self.client = OpenAI(api_key=Config.api_key("OPENAI_API_KEY"))
        self.voice = voice

    def synthesize(self, text: str, out_path: str) -> str:
        response = self.client.audio.speech.create(
            model="tts-1",
            voice=self.voice,
            input=text,
        )
        response.stream_to_file(out_path)
        return out_path
