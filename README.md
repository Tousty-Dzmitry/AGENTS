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

## smolagents_4

`CodeAgent` на той же бесплатной модели `nvidia/nemotron-3.5-super-vl:free`. Инструмент один — `image_generator`: по текстовому описанию он запрашивает картинку у `https://image.pollinations.ai` и возвращает `PIL.Image`. В `instructions` сказано вызвать его до финального ответа. Лимит — `max_steps=2`: каждый шаг это один запрос к модели, внутри шага она может и вызвать инструмент, и передать результат в `final_answer`.

Готовый `m-ric/text-to-image` с `InferenceClientModel` здесь не используется. Модель по умолчанию не поддерживается включёнными провайдерами Hugging Face, а сам инструмент вызывает FLUX.1-schnell и получает 402.

`agent.run(...)` возвращает картинку только если модель передала её в `final_answer`. Если сервис ответил ошибкой (503 или 402) и шаги закончились, результат будет текстом `AgentText`, и у него нет `.save()`. Бесплатный Pollinations нестабилен: тот же запрос может пройти, а следующий — временно отклониться.

### Запуск

```bash
.venv/bin/python smolagents_4/main.py
```

Промпт задаётся в `agent.run(...)`. Картинка сохраняется рядом со скриптом, сейчас в `dragon.png`.

## smolagents_5

Снова `CodeAgent` на той же модели, как в `smolagents_1`, но поиск подключён явно: в `tools` передан `WebSearchTool` (DuckDuckGo). `add_base_tools` не включён, поэтому `visit_webpage` нет — агент опирается на сниппеты поиска и сам пишет код, который их вызывает.

Задача — идеи для роскошной вечеринки в стиле индейцев: оформление, развлечения и кейтеринг. Ответ печатается в консоль.

В файле есть закомментированный второй вариант той же сборки: сначала создаётся `OpenAIModel`, потом она передаётся в `CodeAgent`. Поведение то же, отличается только запись.

### Запуск

```bash
.venv/bin/python smolagents_5/main.py
```

Задача задаётся в `agent.run(...)`.

## smolagents_6

Мультиагентная сборка на той же модели. Два `ToolCallingAgent` подчинены менеджеру `CodeAgent` через `managed_agents`: у каждого свои `name` и `description`, по которым менеджер решает, кого вызвать. Сам менеджер без инструментов, лимит — `max_steps=5`.

`calculator` умеет только `add_numbers` — сложение двух целых. `commentator` умеет только `write_commentary`: по числу пишет, большое оно, среднее или небольшое. Задача — посчитать `25 + 98` и затем попросить комментатора пояснить результат. Ответ печатается в консоль.

В начале файла есть неиспользуемый `CodeAgent` с `WebSearchTool`: он создаётся, но в `run` не передаётся. Закомментированный `InferenceClientModel` и дубли инструментов в запуск не входят.

### Запуск

```bash
.venv/bin/python smolagents_6/main.py
```

Задача задаётся в `manager_agent.run(...)`.
