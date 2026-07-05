from app.config.settings import get_settings
from app.agent import Agent


class AgentRuntime:
    def __init__(self) -> None:
        self.settings = get_settings()

    def run(self, agent: Agent, task: str) -> str:
        prompt = f"{agent.instructions}\n\nUser: {task}"

        return agent.model.generate(prompt)