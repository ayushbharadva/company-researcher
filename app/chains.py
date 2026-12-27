"""The chain: text about a company → brief → interview questions."""

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

from app.llm import get_structured_model
from app.schemas import Brief, Questions

brief_prompt = ChatPromptTemplate.from_messages([
    ("system", "Use only facts from the text. If something is not there, leave it empty. Never guess."),
    ("human", "{text}"),
])
questions_prompt = ChatPromptTemplate.from_messages([
    ("system", "You prepare a candidate for an interview. Use the company brief. "
               "Use simple words, and never state a fact that is not in the brief. "
               "Always fill in both lists: 3 questions they may ask, and 3 questions the candidate can ask."),
    ("human", "Role: {role}\n\nCompany brief: {brief}"),
])

# Two small chains. "|" means: give the output of the left side to the right side
make_brief = brief_prompt | get_structured_model(Brief)
make_questions = questions_prompt | get_structured_model(Questions)

# The full chain. It starts with {"text", "role"}, and each step adds one more key:
#   {"text", "role"} → + "brief" → + "questions"
interview_kit = (
    RunnablePassthrough.assign(brief=make_brief)
    | RunnablePassthrough.assign(questions=make_questions)
)
