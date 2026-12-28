"""Step 3: join the steps. New ideas: the | operator, and keeping earlier results.

Run: uv run --env-file .env python -m lessons.step3_chain
"""

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

from app.chains import make_brief
from app.llm import get_model
from lessons.texts import FULL_TEXT

summary_prompt = ChatPromptTemplate.from_template(
    "Explain this company to a friend in one short sentence. Use only this brief: {brief}"
)
make_summary = summary_prompt | get_model()

# --- Version 1: simple, but the brief gets lost
simple_chain = make_brief | make_summary

result = simple_chain.invoke({"text": FULL_TEXT})
print("--- Version 1 gives back only the summary:", result.text)

# --- Version 2: every step adds a key, so nothing is lost
#   {"text"} → + "brief" → + "summary"
full_chain = RunnablePassthrough.assign(brief=make_brief) | RunnablePassthrough.assign(summary=make_summary)

result = full_chain.invoke({"text": FULL_TEXT})
print("\n--- Version 2 gives back:", list(result))
print("\nTech stack:", result["brief"].tech_stack)
print("\nSummary:", result["summary"].text)
