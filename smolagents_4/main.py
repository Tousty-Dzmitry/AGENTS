import os
from io import BytesIO
from urllib.parse import quote

import requests
from dotenv import load_dotenv
from PIL import Image
from smolagents import CodeAgent, OpenAIModel, Tool

# Старый вариант не доходит до генерации картинки:
# InferenceClientModel() берёт Qwen/Qwen3-Next-80B-A3B-Thinking, и Hugging Face
# отвечает, что модель не поддерживается включёнными провайдерами.
# Сам инструмент m-ric/text-to-image вызывает FLUX.1-schnell и получает 402 Payment Required.
#
# from smolagents import load_tool, CodeAgent, InferenceClientModel
#
# image_generation_tool = load_tool(
#     "m-ric/text-to-image",
#     trust_remote_code=True
# )
#
# agent = CodeAgent(
#     tools=[image_generation_tool],
#     model=InferenceClientModel()
# )
#
# agent.run("Generate an image of a luxurious superhero-themed party at Wayne Manor with made-up superheros.")

load_dotenv()


class TextToImageTool(Tool):
    name = "image_generator"
    description = "Creates an image from a text prompt and returns it."
    inputs = {
        "prompt": {
            "type": "string",
            "description": "A detailed description of the image to generate.",
        }
    }
    output_type = "image"

    def forward(self, prompt: str) -> Image.Image:
        url = f"https://image.pollinations.ai/prompt/{quote(prompt)}?width=1024&height=1024&nologo=true"
        response = requests.get(url, timeout=120)
        response.raise_for_status()
        return Image.open(BytesIO(response.content))


agent = CodeAgent(
    tools=[TextToImageTool()],
    model=OpenAIModel(
        model_id="nvidia/nemotron-3.5-super-vl:free",
        api_base="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENROUTER_API_KEY"],
    ),
    instructions="Generate the requested image by calling image_generator before the final answer.",
    max_steps=2,
)

image = agent.run(
    "a dragon in the sky"
)

output_path = os.path.join(os.path.dirname(__file__), "dragon.png")
image.save(output_path)
print(output_path)

