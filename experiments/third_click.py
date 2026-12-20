"""Forecast click three from two local voices. See third-click-plan.md.

Times and errors are in microseconds internally. Only --cases emits source
locators and individual misses. Inputs stay outside the checkout.
"""
import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from decimal import Decimal
from hashlib import sha256
from itertools import groupby
from pathlib import Path
from statistics import mean, median

SHA = "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
DAYS = dict(zip("sw106a sw114b sw119a sw061b sw078a sw085a sw090a".split(),
                "2014-04-16 2014-04-24 2014-04-29 2015-03-02 2015-03-19 2015-03-26 2015-03-31".split()))


@dataclass(frozen=True)
class Call:
    row: int
    rec: str
    role: str
    start: int
    gaps: tuple

    def clicks(self):
        t = self.start
        yield t
        for gap in self.gaps:
            t += gap
            yield t

    def valid(self, n):
        return len(self.gaps) >= n and all(15_000 <= g <= 600_000 for g in self.gaps[:n])


@dataclass(frozen=True)
class Case:
    p: Call
    a: Call
    b: Call
    activity: int
    crowded: bool

    @property
    def day(self):
        return DAYS[self.b.rec[:6]]

    def features(self):
        return (self.b.gaps[0], *self.p.gaps[:2], self.a.gaps[0],
                self.b.start - self.a.start, self.b.start - self.p.start, self.activity)

    def clear(self):
        # Post hoc sensitivity only. Never used for training or issuing a forecast.
        return not self.crowded and all(
            abs(x - y) > 2_000 for call in (self.p, self.a)
            for x in call.clicks() for y in list(self.b.clicks())[:3])


def micros(value):
    return round(Decimal(value) * 1_000_000)


def read(path):
    if sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Expected the pinned S01 dialogue CSV from SOURCES.md")
    recordings = defaultdict(list)
    with path.open(newline="", encoding="utf-8-sig") as stream:
        for row, d in enumerate(csv.DictReader(stream), 2):
            if d["REC"][:6] in DAYS:
                gaps = tuple(micros(d[f"ICI{k}"]) for k in range(1, int(d["nClicks"])))
                recordings[d["REC"]].append(Call(row, d["REC"], d["Whale"], micros(d["TsTo"]), gaps))
        print(f"{row-1} rows, {sum(map(len, recordings.values()))} selected on seven tags, "
              f"{len(recordings)} REC groups")
    return recordings


def opportunities(recordings):
    counts, cases = Counter(), []
    for calls in recordings.values():
        calls.sort(key=lambda c: (c.start, c.row))
        starts = Counter(c.start for c in calls)
        for i, b in enumerate(calls):
            if not i or calls[i-1].role == b.role:
                counts["no adjacent other"] += 1
                continue
            a = calls[i-1]
            p = next((c for c in reversed(calls[:i-1]) if c.role == b.role), None)
            if p is None:
                counts["no prior"] += 1
            elif any(starts[c.start] > 1 for c in (p, a, b)):
                counts["tied start"] += 1
            elif b.start - p.start > 20_000_000 or b.start - a.start > 5_000_000:
                counts["too old"] += 1
            elif not (p.valid(2) and a.valid(2) and b.valid(1)):
                counts["invalid prefix"] += 1
            elif (p.start + sum(p.gaps[:2]) + 100_000 > a.start or
                  a.start + sum(a.gaps[:2]) + 100_000 > b.start):
                counts["short lead"] += 1
            elif b.start - a.start <= 1_000_000 and abs(b.gaps[0] - a.gaps[0]) <= 2_000:
                counts["possible copy"] += 1
            elif len(b.gaps) < 2:
                counts["no marked third"] += 1
            elif not b.valid(2):
                counts["outside horizon"] += 1
            else:
                recent = sum(b.start - c.start <= 5_000_000 for c in calls[:i])
                crowded = i+1 < len(calls) and calls[i+1].start < b.start + b.gaps[0]
                cases.append(Case(p, a, b, recent, crowded))
                counts["scorable"] += 1
    print("First applicable reason:", dict(counts))
    return sorted(cases, key=lambda q: (q.day, q.b.rec, q.b.start, q.b.row))


