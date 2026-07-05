from app.agent import Agent
from app.runtime import AgentRuntime


def test_runtime_executes_agent() -> None:
    runtime = AgentRuntime()

    agent = Agent(
        name="Test Agent",
        instructions="Testing"
    )

    result = runtime.run(agent, "Hello")

    assert "Test Agent" in result
    assert "Hello" in result