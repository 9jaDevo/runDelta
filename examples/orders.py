"""Two ways to aggregate the same orders. Run from the repository root."""

import csv
import json
import sys
from collections import Counter
from pathlib import Path

if len(sys.argv) != 2 or sys.argv[1] not in ("before", "after"):
    raise SystemExit("Usage: python examples/orders.py before|after")

output = Path("demo-output")
output.mkdir(exist_ok=True)
customers = range(300)
orders = [(i * 17) % 300 for i in range(120_000)]

if sys.argv[1] == "before":
    totals = {customer: orders.count(customer) for customer in customers}
    passes = len(customers)
    print("Scanning orders once per customer")
else:
    totals = Counter(orders)
    passes = 1
    print("Counting all orders in one pass")

with (output / "totals.csv").open("w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["customer", "orders"])
    writer.writerows(sorted(totals.items()))

metrics = {"orders": sum(totals.values()), "customers": len(totals), "passes": passes}
(output / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
print(f"Processed {len(orders)} orders")
