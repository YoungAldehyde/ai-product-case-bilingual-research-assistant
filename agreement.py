"""Paired ratings, one row per item. Missing or constant labels need review."""

import csv
import sys


def agreement(a, b):
    if not a or len(a) != len(b) or set(a + b) - {0, 1}:
        raise ValueError("Use aligned binary ratings")
    observed = sum(x == y for x, y in zip(a, b)) / len(a)
    p, q = sum(a) / len(a), sum(b) / len(b)
    chance = p * q + (1 - p) * (1 - q)
    return observed, (observed - chance) / (1 - chance) if chance < 1 else None


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf8") as source:
        rows = list(csv.DictReader(source))
    if len({r["item"] for r in rows if r["item"]}) != len(rows):
        raise ValueError("Expected one paired row per item")
    print(agreement(*[[int(r[col]) for r in rows] for col in ("a", "b")]))
