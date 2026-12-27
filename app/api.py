"""The API for the web page. It sends every step while it happens, one JSON object per line."""

import json
import logging
from collections.abc import AsyncIterator

from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from app.chat import chat_agent, chat_exists, chat_settings, start_chat
from app.kit import company_kit
from app.safety import NotAvailable, clear_messages

api = FastAPI(title="Company Researcher")

# When one of these steps of the chain begins, the page shows this text
STAGES = {
    "find_facts": "Researching the company",
    "make_sourced_brief": "Writing the brief",
    "add_questions": "Writing the questions",
}
TOOL_TEXTS = {"search_web": "Searching", "read_page": "Reading"}


class KitRequest(BaseModel):
    company: str = Field(min_length=1, max_length=100)
    role: str = Field(min_length=1, max_length=100)


class ChatRequest(BaseModel):
    chat_id: str
    question: str = Field(min_length=1, max_length=500)


async def run_live(runnable, data: dict, settings: dict | None = None) -> AsyncIterator[dict]:
    """Run a chain or an agent. Give back each step as it starts, and the result at the end.

    astream_events reports everything that happens inside, also in the agent inside the chain.
    We pick only what is interesting for the user.
    """
    result = None
    with clear_messages():
        async for event in runnable.astream_events(data, settings, version="v2"):
            kind, name = event["event"], event["name"]
            if kind == "on_chain_start" and name in STAGES:
                yield {"type": "stage", "text": STAGES[name]}
            elif kind == "on_tool_start" and name in TOOL_TEXTS:
                detail = next(iter(event["data"]["input"].values()), "")
                yield {"type": "tool", "text": TOOL_TEXTS[name], "detail": str(detail)}
            elif kind == "on_chain_end" and not event["parent_ids"]:  # no parent = the whole run
                result = event["data"]["output"]
    yield {"type": "result", "result": result}


def as_lines(events: AsyncIterator[dict]) -> StreamingResponse:
    """Send each event at once, as one line of JSON. A problem becomes an "error" line."""

    async def lines():
        try:
            async for event in events:
                yield json.dumps(event) + "\n"
        except NotAvailable as problem:
            yield json.dumps({"type": "error", "text": str(problem)}) + "\n"
        except Exception:
            logging.exception("The run failed")  # the details stay in the terminal
            yield json.dumps({"type": "error", "text": "Something went wrong. Please try again."}) + "\n"

    return StreamingResponse(lines(), media_type="application/x-ndjson")


@api.post("/kit")
async def kit(request: KitRequest):
    async def events():
        async for event in run_live(company_kit, request.model_dump()):
            if event["type"] == "result":
                done = event["result"]
                event = {
                    "type": "kit",
                    "company": done["company"],
                    "role": done["role"],
                    "brief": done["brief"].model_dump(),
                    "questions": done["questions"].model_dump() if done["questions"] else None,
                    "removed": done["removed"],
                    "chat_id": start_chat(done["company"], done["text"]),
                }
            yield event

    return as_lines(events())


@api.post("/chat")
async def chat(request: ChatRequest):
    async def events():
        if not chat_exists(request.chat_id):
            raise NotAvailable("This chat is gone, because the server was restarted. Research the company again.")
        question = {"messages": [{"role": "user", "content": request.question}]}
        async for event in run_live(chat_agent, question, chat_settings(request.chat_id)):
            if event["type"] == "result":
                event = {"type": "answer", "text": event["result"]["messages"][-1].text}
            yield event

    return as_lines(events())
