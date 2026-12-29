import os
from pathlib import Path

from dotenv import load_dotenv
from PIL import Image
from smolagents import OpenAIModel, ToolCallingAgent, CodeAgent

load_dotenv()

MAX_SIDE = 768


def load_image(path: Path) -> Image.Image:
    """Shrink photos before sending them: the raw files are too large for the vision API."""
    image = Image.open(path).convert("RGB")
    image.thumbnail((MAX_SIDE, MAX_SIDE))
    return image


image_dir = Path(__file__).parent
images = [
    load_image(image_dir / "joker.png"),
    load_image(image_dir / "joker-2.png"),
    load_image(image_dir / "Batman.png"),
]

# CodeAgent does not look at photos itself. It is told to write Python,
# and the interpreter cannot see the images passed to agent.run().
# ToolCallingAgent can describe them and call final_answer directly.
agent = CodeAgent(
    tools=[],
    model=OpenAIModel(
        # nvidia/nemotron-3.5-super-vl:free currently returns 503 on images:
        # "content safety screening is temporarily unavailable".
        model_id="particle-ai/particle-1:free",
        api_base="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENROUTER_API_KEY"],
    ),
    instructions=(
        "The user message contains the photos. Describe only what is visible in those images. "
        "Do not claim that no images were provided. Do not search the web. "
        "Return the description with the final_answer tool."
    ),
    max_steps=3,
)

response = agent.run(
    """
    Опиши картинку Batman.
    """,
    images=images,
)
print(response)
