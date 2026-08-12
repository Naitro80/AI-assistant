import pyttsx3

from providers.tts.base import TTSProvider

class SystemTTSProvider(TTSProvider):

    def __init__(self, rate: int = 190):
        self.rate = rate

    def synthesize(self, text: str, out_path: str) -> str:
        engine = pyttsx3.init()
        engine.setProperty("rate", self.rate)
        engine.save_to_file(text, out_path)
        engine.runAndWait()
        return out_path
