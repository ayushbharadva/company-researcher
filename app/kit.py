"""The full flow: company and role → agent finds facts → chain makes the brief and the questions."""

from langchain_core.runnables import RunnableLambda, RunnablePassthrough

from app.agent import research
from app.cache import saved_or_fetch
from app.chains import brief_prompt, make_questions
from app.llm import get_structured_model
from app.safety import clear_messages, links_seen, same_link
from app.schemas import SourcedBrief

FACT_LISTS = ["what_they_do", "products", "tech_stack", "recent_news"]

make_sourced_brief = (brief_prompt | get_structured_model(SourcedBrief)).with_config(
    run_name="make_sourced_brief"  # a name, so the page can show when this step starts
)


def find_facts(job: dict) -> dict:
    """The agent, as one step of the chain. Adds "text" (its findings) and "links" (pages it saw)."""

    def run_agent() -> dict:
        messages = research(job["company"])["messages"]
        return {"text": messages[-1].text, "links": sorted(links_seen(messages))}

    # Saved for 7 days, so trying the chain again doesn't run the agent again
    return job | saved_or_fetch("findings", job["company"], run_agent)


def check_sources(job: dict) -> dict:
    """Keep only facts whose link the agent really saw. This is plain Python, so it can't be fooled."""
    brief = job["brief"]
    kept = {name: [fact for fact in getattr(brief, name) if same_link(fact.source) in job["links"]]
            for name in FACT_LISTS}
    removed = sum(len(getattr(brief, name)) - len(kept[name]) for name in FACT_LISTS)
    return job | {"brief": brief.model_copy(update=kept), "removed": removed}


def add_questions(job: dict) -> dict:
    """No facts means no questions. Otherwise the model would invent a company to ask about."""
    has_facts = any(getattr(job["brief"], name) for name in FACT_LISTS)
    return job | {"questions": make_questions.invoke(job) if has_facts else None}


# The agent, the chain and our own functions are all joined with the same "|"
company_kit = (
    RunnableLambda(find_facts)
    | RunnablePassthrough.assign(brief=make_sourced_brief)
    | check_sources
    | add_questions
)


def make_kit(company: str, role: str) -> dict:
    """Run everything and wait for the result. The page uses app/api.py, which shows live steps."""
    with clear_messages():
        return company_kit.invoke({"company": company, "role": role})
