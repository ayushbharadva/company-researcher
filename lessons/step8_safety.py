"""Step 8: safety. New idea: middleware, our own code inside the agent's loop.

This lesson uses a pretend model, so it is free and always gives the same result.
Run: uv run python -m lessons.step8_safety
"""

from langchain.agents import create_agent
from langchain.messages import AIMessage, HumanMessage, ToolMessage
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel

from app.safety import check_links, keep_chat_short

received = []  # what the pretend model was sent


class PretendModel(GenericFakeChatModel):
    """Says what we tell it to say, and writes down what it was sent."""

    def _generate(self, messages, *args, **kwargs):
        received.append(messages)
        return super()._generate(messages, *args, **kwargs)


def run(answer: str, messages: list) -> list:
    agent = create_agent(
        model=PretendModel(messages=iter([AIMessage(answer)])),
        middleware=[keep_chat_short, check_links],
    )
    return agent.invoke({"messages": messages})["messages"]


def search_round(number: int, result: str) -> list:
    """One finished search in the chat: the model asked, and our tool answered."""
    call = {"name": "search_web", "args": {"query": f"question {number}"}, "id": str(number)}
    return [AIMessage("", tool_calls=[call]), ToolMessage(result, tool_call_id=str(number))]


print("--- 1. The model cites one real link and one invented link")
chat = [HumanMessage("Who are Kavro's competitors?"), *search_round(1, "Rivals: https://kavro.in/rivals")]
answer = "Shelfy https://kavro.in/rivals and Stoko https://kavro.in/rivals-2026"
print("model wrote:", answer)
print("you see:    ", run(answer, chat)[-1].text)

print("\n--- 2. A long chat with 6 old search results")
chat = [HumanMessage("Research about Kavro")]
for number in range(1, 7):
    chat += search_round(number, f"result {number} " + "bla " * 1000)
chat.append(HumanMessage("And their office?"))
saved = run("Pune", chat)
print("model was sent:", [m.text[:9] for m in received[-1] if m.type == "tool"])
print("memory keeps:  ", [m.text[:9] for m in saved if m.type == "tool"])
