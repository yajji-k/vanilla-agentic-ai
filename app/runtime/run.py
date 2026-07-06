from app.agent import Agent
from app.responses import Response

class AgentRuntime:
    def __init__(self) -> None:
        pass

    def run(self, agent: Agent, task: str) -> Response:
        return agent.run(task)