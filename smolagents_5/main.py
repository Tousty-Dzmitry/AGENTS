from smolagents import CodeAgent, DuckDuckGoSearchTool, InferenceClientModel

import os

from dotenv import load_dotenv
from smolagents import OpenAIModel, ToolCallingAgent, WebSearchTool




# Инициализация инструмента поиска
search_tool = DuckDuckGoSearchTool()

# Инициализация модели


agent = CodeAgent(
    tools=[WebSearchTool()],
    model=OpenAIModel(
        model_id="nvidia/nemotron-3.5-super-vl:free",
        api_base="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENROUTER_API_KEY"],
    ),
)
"""
# Или можно использовать такую запись
# Сначала создаём модель отдельно
model = OpenAIModel(
    model_id="nvidia/nemotron-3.5-super-vl:free",
    api_base="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)

# Затем передаём её агенту
agent = CodeAgent(tools=[WebSearchTool()], model=model)
"""

# Пример использования
response = agent.run(
    "Поиск идей для роскошной вечеринки в стиле индейцы, включая оформление, развлечения и кейтеринг."
)
print(response)