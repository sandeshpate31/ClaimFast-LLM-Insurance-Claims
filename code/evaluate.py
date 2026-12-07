
import csv
from collections import defaultdict

INPUT_FILE = "../outputs/results.csv"

groups = defaultdict(list)

with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        groups[(row["prompt"], row["run"])].append(row)

print(
    "prompt,run,n,claim_type_accuracy,"
    "urgency_accuracy,injury_recall,mean_tokens,mean_latency_ms"
)

def to_number(value):
    value = str(value).strip().lower()

    if value == "true":
        return 1
    if value == "false":
        return 0

    return float(value)

for (name, run), records in sorted(groups.items()):

    def avg(column):
        values = [to_number(row[column]) for row in records]
        return sum(values) / len(values) if values else 0

    # Injury recall calculation
    injury_gold_records = [
        row for row in records
        if row["injury_gold"].strip().lower() == "true"
    ]

    injury_recalled = sum(
        1 for row in injury_gold_records
        if row["injury_recalled"].strip().lower() == "true"
    )

    injury_recall = (
        injury_recalled / len(injury_gold_records)
        if injury_gold_records else 0
    )

    print(
        f"{name},{run},{len(records)},"
        f"{avg('claim_type_correct'):.3f},"
        f"{avg('urgency_correct'):.3f},"
        f"{injury_recall:.3f},"
        f"{avg('tokens'):.1f},"
        f"{avg('latency_ms'):.2f}"
    )
