"""Splits the Day 4 tickets. Run `uv run data.py` to see the tickets you can use as examples."""

import csv
from pathlib import Path

from sklearn.model_selection import train_test_split

LABELS = ["account", "billing", "bug", "feature"]
TICKETS = Path(__file__).parent.parent / "04-classic-ml" / "tickets.csv"

with open(TICKETS, encoding="utf-8") as f:
    rows = list(csv.DictReader(f))


def split(items, size):
    """Takes `size` tickets out of `items`, with the same number from each class."""
    return train_test_split(
        items, test_size=size, random_state=42, stratify=[row["label"] for row in items]
    )


# The same 200/100 split as Day 4
train, test = split(rows, 100)
# From the 200: 160 to pick examples from, and 40 to try prompts on
pool, dev = split(train, 40)
# 20 of the 100 test tickets, for Claude
_, test20 = split(test, 20)

SETS = {"dev": dev, "test": test, "test20": test20}

if __name__ == "__main__":
    for label in LABELS:
        print(f"\n## {label}")
        for row in pool:
            if row["label"] == label:
                print(row["text"])
