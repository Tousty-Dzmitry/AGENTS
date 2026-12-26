# AGENTS

Небольшие эксперименты с агентами.

## smolagents_1

Кодовый агент на [smolagents](https://github.com/huggingface/smolagents). Модель — `nvidia/nemotron-3.5-super-vl:free` через [OpenRouter](https://openrouter.ai) (OpenAI-совместимый API).

Агент получает задачу, пишет Python-код и выполняет его локально. Из коробки подключены `web_search` (DuckDuckGo) и `visit_webpage`. Свои инструменты добавляются списком в `tools`.

### Запуск

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env   # указать OPENROUTER_API_KEY
.venv/bin/python smolagents_1/main.py
```

Задача задаётся в вызове `agent.run(...)` в `smolagents_1/main.py`.

## smolagents_2

Тот же `CodeAgent` и та же модель, но со своими инструментами для вечеринки в поместье Уэйнов: `suggest_menu`, `catering_service_tool` и `superhero_party_theme_generator`. Базовые `web_search` и `visit_webpage` подключаются через `add_base_tools=True`, поэтому в `tools` их нет.

Модель сама решает, какой инструмент вызвать. Чтобы она использовала свои, а не только поиск, в `instructions` прямо сказано вызвать все три до ответа, а задача просит тему, меню и кейтеринг. За один шаг агент может вызвать несколько инструментов и сохранить результаты в переменных. Лимит — `max_steps=10`.

### Запуск

```bash
.venv/bin/python smolagents_2/main.py
```

## smolagents_3

`ToolCallingAgent` на той же модели. В отличие от кодового агента модель не пишет Python: на каждом шаге она возвращает JSON с именем инструмента и аргументами, а библиотека вызывает функцию сама. За шаг — один вызов.

Инструмент один — `WebSearchTool` (DuckDuckGo). Задача — найти музыкальные рекомендации для вечеринки в поместье Уэйнов. `InferenceClientModel` без явного `model_id` здесь не используется: модель по умолчанию не поддерживается включёнными провайдерами Hugging Face.

### Запуск

```bash
.venv/bin/python smolagents_3/main.py
```
