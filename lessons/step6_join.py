"""Step 6: join the agent and the chain. New idea: a normal function can be a step in a chain.

Run: uv run --env-file .env python -m lessons.step6_join Zerodha
"""

import sys

from app.report import FACT_LISTS, make_report
from app.safety import NotAvailable

company = sys.argv[1] if len(sys.argv) > 1 else "Zerodha"

try:
    report = make_report(company)
except NotAvailable as problem:
    sys.exit(f"Sorry: {problem}")

for name in FACT_LISTS:
    print(f"\n--- {name.replace('_', ' ').capitalize()}")
    for fact in getattr(report["brief"], name):
        print(f" - {fact.text}  [{fact.source}]")
    if not getattr(report["brief"], name):
        print(" not found")

print(f"\nFacts removed because their link was not real: {report['removed']}")
