from openai import OpenAI

from providers.stt.base import STTProvider
from core.config_loader import Config

class WhisperAPIProvider(STTProvider):

    def __init__(self):
        self.client = OpenAI(api_key=Config.api_key("OPENAI_API_KEY"))

    def transcribe(self, wav_path: str, language: str = "en") -> str:
        with open(wav_path, "rb") as f:
            result = self.client.audio.transcriptions.create(
                model="whisper-1",
                file=f,
                language=language,
            )
        return result.text.strip()
