from app.models import BaseModel

class Agent:
    def __init__(
        self, 
        name: str, 
        instructions: str,
        model: BaseModel) -> None:
        self.name = name
        self.instructions = instructions
        self.model = model
        