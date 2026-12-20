"""Replay the T02 conditional forecast. Row numbers include the header."""
import csv
import hashlib
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean
from typing import NamedTuple


class Call(NamedTuple):
    row: int
    role: int
    start: float
    duration: float
    first: float
    second: float

    @property
    def change(self):
        return 1000 * (self.second - self.first)


def score(records, buffer):
    counts = Counter()
    groups = defaultdict(list)
    for rec, calls in records.items():
        calls.sort(key=lambda c: c.start)
        starts = Counter(c.start for c in calls)
        for i, b in enumerate(calls):
            if b.role <= 1:
                continue
            if i == 0 or calls[i-1].role != 1:
                counts["no prior 1"] += 1
                continue
            a = calls[i-1]
            if b.start - a.start > 5 or a.start + a.duration >= b.start:
                counts["old or overlapping prior"] += 1
                continue
            if i + 1 == len(calls):
                counts["no follow-up"] += 1
                continue
            c = calls[i+1]
            delay = c.start - (b.start + b.first + b.second)
            if c.role != 1:
                counts["other next"] += 1
            elif any(starts[x.start] > 1 or min(x.first, x.second) <= 0
                     for x in (a, b, c)):
                counts["tie or missing gap"] += 1
            elif delay <= buffer:
                counts["too early"] += 1
            elif delay > 5:
                counts["late"] += 1
            else:
                counts["scored"] += 1
                groups[rec, b.role].append((a, b, c))
    print(len(records), "REC", sum(map(len, records.values())), "calls",
          counts.total(), "other starts", dict(counts))
    errors = []
    print("prior cue target rotated | absolute ms: repeat halfway rotated zero-shrink")
    for triples in groups.values():
        for i, (a, b, c) in enumerate(triples):
            decoy = triples[i-1][1]
            x = a.change
            forecasts = x, (x+b.change)/2, (x+decoy.change)/2, x/2
            errors.append([abs(f-c.change) for f in forecasts])
            print(a.row, b.row, c.row, decoy.row, *map(round3, errors[-1]))
    print("groups", len(groups), "movable", sum(len(g) for g in groups.values()
                                               if len(g) > 1))
    return [mean(col) for col in zip(*errors)]


def round3(x):
    return f"{x:.3f}"


path = Path(sys.argv[1])
if hashlib.sha256(path.read_bytes()).hexdigest() != (
        "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"):
    raise ValueError("Expected pinned S01 dialogues")
days = {tag: defaultdict(list) for tag in ("sw061b", "sw085a")}
with path.open(newline="") as source:
    for i, r in enumerate(csv.DictReader(source), 2):
        rec = r["REC"]
        if rec[:6] in days:
            days[rec[:6]][rec].append(Call(i, int(r["Whale"]), float(r["TsTo"]),
                                           float(r["Duration"]), float(r["ICI1"]),
                                           float(r["ICI2"])))
for buffer in (0, .2):
    scores = []
    for tag, records in days.items():
        print(tag, buffer)
        scores.append(score(records, buffer))
        print("MAE", *map(round3, scores[-1]))
    print("equal dates", *map(round3, map(mean, zip(*scores))))
