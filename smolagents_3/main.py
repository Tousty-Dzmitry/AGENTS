import os

from dotenv import load_dotenv
from smolagents import OpenAIModel, ToolCallingAgent, WebSearchTool

load_dotenv()

agent = ToolCallingAgent(
    tools=[WebSearchTool()],
    model=OpenAIModel(
        model_id="nvidia/nemotron-3.5-super-vl:free",
        api_base="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENROUTER_API_KEY"],
    ),
)

agent.run("Search for the best music recommendations for a party at the Wayne's mansion.")