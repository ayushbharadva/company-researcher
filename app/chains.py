"""The chain: text about a company → brief."""

from langchain_core.prompts import ChatPromptTemplate

from app.llm import get_structured_model
from app.schemas import Brief

brief_prompt = ChatPromptTemplate.from_messages([
    ("system", "Use only facts from the text. If something is not there, leave it empty. Never guess."),
    ("human", "{text}"),
])

# "|" means: give the output of the left side to the right side
make_brief = brief_prompt | get_structured_model(Brief)
