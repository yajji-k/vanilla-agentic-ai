from dataclasses import dataclass

@dataclass(slots=True,frozen=True)
class Response:
    content: str