from abc import ABC, abstractmethod

from app.messages import Message
from app.responses import Response

class BaseModel(ABC):
    
    @abstractmethod
    def generate(self, messages: list[Message]) -> Response:
        """Generate a response from a Sequence of messages."""
        pass
        