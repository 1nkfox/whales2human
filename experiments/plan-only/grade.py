"""Grade blind submissions against the frozen targets.

Usage: python3 -I experiments/plan-only/grade.py
Reads targets.csv and blind.csv beside this file. Standard library only.
"""
import collections
import csv
import math
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).parent
CONTROL = "53"


def rows(name):
    with open(HERE / name, encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def agrees(kind, published, blind):
    if kind != "score":
        return published == blind
    pairs = list(zip(published.split(), blind.split(), strict=True))
    return all(abs(Decimal(b) - Decimal(p)) <= Decimal(1).scaleb(Decimal(p).as_tuple().exponent)
               for p, b in pairs)


def wilson(k, n, z=1.959964):
    centre = (k + z * z / 2) / (n + z * z)
    half = z / (n + z * z) * math.sqrt(k * (n - k) / n + z * z / 4)
    return f"{k}/{n} ({100 * (centre - half):.0f} to {100 * (centre + half):.0f}%)"


def main():
    blind = {(r["rank"], r["quantity"]): r["blind"] for r in rows("blind.csv")}
    checks = collections.defaultdict(list)
    for t in rows("targets.csv"):
        value = blind[t["rank"], t["quantity"]]
        ok = bool(value) and agrees(t["kind"], t["published"], value)
        checks[t["rank"]].append((t, value, ok))
    grades = {}
    for rank, items in checks.items():
        if any(not value for _, value, _ in items):
            grade = "D"
        elif not all(ok for t, _, ok in items if t["kind"] == "verdict"):
            grade = "C"
        else:
            grade = "A" if all(ok for *_, ok in items) else "B"
        grades[rank] = grade
        print(f"{rank:>2}  {grade}  {sum(ok for *_, ok in items)}/{len(items)} targets agree")
        for t, value, ok in items:
            if not ok:
                print(f"      {t['quantity']}: published {t['published']}, blind {value or 'none'}")
    sample = [g for rank, g in grades.items() if rank != CONTROL]
    print("control", grades[CONTROL])
    print("same verdict", wilson(sum(g in "AB" for g in sample), len(sample)))
    print("every number", wilson(sample.count("A"), len(sample)))


if __name__ == "__main__":
    main()
