import os

from dotenv import load_dotenv
from smolagents import CodeAgent, OpenAIModel

load_dotenv()

agent = CodeAgent(
    tools=[],
    model=OpenAIModel(
        model_id="nvidia/nemotron-3.5-super-vl:free",
        api_base="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENROUTER_API_KEY"],
    ),
    add_base_tools=True,
)

print(agent.run("найди рецепт торта напалеона"))
