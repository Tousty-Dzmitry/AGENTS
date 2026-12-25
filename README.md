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
