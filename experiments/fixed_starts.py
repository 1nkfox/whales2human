"""T-294. Exchange durations on each local track without moving any start."""
import argparse
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
import csv
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
from math import lcm
from pathlib import Path
from random import Random
from statistics import mean
from typing import NamedTuple

S = 10**9
VIEWS = "106a 114b 119a 061b 078a 085a 090a".split()
DIGEST = "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"


class Mark(NamedTuple):
    t: int
    line: int
    role: int
    d: int
    clicks: int


def ns(x):
    return round(Decimal(x) * S)


def read(path):
    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Expected the pinned S01 dialogue table")
    records = defaultdict(list)
    with path.open(newline="") as f:
        for line, r in enumerate(csv.DictReader(f), 2):
            if r["REC"][2:6] in VIEWS:
                gaps = [ns(r[f"ICI{i}"]) for i in range(1, 29)]
                d = sum(x for x in gaps if x > 0)
                records[r["REC"]].append(Mark(ns(r["TsTo"]), line, int(r["Whale"]),
                                               d, int(r["nClicks"])))
    return {k: sorted(v) for k, v in sorted(records.items())}


def groups(records, mode, counts):
    for rec, marks in records.items():
        if mode == "guard":
            near = {m for a, b in zip(marks, marks[1:]) if b.t-a.t <= S//10 for m in (a, b)}
            counts["near"] += len(near)
            marks = [m for m in marks if m not in near]
        bouts = []
        for m in marks:
            if not bouts or m.t - bouts[-1][-1].t > 30*S:
                bouts.append([])
            bouts[-1].append(m)
        for bout in bouts:
            end = max(m.t + m.d for m in bout)
            limit, cap = {}, {}
            for m in reversed(bout):
                cap[m] = limit.get(m.role, end) - m.t
                limit[m.role] = m.t
            if any(m.d > cap[m] for m in bout):
                counts["omitted"] += len(bout)
                continue
            counts["bouts"] += 1
            tracks = defaultdict(list)
            for m in bout:
                tracks[m.role, m.clicks if mode == "clicks" else 0].append(m)
            for (role, _), track in tracks.items():
                # Keep the same-role cap even when splitting donors by click count.
                others = [m.t for m in marks if m.role != role]
                yield rec, sorted(track, key=lambda m: (cap[m], m.line)), cap, end, others


def assignments(track, cap, end, others, mode):
    """Yield a slot's newly eligible donors, scores and exact marginal probabilities."""
    lengths = sorted(m.d for m in track)
    remaining = []
    for i, m in enumerate(track):
        old = len(remaining)
        stop = bisect_right(lengths, cap[m])
        remaining.extend([Fraction(1)] * (stop-old))
        # Every donor chosen earlier fits this slot. Exactly stop-i are still free.
        assert stop > i
        probs = [p/(stop-i) for p in remaining]
        assert sum(probs) == 1
        remaining = [p-q for p, q in zip(remaining, probs)]
        score = mode != "room" or m.t + 2*lengths[-1] <= end
        after, inside = [], []
        for d in lengths[:stop]:
            edge = bisect_left(others, m.t+d)
            after.append(bisect_left(others, m.t+2*d)-edge if score else 0)
            inside.append(max(0, edge-bisect_right(others, m.t)) if score else 0)
        yield m, range(old, stop), probs, after, inside, lengths.index(m.d), score


def analyze(records, mode, details):
    stats, draws, counts = defaultdict(Counter), [], Counter()
    for rec, track, cap, end, others in groups(records, mode, counts):
        day = rec[2:6]
        s = stats[day]
        sampler = []
        for m, added, probs, after, inside, j, score in assignments(track, cap, end, others, mode):
            sampler.append((added, after))
            if not score:
                counts["edge"] += 1
                continue
            s["n"] += 1
            s["after"] += after[j]
            s["inside"] += inside[j]
            s["E"] += sum(p*v for p, v in zip(probs, after))
            s["I"] += sum(p*v for p, v in zip(probs, inside))
            possible = {v for p, v in zip(probs, after) if p}
            s["variable"] += len(possible) > 1
            if details:
                expected = sum(p*v for p, v in zip(probs, after))
                print("anchor", rec, m.line, after[j], float(expected), min(possible), max(possible))
        draws.append((day, sampler))
    print(mode, dict(counts), "groups", len(draws))
    total = sum(stats.values(), Counter())
    for key in [*VIEWS, "total"]:
        s = total if key == "total" else stats[key]
        print(key, s["n"], s["variable"], s["after"], round(float(s["E"]), 6),
              s["inside"], round(float(s["I"]), 6))
    gaps = [100*(s["after"]-s["E"])/s["n"] for s in stats.values()]
    for obs, expected in [("after", "E"), ("inside", "I")]:
        print(obs, *(round(mean(100*float(s[k])/s["n"] for s in stats.values()), 6)
                     for k in [obs, expected]))
    print("delta", round(float(mean(gaps)), 6), "negative", sum(x < 0 for x in gaps),
          "omit one", [round(float(mean(gaps[:i]+gaps[i+1:])), 6) for i in range(len(gaps))],
          "order", *stats)
    if mode == "main":
        randomize(stats, draws)


def randomize(stats, draws):
    # Scale to integers so ties between equally weighted dates are exact.
    base = lcm(*(s["n"] for s in stats.values()))
    weight = {d: base//s["n"] for d, s in stats.items()}
    actual = sum(weight[d]*s["after"] for d, s in stats.items())
    rng = Random(20261220)
    simulated = []
    for _ in range(9999):
        result = 0
        for day, slots in draws:
            available, hits = [], 0
            for added, scores in slots:
                available.extend(added)
                j = rng.randrange(len(available))
                hits += scores[available[j]]
                available[j] = available[-1]
                available.pop()
            result += hits * weight[day]
        simulated.append(result)
    simulated.sort()
    print("null per 100", *(round(100*x/(len(stats)*base), 6)
                            for x in [simulated[249], mean(simulated), simulated[9749]]))
    lower = sum(x <= actual for x in simulated)
    print("at or below", lower, "lower tail", (1+lower)/10000)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--details", action="store_true", help="show every primary after count")
    args = parser.parse_args()
    data = read(args.csv)
    print(len(data), "recordings", sum(map(len, data.values())), "starts")
    for variant in ["main", "room", "guard", "clicks"]:
        analyze(data, variant, args.details and variant == "main")
