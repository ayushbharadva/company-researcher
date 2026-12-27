"""Step 1: one model call. New ideas: prompt, model, message.

Run: uv run --env-file .env python -m lessons.step1_model_call Zerodha
"""

import sys

from langchain_core.prompts import ChatPromptTemplate

from app.llm import get_model

company = sys.argv[1] if len(sys.argv) > 1 else "Zerodha"

# 1. Prompt: a reusable message with a blank, {company}
prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain companies in simple words. Answer in 2 short lines."),
    ("human", "What does {company} do?"),
])

# 2. Fill the blank. The result is a list of messages, ready for any model
messages = prompt.invoke({"company": company})
print("--- What we send")
for message in messages.to_messages():
    print(f"{message.type}: {message.content}")

# 3. Send the same messages to two models. Only the name changes
for name in ["groq:openai/gpt-oss-20b", "groq:openai/gpt-oss-120b"]:
    answer = get_model(name).invoke(messages)
    print(f"\n--- {name}")
    print(answer.text)
    print("tokens used:", answer.usage_metadata["total_tokens"])