@dataclass(frozen=True)
class Forecast:
    case: Case
    base: int
    surprise: int

    def error(self, weight=0, surprise=None):
        cue = self.surprise if surprise is None else surprise
        return abs(self.base + weight * cue - self.case.b.gaps[1])


def predict(cases):
    # Multiply the normalized distance by 30 million to keep ties exact.
    weights = (1500, 600, 600, 600, 15, 6, 10_000_000)
    out = []
    features = [(other, other.features()) for other in cases]
    for q, x in features:
        distances = [(sum(w * abs(i-j) for w, i, j in zip(weights, x, y)), r.b.row, r)
                     for r, y in features if r.day != q.day]
        if len(distances) < 15:
            continue
        peers = [r for _, _, r in sorted(distances)[:15]]
        base = median(r.b.gaps[1] for r in peers)
        surprise = q.a.gaps[1] - median(r.a.gaps[1] for r in peers)
        out.append(Forecast(q, base, surprise))
    print("Training abstentions:", len(cases) - len(out))
    return out


def macro(rows, loss):
    """Equal date weights, including for subsets. Input stays sorted by date."""
    return mean(mean(loss(f) for f in block)
                for _, block in groupby(rows, lambda f: f.case.day)) / 1000


def summary(label, rows):
    if not rows:
        print(label, "no support")
        return
    wins = sum(f.error(.25) < f.error() for f in rows)
    ties = sum(f.error(.25) == f.error() for f in rows)
    repeat = macro(rows, lambda f: abs(f.case.b.gaps[0] - f.case.b.gaps[1]))
    base = macro(rows, lambda f: f.error())
    cue = macro(rows, lambda f: f.error(.25))
    print(f"{label:14} {len(rows):4} {base:8.3f} {cue:8.3f} {base-cue:+8.3f} "
          f"{repeat:8.3f} {wins}/{ties}/{len(rows)-wins-ties}")


def report(cases, results):
    print("               cases  base_ms   cue_ms   saving   repeat  wins/ties/losses")
    for day, block in groupby(results, lambda f: f.case.day):
        summary(day, list(block))
    summary("Equal dates", results)
    print("Distinct scored REC groups:", len({f.case.b.rec for f in results}))
    sizes = Counter(f.case.day for f in results)
    for day in sizes:
        summary("No " + day, [f for f in results if f.case.day != day])
    largest = max(sizes, key=sizes.get)
    summary("Refit excl max", predict([c for c in cases if c.day != largest]))
    summary("Clear", [f for f in results if f.case.clear()])

    groups = defaultdict(list)
    for f in results:
        c = f.case
        groups[c.b.rec, c.a.role, c.b.role].append(f)
    shifted = {f: g[i-1].surprise for g in groups.values() if len(g) > 1
               for i, f in enumerate(g)}
    subset = [f for f in results if f in shifted]
    summary("Rotatable", subset)
    if subset:
        print("Shifted MAE (ms):", round(macro(subset, lambda f: f.error(.25, shifted[f])), 3))

    # Absolute losses are linear between weights that make a forecast exact.
    knots = {(f.case.b.gaps[1] - f.base) / f.surprise for f in results if f.surprise}
    weights = sorted({0, 1} | {w for w in knots if 0 < w < 1})
    best, w = min((macro(results, lambda f: f.error(k)), k) for k in weights)
    gain = macro(results, lambda f: f.error()) - best
    print(f"Hindsight only: {len(weights)} weights, best {w:.6f}, "
          f"MAE {best:.6f} ms, max saving {gain:.6f} ms")


def show_cases(results):
    print("day,p,a,b,base_us,surprise_us,actual_us,base_error_us,cue_error_us,clear")
    for f in results:
        q = f.case
        print(q.day, q.p.row, q.a.row, q.b.row, f.base, f.surprise, q.b.gaps[1],
              f.error(), f.error(.25), int(q.clear()), sep=",")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dialogues", type=Path)
    parser.add_argument("--cases", action="store_true")
    args = parser.parse_args()
    cases = opportunities(read(args.dialogues))
    forecasts = predict(cases)
    if forecasts:
        report(cases, forecasts)
    if args.cases:
        show_cases(forecasts)
