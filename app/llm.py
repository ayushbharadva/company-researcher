"""The one place where we choose the AI model."""

import os

from langchain.chat_models import init_chat_model

# "provider:model". Change this text to switch model. Nothing else has to change.
# Or for one run only: MODEL=groq:openai/gpt-oss-20b uv run ...
MODEL = os.getenv("MODEL", "groq:openai/gpt-oss-120b")


def get_model(name: str = MODEL):
    # temperature 0 = steady answers, less random
    # max_retries = wait and try again when Groq says "too many requests"
    return init_chat_model(name, temperature=0, max_retries=5)


def get_structured_model(schema):
    """A model that answers in the shape of `schema`, not in free text.

    We tested the options. This one was the most reliable: see docs/5-chains.md.
    """
    return get_model().with_structured_output(schema, method="json_schema", strict=True)
