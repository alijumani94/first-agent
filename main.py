from dotenv import load_dotenv
from agents import Agent, Runner

load_dotenv()

assistant= Agent(
    name= "My Assistant",
    instructions= "You are a helpful assistant"
)

result= Runner.run_sync(
    starting_agent= assistant,
    input= "what is pakistan"
)

print(result.final_output)