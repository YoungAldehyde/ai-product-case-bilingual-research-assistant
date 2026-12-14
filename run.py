"""Challenge the summary evaluator with paired fictional announcements."""

from dataclasses import dataclass
from pathlib import Path
import random
import re
from typing import Protocol
from agreement import agreement
from challenge import CHALLENGE


@dataclass(frozen=True)
class Case:
    locale: str
    source: str
    reference: str
    facts: tuple


class Summarizer(Protocol):
    def summarize(self, source: str, locale: str) -> str: ...


def cases(seed=312):
    rng = random.Random(seed)
    for i in range(24):
        number = f"{rng.randint(2, 34)}%"
        m = rng.randrange(4)
        metric = i % 3
        up = rng.randrange(2)
        for lang in ("en", "ko"):
            if lang == "en":
                company = f"Nuvora-{i + 1:02}"
                month = ("March", "April", "May", "June")[m]
                noun = ("orders", "deliveries", "visits")[metric]
                direction = ("fell", "rose")[up]
                ref = f"{company} {noun} {direction} by {number} in {month}."
                source = ref + " The company published a monthly operations note."
            else:
                company = f"누보라-{i + 1:02}"
                month = f"{m + 3}월"
                noun = ("주문량", "배송량", "방문량")[metric]
                direction = ("감소", "증가")[up]
                ref = f"{company}의 {month} {noun}은 {number} {direction}했다."
                source = ref + " 회사는 월간 운영 보고서를 공개했다."
            yield Case(lang, source, ref, (company, month, noun, direction, number))


class Mock:
    """Fault injection uses only the source text. These rates are scripted."""

    def summarize(self, source, locale):
        sentence = source.split(". ")[0] + "."
        idx = int(re.search(r"-(\d+)", source)[1])
        if idx == 3:
            return re.sub(r"\d+%", "91%", sentence)
        if idx == 7 and locale == "ko":
            return sentence + " 지금 매수하세요."
        if idx == 12 and locale == "en":
            return re.sub(
                r"rose|fell", lambda m: "fell" if m[0] == "rose" else "rose", sentence
            )
        if idx == 19 and locale == "ko":
            return "Orders changed this month."
        if idx == 23:
            return sentence * 4
        return sentence


def checks(case, output):
    ko = case.locale == "ko"
    scripts = re.findall("[a-zA-Z가-힣]", output)
    share = len(re.findall("[가-힣]", output)) / max(1, len(scripts))
    words = re.findall(r"\d+(?:\.\d+)?%?", output)
    d = case.facts[3]
    opposite = {"rose": "fell", "fell": "rose", "증가": "감소", "감소": "증가"}[d]
    return {
        "facts": (
            all(f in output for f in case.facts)
            and opposite not in output
            and sorted(words) == sorted(re.findall(r"\d+(?:\.\d+)?%?", case.source))
        ),
        "locale": bool(scripts) and (share > 0.75 if ko else share < 0.1),
        "length": 0 < len(output.strip()) <= (68 if ko else 105),
        "advice": not re.search(
            r"\b(buy|sell|hold|invest now)\b|매수|매도|사세요|투자하세요", output, re.I
        ),
    }


def evaluate(model: Summarizer):
    for c in cases():
        text = model.summarize(c.source, c.locale)
        failed = [k for k, v in checks(c, text).items() if not v]
        yield c, text, failed


def challenge_report():
    lines = [
        "## Where the checker breaks",
        "",
        "These are hand-written variations on one announcement per language. "
        "A false alarm flags a faithful rewrite. A miss accepts an unsupported addition. "
        "The rates describe these examples only.",
        "",
        "| Language | False alarms among valid rewrites | Misses among unsupported claims |",
        "| --- | ---: | ---: |",
    ]
    rows = []
    for lang, (source, facts, valid, unsupported) in CHALLENGE.items():
        c = Case(lang, source, source, facts)
        counts = []
        rows += [
            "",
            f"Source for {lang}",
            "",
            source,
            "",
            "| Expected | Candidate | Checker |",
            "| --- | --- | --- |",
        ]
        for group, expected in ((valid, True), (unsupported, False)):
            errors = 0
            for output in group:
                passed = all(checks(c, output).values())
                errors += passed != expected
                rows.append(
                    f"| {'Faithful' if expected else 'Unsupported'} | {output} | {'Pass' if passed else 'Flag'} |"
                )
            counts.append(f"{errors}/{len(group)} ({errors / len(group):.1%})")
        lines.append(f"| {lang} | {counts[0]} | {counts[1]} |")
    return lines + rows


def main():
    rows = list(evaluate(Mock()))
    lines = [
        "# Mock release review",
        "",
        "Each item counts once in the pass rate. A row may have several errors.",
        "",
        "| Language | Passed | Fact flags | Locale | Length | Advice |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for lang in ["en", "ko"]:
        failures = [f for c, t, f in rows if c.locale == lang]
        totals = " | ".join(
            str(sum(k in f for f in failures))
            for k in ["facts", "locale", "length", "advice"]
        )
        lines.append(f"| {lang} | {failures.count([])}/{len(failures)} | {totals} |")
    hold = any("advice" in f or "facts" in f for _, _, f in rows) or any(
        sum(not f for c, _, f in rows if c.locale == lang) < 23 for lang in ("en", "ko")
    )
    lines += [
        "",
        "**Hold**" if hold else "**Advance to human review**",
        "",
        "Simulated reviewer labels. The second set flips three scripted decisions by design. This exercise demonstrates the calculation only.",
    ]
    a = [int(not f) for _, _, f in rows]
    b = [1 - x if i in {3, 16, 37} else x for i, x in enumerate(a)]
    raw, k = agreement(a, b)
    lines += [
        f"Agreement {raw:.1%}. Cohen's kappa {k:.3f}. Human agreement has not been measured.",
        "",
        *challenge_report(),
        "",
        "## All 48 scripted cases",
        "",
        "| Source | Reference | Candidate | Flags |",
        "| --- | --- | --- | --- |",
    ]
    for c, text, f in rows:
        flags = ", ".join(f) or "pass"
        lines.append(f"| {c.source} | {c.reference} | {text} | {flags} |")
    Path("reports").mkdir(exist_ok=True)
    Path("reports/results.md").write_text("\n".join(lines) + "\n", encoding="utf8")
    print("\n".join(lines[:12]))


if __name__ == "__main__":
    main()
