"""Score entry time relative to the other role's projected beat. S01 only."""

import argparse
import csv
import hashlib
from collections import Counter, defaultdict
from dataclasses import dataclass
from decimal import Decimal
from math import cos, log2, sin, tau
from pathlib import Path
from statistics import mean

DAYS = {
    "sw106a": "2014-04-16", "sw114b": "2014-04-24", "sw119a": "2014-04-29",
    "sw061b": "2015-03-02", "sw078a": "2015-03-19", "sw085a": "2015-03-26",
    "sw090a": "2015-03-31",
}
SHA256 = "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"


@dataclass(frozen=True)
class Call:
    line: int
    role: int
    start: Decimal  # milliseconds
    gaps: tuple[Decimal, ...]


def recordings(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA256:
        raise ValueError("Expected the pinned S01 dialogue file")
    groups = defaultdict(list)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for i, row in enumerate(csv.DictReader(stream), 2):
            rec = row["REC"]
            if rec[:6] in DAYS:
                gaps = tuple(1000 * Decimal(row[f"ICI{k}"]) for k in range(1, int(row["nClicks"])))
                groups[rec].append(Call(i, int(row["Whale"]), 1000 * Decimal(row["TsTo"]), gaps))
    for rec, calls in sorted(groups.items()):
        yield rec, sorted(calls, key=lambda c: c.start)


def ambiguous(call, calls):
    return any(c.role != call.role and abs(c.start - call.start) <= 1000
               and len(c.gaps) == len(call.gaps)
               and all(abs(x - y) <= 2 for x, y in zip(c.gaps, call.gaps)) for c in calls)


@dataclass(frozen=True)
class Entry:
    rec: str
    lines: tuple[int, int, int]
    context: tuple[bool, bool, bool]
    period: float
    lag: float
    suspect: bool
    accurate: bool

    @property
    def day(self):
        return DAYS[self.rec[:6]]


def entries(rec, calls, counts):
    candidates = []
    for a in calls:
        if a.role == 1:
            continue
        if not a.gaps or not 40 <= a.gaps[0] <= 300:
            counts["gap"] += 1
            continue
        t = a.start + a.gaps[0]
        if any(c != a and a.start <= c.start <= t for c in calls):
            counts["competing onset"] += 1
            continue
        prev = next((b for b in reversed(calls) if b.role == 1 and b.start < a.start), None)
        if not prev or a.start - prev.start > 30000:
            counts["no recent B"] += 1
        elif prev.start + sum(prev.gaps) >= a.start:
            counts["unfinished B"] += 1
        else:
            candidates.append((t, a, prev))

    blocked_until = Decimal("-Infinity")
    for t, a, prev in sorted(candidates, key=lambda item: item[0]):
        if t < blocked_until:
            counts["lockout"] += 1
            continue
        blocked_until = t + 900
        period = a.gaps[0]
        busy = sum(a.start - 10000 <= c.start < a.start for c in calls) >= 3
        context = (t - prev.start <= 3000, busy, period <= 120)
        b = next((c for c in calls if c.role == 1 and t < c.start < t + 900), None)
        if b is None:
            counts["missing"] += 1
        elif b.start - t < 100:
            counts["early"] += 1
        elif sum(c.start == b.start for c in calls) > 1:
            counts["tie"] += 1
        else:
            counts["scored"] += 1
            group = (prev, a, b)
            yield Entry(rec, (prev.line, a.line, b.line), context, float(period), float(b.start - t),
                        any(ambiguous(c, calls) for c in group),
                        len(a.gaps) > 1 and 10 * abs(a.gaps[1] - period) <= period)


def histogram(train, context):
    pooled = Counter(int(e.lag // 100) for e in train)
    local = Counter(int(e.lag // 100) for e in train if e.context == context)
    return [(local[i] + 8 * (pooled[i] + 1) / (len(train) + 8)) / (local.total() + 8)
            for i in range(1, 9)]


def ratio(mass, lag, period, strength=0.25):
    """Updated / baseline density, normalized over the entire 800 ms window."""
    w = tau / period
    expected_cos = sum(p * (sin(w * (lo + 100)) - sin(w * lo)) / (100 * w)
                       for p, lo in zip(mass, range(100, 900, 100)))
    return (1 - strength * cos(w * lag)) / (1 - strength * expected_cos)


def forecasts(rows):
    for day in sorted({e.day for e in rows}):
        train = [e for e in rows if e.day != day]
        test = [e for e in rows if e.day == day]
        models = {e.context: histogram(train, e.context) for e in test}
        for e in test:
            mass = models[e.context]
            base = mass[int(e.lag // 100) - 1] / 100  # per millisecond
            ratios = [ratio(mass, e.lag, e.period * scale, strength)
                      for scale, strength in ((1, .25), (.8, .25), (1.2, .25), (1, -.25))]
            yield e, base, ratios


def by_date(scores):
    grouped = defaultdict(list)
    for e, value in scores:
        grouped[e.day].append(value)
    return mean(mean(v) for v in grouped.values()) if grouped else float("nan")


def gain(results, index=0, mix=1):
    return by_date((e, log2(1 + mix * (r[index] - 1))) for e, _, r in results)


def summary(label, results):
    wins = sum(r[0] > 1 for _, _, r in results)
    losses = sum(r[0] < 1 for _, _, r in results)
    print(label, len(results), wins, losses,
          *(f"{gain(results, i):.6f}" for i in range(4)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dialogues", type=Path)
    parser.add_argument("--cases", action="store_true")
    args = parser.parse_args()
    counts = Counter()
    rows = []
    sizes = {}
    for rec, calls in recordings(args.dialogues):
        rows.extend(entries(rec, calls, counts))
        sizes.update({c.line: len(c.gaps) + 1 for c in calls})
    print("Non-1 starts", counts.total(), dict(counts))
    lines = {i for e in rows for i in e.lines}
    print("REC groups", len({e.rec for e in rows}), "targets", len({e.lines[2] for e in rows}),
          "distinct rows", len(lines), "click marks", sum(sizes[i] for i in lines))
    results = list(forecasts(rows))
    if args.cases:
        print("REC priorB A B P_ms delay_ms baseline_per_ms updated_per_ms bits suspect accurate")
        for e, base, r in results:
            print(e.rec, *e.lines, e.period, e.lag, f"{base:.10f}", f"{base*r[0]:.10f}",
                  f"{log2(r[0]):.9f}", int(e.suspect), int(e.accurate))
    days = sorted({e.day for e in rows})
    print("Group N better worse gain_bits period_0.8 period_1.2 reversed")
    for day in days:
        summary(day, [v for v in results if v[0].day == day])
    summary("Primary", results)
    summary("No_matches", [v for v in results if not v[0].suspect])
    summary("Accurate_third", [v for v in results if v[0].accurate])
    for day in days:
        smaller = forecasts([e for e in rows if e.day != day])
        print(f"Omit {day}: {gain(smaller):.6f}")
    best = max(range(101), key=lambda k: gain(results, mix=k/100))
    print(f"In-sample best mixture {best}%: {gain(results, mix=best/100):.6f} bits")


if __name__ == "__main__":
    main()
