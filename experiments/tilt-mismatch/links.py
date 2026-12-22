"""Post hoc. Can both openings of each T-688 match be traced on both tags?"""
import csv
import sys
from decimal import Decimal
from itertools import accumulate
from pathlib import Path
from runpy import run_path

import numpy as np

incoming = Path(__file__).resolve().parents[1] / "incoming"
reader = run_path(str(incoming / "score.py"))
audit = run_path(str(incoming / "audit.py"))
root = Path(sys.argv[1])
tags = reader["DEV"] + reader["LATER"]
calls, _, disputed = reader["calls_by_tag"](root, tags)
by_line = {c.row: c for seq in calls.values() for c in seq}
with Path(sys.argv[2]).open(newline="") as dev, Path(sys.argv[3]).open(newline="") as later:
    refs = {int(r["row"]): int(r["ref"]) for f in (dev, later) for r in csv.DictReader(f)}
for tag in tags:
    bad = {c.row for c in calls[tag] if c.n != 1 + sum(g > 0 for g in c.gaps)}
    print(tag, "other views", sorted(t for t in calls if t[:3] == tag[:3] and t != tag),
          "count conflicts", sorted(bad), "in scored openings", sorted(bad & (refs.keys() | set(refs.values()))))


def complete(c):
    return c.n <= 41 and all(c.gaps[:c.n-1]) and not any(c.gaps[c.n-1:])


def clear(c):
    end = c.t + sum(c.gaps)
    if c.row in disputed or end >= audit["LIMIT"].get(c.tag, 10**6) - 30:
        return False
    return not any(abs(s-u) <= Decimal(".002") for p in calls[c.tag] if p != c
                   for s in accumulate(filter(bool, p.gaps), initial=p.t)
                   for u in accumulate(c.gaps[:c.n-1], initial=c.t))


def matches(c, shift):
    alt, offset = audit["PAIRS"][c.tag]
    return [(p.row, p.other, 1000*(p.t-c.t-Decimal(offset)-shift), clear(p))
            for p in calls[alt] if abs(p.t-c.t-Decimal(offset)-shift) <= Decimal(".1")
            and p.n == c.n and complete(c) and complete(p)
            and all(abs(x-y) <= Decimal(".002") for x, y in zip(p.gaps, c.gaps))]


# Lines identified by score.py's two-tag audit. Show all matching labels.
for row in (3608, 2365, 2519):
    a, b = by_line[row], by_line[refs[row]]
    for c in (a, b):
        print("line, nonwearer, clear", c.row, c.other, clear(c),
              "alternate (line, nonwearer, residual ms, clear)", matches(c, 0),
              "displaced candidates", sum(len(matches(c, s)) for s in range(-10, 11) if s))
    rate, values = reader["sensors"](root, a.tag)
    ticks = [int((a.t+k)*rate) for k in range(-5, 0)]
    pitch, roll = values[ticks, 2:].T
    print("before first click, t-5 to t-1", np.log1p(10*np.ptp(np.sin(roll)*np.cos(pitch))))
