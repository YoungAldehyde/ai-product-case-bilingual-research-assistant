"""Run the fixed checks on previously saved model responses. No network calls."""

import csv
import json
import math
import sys
from collections import defaultdict
from statistics import mean
from run import cases, checks, Case
from challenge import CHALLENGE


def number(row, key):
    if not (row.get(key) or "").strip():
        return None
    n = float(row[key])
    if not math.isfinite(n) or n < 0:
        raise ValueError(f"{key} must be finite and nonnegative")
    return n


def score(stream):
    reader = csv.DictReader(stream)
    if not {"locale", "source", "output"}.issubset(reader.fieldnames or ()):
        raise ValueError("Required columns are locale, source and output")
    known = {(c.locale, c.source): c for c in cases()}
    for lang, (source, facts, _, _) in CHALLENGE.items():
        known[(lang, source)] = Case(lang, source, source, facts)
    rows = []
    groups = defaultdict(list)
    for i, row in enumerate(reader, 2):
        if None in row or any(
            row[key] is None for key in ("source", "output", "locale")
        ):
            raise ValueError(f"Wrong column count on row {i}")
        locale = row["locale"].strip().lower()
        case = known.get((locale, row["source"].strip()))
        flags = (
            ["manual_review"]
            if not case
            else [
                name
                for name, passed in checks(case, row["output"]).items()
                if not passed
            ]
        )
        group = ((row.get("model") or "").strip() or "unspecified", locale)
        groups[group].append(
            (flags, number(row, "latency_ms"), number(row, "cost_usd"))
        )
        rows.append({"row": i, "flags": flags})
    summary = []
    for (model, locale), values in sorted(groups.items()):
        times = [ms for _, ms, _ in values if ms is not None]
        costs = [usd for _, _, usd in values if usd is not None]
        summary.append(
            dict(
                model=model,
                locale=locale,
                rows=len(values),
                passed=sum(not f for f, _, _ in values),
                manual_review=sum("manual_review" in f for f, _, _ in values),
                mean_latency_ms=mean(times) if times else None,
                measured_times=len(times),
                reported_cost_usd=sum(costs) if costs else None,
                measured_costs=len(costs),
            )
        )
    return {"summary": summary, "items": rows}


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8-sig", newline="") as stream:
        print(json.dumps(score(stream), indent=2, ensure_ascii=False))
