"""Step 5: the agent. New idea: create_agent repeats "ask → run tool" until it is done.

Run: uv run --env-file .env python -m lessons.step5_agent Zerodha
"""

import sys

from app.agent import research
from app.cache import calls

company = sys.argv[1] if len(sys.argv) > 1 else "Zerodha"

# One call. Everything we did by hand in step 4 happens inside, as many times as needed
result = research(company)

print("--- What it did")
for message in result["messages"]:
    for call in getattr(message, "tool_calls", []):
        print(f"{call['name']}: {list(call['args'].values())[0]}")

print("\n--- What it found")
print(result["messages"][-1].text)

replies = sum(message.type == "ai" for message in result["messages"])
print(f"\n--- Asked the model {replies} times and the web {calls['web']} times, "
      f"used saved results {calls['saved']} times")
