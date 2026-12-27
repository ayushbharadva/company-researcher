"""Step 6: join the agent and the chain. New idea: a normal function can be a step in a chain.

Run: uv run --env-file .env python -m lessons.step6_join Zerodha "AI Engineer"
"""

import sys

from app.kit import FACT_LISTS, make_kit
from app.safety import NotAvailable

company = sys.argv[1] if len(sys.argv) > 1 else "Zerodha"
role = sys.argv[2] if len(sys.argv) > 2 else "AI Engineer"

try:
    kit = make_kit(company, role)
except NotAvailable as problem:
    sys.exit(f"Sorry: {problem}")

for name in FACT_LISTS:
    print(f"\n--- {name.replace('_', ' ').capitalize()}")
    for fact in getattr(kit["brief"], name):
        print(f" - {fact.text}  [{fact.source}]")
    if not getattr(kit["brief"], name):
        print(" not found")

if kit["questions"]:
    print("\n--- They may ask")
    print("\n".join(f" - {question}" for question in kit["questions"].they_may_ask))
    print("\n--- You can ask")
    print("\n".join(f" - {question}" for question in kit["questions"].you_can_ask))
else:
    print("\nNo facts found, so no questions.")

print(f"\nFacts removed because their link was not real: {kit['removed']}")
