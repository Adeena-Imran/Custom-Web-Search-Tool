
from config import config
from agents import Agent, Runner
from tool import search_web



agent = Agent(
    name = "General Assistance",
    instructions = "You are a helpful Assistant. You can answer the questions by searching the web.",
    tools=[search_web]

  
)

response = Runner.run_sync(
    agent, 
    input = input("Enter your question:"), 
    run_config = config

)

print(response.final_output)



