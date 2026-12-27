"""Step 2: text becomes data. New idea: structured output.

Run: uv run --env-file .env python -m lessons.step2_clean_data
"""

from langchain_core.prompts import ChatPromptTemplate

from app.llm import get_structured_model
from app.schemas import Brief
from lessons.texts import FULL_TEXT, SHORT_TEXT

prompt = ChatPromptTemplate.from_messages([
    ("system", "Use only facts from the text. If something is not there, leave it empty. Never guess."),
    ("human", "{text}"),
])

# The only new line: the model must now answer in the shape of Brief
model = get_structured_model(Brief)

for title, text in [("Full text", FULL_TEXT), ("Short text", SHORT_TEXT)]:
    brief = model.invoke(prompt.invoke({"text": text}))
    print(f"\n--- {title}: we got a {type(brief).__name__}, not a string")
    for field, value in brief:
        print(f"{field}: {value}")
