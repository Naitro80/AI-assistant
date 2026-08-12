from abc import ABC, abstractmethod

class STTProvider(ABC):
    @abstractmethod
    def transcribe(self, wav_path: str, language: str = "en") -> str:

        raise NotImplementedError
