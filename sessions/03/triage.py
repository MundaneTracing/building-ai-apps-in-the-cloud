"""Triage a file of customer complaints and report how well it went.

    python triage.py --limit 20                           # triage the first 20 complaints
    python triage.py --report data/model_results_500.csv  # print the report for a finished run

Each request carries ten complaints. Answers are cached, so a second run is free.
"""
import argparse
import csv
import json
import os

from bootcamp import ask

CATEGORIES = ["delivery", "order_status", "product_fault", "returns_refunds", "other"]
URGENCIES = ["urgent", "normal"]
BATCH = 10

PROMPT = """You sort customer messages for a home-goods retailer. Some are in Spanish.
For each numbered message choose one category from: {categories}.
Choose one urgency: urgent (waiting makes the problem worse, or someone is at risk) or normal.
Reply with JSON only: a list with one object per message, like
[{{"id": 1, "category": "delivery", "urgency": "normal"}}]

MESSAGES:
{messages}"""


def load(path):
    """Read a CSV file into a list of dictionaries."""
    with open(path, encoding="utf-8") as file:
        return list(csv.DictReader(file))


def triage_batch(batch):
    """Send up to ten complaints in one request. Returns (records, cost in dollars)."""
    messages = "\n".join(f"{number}. {row['text']}" for number, row in enumerate(batch, start=1))
    answer = ask(PROMPT.format(categories=", ".join(CATEGORIES), messages=messages), cache=True)
    try:
        records = json.loads(answer.text)
    except json.JSONDecodeError:
        return [], answer.cost
    good = [record for record in records
            if isinstance(record, dict) and record.get("category") in CATEGORIES and record.get("urgency") in URGENCIES]
    return good, answer.cost


def run(rows, limit):
    """Triage the first `limit` rows. Every row gets a result, even when the model's answer was unusable."""
    rows = rows[:limit]
    results, cost = [], 0.0
    for start in range(0, len(rows), BATCH):
        batch = rows[start:start + BATCH]
        try:
            records, spent = triage_batch(batch)
        except RuntimeError as error:
            print(f"Rows {start + 1} to {start + len(batch)} failed: {error}")
            records, spent = [], 0.0
        cost += spent
        by_number = {}
        for record in records:
            try:
                by_number[int(record["id"])] = record
            except (KeyError, TypeError, ValueError):
                pass
        for number, row in enumerate(batch, start=1):
            record = by_number.get(number)
            results.append({
                "id": row["id"],
                "category": row["category"],
                "urgency": row["urgency"],
                "model_category": record["category"] if record else "",
                "model_urgency": record["urgency"] if record else "",
                "status": "ok" if record else "failed",
            })
        print(f"{len(results)} of {len(rows)} done")
    return results, cost


def save(results, path):
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)


def report(results, cost=None):
    done = [row for row in results if row["status"] == "ok"]
    failed = len(results) - len(done)
    print(f"\nComplaints:        {len(results)}")
    print(f"Failed:            {failed}")
    if not done:
        return
    category = sum(row["model_category"] == row["category"] for row in done) / len(done)
    urgency = sum(row["model_urgency"] == row["urgency"] for row in done) / len(done)
    urgent = [row for row in done if row["urgency"] == "urgent"]
    caught = sum(row["model_urgency"] == "urgent" for row in urgent)
    print(f"Category accuracy: {category:.1%}")
    print(f"Urgency accuracy:  {urgency:.1%}")
    print(f"Urgent caught:     {caught} of {len(urgent)}")
    if cost is not None:
        print(f"Cost of this run:  ${cost:.4f}")
    print("\nAccuracy by category")
    for name in CATEGORIES:
        rows = [row for row in done if row["category"] == name]
        if rows:
            share = sum(row["model_category"] == name for row in rows) / len(rows)
            print(f"  {name:16} {share:.0%}  of {len(rows)}")


def main():
    parser = argparse.ArgumentParser(description="Triage customer complaints.")
    parser.add_argument("--input", default="data/complaints_500.csv")
    parser.add_argument("--limit", type=int, default=20, help="how many complaints to triage")
    parser.add_argument("--output", default="outputs/triage_results.csv")
    parser.add_argument("--report", help="print the report for an existing results file and stop")
    args = parser.parse_args()
    if args.report:
        if not os.path.exists(args.report):
            print(f"{args.report} is not there yet. Make it with:\n  python triage.py --limit 500 --output {args.report}")
            return
        report(load(args.report))
        return
    results, cost = run(load(args.input), args.limit)
    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    save(results, args.output)
    report(results, cost)
    print(f"\nResults saved to {args.output}")


if __name__ == "__main__":
    main()
