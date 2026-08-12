from abc import ABC, abstractmethod
from typing import List, Dict

class AIProvider(ABC):

    @abstractmethod
    def reply(self, messages: List[Dict[str, str]], system_prompt: str) -> str:

        raise NotImplementedError
