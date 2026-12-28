"""Step 7: follow-up chat. New idea: memory.

Run: uv run --env-file .env python -m lessons.step7_chat Zerodha
Try: "Who are their competitors?"
Then type "new" and ask the same question. The new chat doesn't know who "they" are.
"""

import sys

from app.chat import ask, start_chat
from app.report import find_facts
from app.safety import NotAvailable, clear_messages

company = sys.argv[1] if len(sys.argv) > 1 else "Zerodha"

print(f"Researching {company}. This can take a minute...")
try:
    with clear_messages():
        findings = find_facts({"company": company})["text"]
except NotAvailable as problem:
    sys.exit(f"Sorry: {problem}")
chat_id = start_chat(company, findings)
print('Ready. Ask a question. "new" starts an empty chat, "exit" stops.')

while (question := input("\nYou: ").strip()) not in ("exit", ""):
    if question == "new":
        chat_id = start_chat()
        print("A new chat, with an empty memory.")
        continue
    try:
        print("\nAnswer:", ask(chat_id, question))
    except NotAvailable as problem:
        print("\nSorry:", problem)
