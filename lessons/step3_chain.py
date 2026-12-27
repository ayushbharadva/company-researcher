"""Step 3: join the steps. New ideas: the | operator, and keeping earlier results.

Run: uv run --env-file .env python -m lessons.step3_chain
"""

from langchain_core.prompts import ChatPromptTemplate

from app.chains import interview_kit, make_brief
from app.llm import get_structured_model
from app.schemas import Questions
from lessons.texts import FULL_TEXT

# --- Version 1: simple, but the brief gets lost
simple_prompt = ChatPromptTemplate.from_template("Write interview questions for this company: {brief}")
simple_chain = make_brief | simple_prompt | get_structured_model(Questions)

result = simple_chain.invoke({"text": FULL_TEXT})
print("--- Version 1 gives back only:", type(result).__name__)

# --- Version 2: every step adds a key, so nothing is lost
result = interview_kit.invoke({"text": FULL_TEXT, "role": "AI Engineer"})
print("\n--- Version 2 gives back:", list(result))
print("\nTech stack:", result["brief"].tech_stack)
print("\nThey may ask:")
for question in result["questions"].they_may_ask:
    print(" -", question)
print("\nYou can ask:")
for question in result["questions"].you_can_ask:
    print(" -", question)
