"""Step 9: the real API and the real page, but with a pretend model and pretend web pages.

It is free and needs no keys. Use it to try the page, or to change it.
Run: uv run python -m lessons.step9_pretend_server
Words to try in the company name or a question: "limit" shows an error, "unknown" finds nothing.
In a question also: "table" answers with a table and a picture. The page must not load the picture.
"""

import time

import uvicorn
from langchain.messages import AIMessage
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.outputs import ChatGeneration, ChatResult
from langchain_core.runnables import RunnableLambda

import app.llm
import app.tools
from app.safety import NotAvailable
from app.schemas import Fact, Questions, SourcedBrief

ABOUT, BLOG, NEWS = "https://kavro.example/about", "https://kavro.example/blog/stack", "https://news.example/kavro-pune"
PAGES = f"About Kavro\n{ABOUT}\nTech blog\n{BLOG}\nNews\n{NEWS}\nRivals\nhttps://news.example/rivals"


class PretendModel(BaseChatModel):
    """Asks for a few tools, then answers. It never thinks."""

    @property
    def _llm_type(self):
        return "pretend"

    def bind_tools(self, tools, **kwargs):
        return self

    def _generate(self, messages, *args, **kwargs):
        time.sleep(0.8)  # so you can see the steps appear one by one
        last_question = max(i for i, message in enumerate(messages) if message.type == "human")
        question = messages[last_question].text
        rounds = sum(message.type == "tool" for message in messages[last_question:])
        if "limit" in question.lower():
            raise NotAvailable("Today's free Groq requests for this model are used up. The next one is free in 14m24s.")
        research = "Research this company" in question
        plan = (
            [("search_web", "query", "Kavro company"), ("search_web", "query", "Kavro tech stack"),
             ("read_page", "url", BLOG), ("search_web", "query", "Kavro news")]
            if research else [("search_web", "query", "Kavro competitors")]
        )
        if rounds < len(plan):
            name, argument, value = plan[rounds]
            call = {"name": name, "args": {argument: value}, "id": f"{len(messages)}"}
            reply = AIMessage("", tool_calls=[call])
        elif research:
            reply = AIMessage("not found" if "unknown" in question.lower() else "Findings about Kavro")
        elif "unknown" in question.lower():
            reply = AIMessage("not found")
        elif "table" in question.lower():
            reply = AIMessage(
                "| Rival | What they offer | Source |\n|---|---|---|\n"
                "| **Shelfy** | Stock tools for large supermarkets | https://news.example/rivals |\n"
                "| **Stoko** | A free plan for small shops | https://news.example/rivals |\n\n"
                "![picture](https://news.example/rivals)"
            )
        else:
            reply = AIMessage(
                "Kavro has two main rivals:\n\n"
                "- **Shelfy** sells to large supermarkets【https://news.example/rivals】\n"
                "- **Stoko** has a free plan【https://invented.example/stoko】\n\n"
                "The second link is invented on purpose, so you can see our check at work."
            )
        return ChatResult(generations=[ChatGeneration(message=reply)])


def pretend_structured_model(schema):
    def answer(prompt):
        time.sleep(1.2)
        if schema is Questions:
            return Questions(
                they_may_ask=["How would you warn a shop before its stock expires?",
                              "How do you design an API with FastAPI and PostgreSQL?",
                              "How would you test an AI feature before shop owners use it?"],
                you_can_ask=["What will the new Pune office work on?",
                             "How do you measure if KavroOrder orders the right amount?",
                             "What is the hardest part of working with small shops?"],
            )
        if "not found" in prompt.to_string():
            return SourcedBrief(name="Unknown", what_they_do=[], products=[], tech_stack=[], recent_news=[])
        return SourcedBrief(
            name="Kavro",
            what_they_do=[Fact(text="Helps small shops in India stop losing money on expired stock.", source=ABOUT)],
            products=[Fact(text="KavroShelf warns shops before items expire.", source=ABOUT),
                      Fact(text="KavroOrder reorders what sells.", source=ABOUT),
                      Fact(text="This fact has an invented link, so it must not appear.", source="https://invented.example")],
            tech_stack=[Fact(text=name, source=BLOG) for name in ("Python", "FastAPI", "PostgreSQL", "React Native")],
            recent_news=[Fact(text="Opened a second office in Pune in March 2026.", source=NEWS)],
        )

    return RunnableLambda(answer)


# Swap the parts that cost something. This must happen before app.api is loaded
app.llm.get_model = lambda *args, **kwargs: PretendModel()
app.llm.get_structured_model = pretend_structured_model
app.tools.saved_or_fetch = lambda kind, key, fetch: PAGES

import app.kit  # noqa: E402

app.kit.saved_or_fetch = lambda kind, key, fetch: fetch()  # never save pretend findings

from app.api import api  # noqa: E402

if __name__ == "__main__":
    uvicorn.run(api, host="127.0.0.1", port=8001)
