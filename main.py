from app.config.settings import get_settings
from app.runtime.run import AgentRuntime
from app.agent import Agent
from app.models import GeminiModel

def main():
    runtime = AgentRuntime()
    
    model = GeminiModel()
    
    agent = Agent(
        name="basic agent", 
        instructions="You are a Helpfull assistant",
        model=model
    )
    
    result = runtime.run(
        agent=agent, 
        task="Say Hello."
    )
    
    print("runtime result: ", result)


if __name__ == "__main__":
    main()
