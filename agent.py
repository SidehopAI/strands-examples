import os
from strands import Agent, tool
from strands.models.openai import OpenAIModel

model = OpenAIModel(
    client_args={
        "api_key": os.environ["SIDEHOP_API_KEY"],
        "base_url": "https://api.sidehop.com/v1",
    },
    model_id="glm-5.3",
    params={"max_tokens": 1024},
)


@tool
def word_count(text: str) -> int:
    """Count the words in a piece of text."""
    return len(text.split())


agent = Agent(model=model, tools=[word_count])
agent("How many words are in this sentence? Use the tool.")
