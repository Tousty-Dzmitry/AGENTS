from smolagents import CodeAgent, ToolCallingAgent, InferenceClientModel, tool
import os
from smolagents import OpenAIModel, ToolCallingAgent, WebSearchTool




# Модель (замените на свою конфигурацию)
# model = InferenceClientModel(model_id="Qwen/Qwen2.5-72B-Instruct")
# Сначала создаём модель отдельно
model = OpenAIModel(
    model_id="nvidia/nemotron-3.5-super-vl:free",
    api_base="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)
agent = CodeAgent(tools=[WebSearchTool()], model=model)





# Инструмент: простое сложение
# @tool
# def add_numbers(a: int, b: int) -> int:
#     """Вычисляет сумму двух целых чисел."""
#     return a + b
@tool
def add_numbers(a: int, b: int) -> int:
    """Вычисляет сумму двух целых чисел.

    Args:
        a: Первое целое число.
        b: Второе целое число.
    """
    return a + b

@tool
def write_commentary(result: int) -> str:
    """Генерирует комментарий по результату вычисления.

    Args:
        result: Числовой результат, для которого нужно написать комментарий.
    """
    if result > 100:
        return f"Результат равен {result}, это довольно большое число."
    elif result > 10:
        return f"Результат равен {result}, среднее значение."
    else:
        return f"Результат равен {result}, небольшое число."


#
# # Инструмент: генерация комментария
# @tool
# def write_commentary(result: int) -> str:
#     """Генерирует комментарий по результату вычисления."""
#     if result > 100:
#         return f"Результат равен {result}, это довольно большое число."
#     elif result > 10:
#         return f"Результат равен {result}, среднее значение."
#     else:
#         return f"Результат равен {result}, небольшое число."

# Агент-вычислитель: только считает
calculator_agent = ToolCallingAgent(
    tools=[add_numbers],
    model=model,
    name="calculator",
    description="Отвечает за математические вычисления. Вызывайте этого агента, когда нужно выполнить сложение."
)

# Агент-комментатор: только пишет комментарии
commentator_agent = ToolCallingAgent(
    tools=[write_commentary],
    model=model,
    name="commentator",
    description="Отвечает за написание комментария по результату вычисления. Вызывайте этого агента, когда нужно сгенерировать текстовое пояснение."
)

# Агент-менеджер: координирует двух подчинённых агентов
manager_agent = CodeAgent(
    tools=[],
    model=model,
    managed_agents=[calculator_agent, commentator_agent],
    max_steps=5,
)

# Запуск
result = manager_agent.run(
    "Вычислите 25 + 98, затем попросите комментатора написать комментарий к результату."
)
print(result)