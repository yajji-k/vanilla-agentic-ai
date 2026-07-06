from app.messages import Message, MessageRole
from app.models import BaseModel
from app.responses import Response

class Agent:
    def __init__(
        self,
        name: str,
        instructions: str,
        model: BaseModel,
    ) -> None:
        self.name = name
        self.instructions = instructions
        self.model = model

    def run(self, task: str) -> Response:
        messages = [
            Message(
                role=MessageRole.SYSTEM,
                content=self.instructions
            ),
            Message(
                role=MessageRole.USER,
                content=task
            ),
        ]

        return self.model.generate(messages)