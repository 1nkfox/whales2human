"""T02 #270. Keep the first B return fixed while moving the decision time."""
import argparse
import csv
import hashlib
from collections import Counter, defaultdict
from decimal import Decimal as D
from itertools import accumulate, groupby, pairwise
from pathlib import Path
from random import Random
from statistics import mean
from typing import NamedTuple

DAYS = "106a 114b 119b 061b 078a 085a 090b 103a".split()
HASHES = ("1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2",
          "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856")
EPS = D(".002")
HALF = D(".500")


class Call(NamedTuple):
    row: int
    b: bool
    start: D
    gaps: tuple


class Trial(NamedTuple):
    rec: str
    rows: tuple
    span: D
    lag: D
    later: int
    close: bool
    cell: tuple


def read(paths):
    groups, peers, bad = defaultdict(list), defaultdict(list), set()
    for source, path in enumerate(paths):
        if hashlib.sha256(path.read_bytes()).hexdigest() != HASHES[source]:
            raise ValueError("Unexpected version: " + path.name)
        with path.open(newline="") as stream:
            for j, r in enumerate(csv.DictReader(stream), 2):
                tag = r["REC"][2:6]
                if source:
                    if r["Tag"] != "sw103a":
                        continue
                    focal = D(r["Focal"]) == 1
                else:
                    if tag[:3] not in {day[:3] for day in DAYS[:-1]}:
                        continue
                    focal = r["Whale"] == "1"
                gaps = tuple(D(r[f"ICI{k}"]) for k in range(1, int(D(r["nClicks"]))))
                if focal and gaps and not source:
                    pool = peers[tag[:3], len(gaps)]
                    for other, row, prev in pool:
                        if tag != other and all(abs(x-y) <= EPS for x, y in zip(gaps, prev)):
                            bad.update((j, row))
                    pool.append((tag, j, gaps))
                if tag in DAYS:
                    groups[r["REC"]].append(Call(j, focal, D(r["TsTo"]), gaps))
    return groups, bad


def events(groups, bad):
    audit, counts = Counter(), Counter()
    for rec, calls in sorted(groups.items()):
        calls.sort(key=lambda c: (c.start, c.row))
        day = rec[2:6]
        starts = Counter(c.start for c in calls)
        marks = sorted((t, c.row) for c in calls for t in accumulate(c.gaps, initial=c.start))
        close = set()
        for (t, j), (s, k) in pairwise(marks):
            if j != k and s-t <= EPS:
                close.update((j, k))
        counts[day] += 1
        audit[day, "marks"] += len(marks)
        audit[day, "calls"] += len(calls)
        for i, b in enumerate(calls):
            if not b.b:
                continue
            audit[day, "B"] += 1
            if i+1 == len(calls) or calls[i+1].b:
                audit[day, "no_A"] += 1
                continue
            a = calls[i+1]
            if not 0 < a.start-b.start <= 8:
                audit[day, "age"] += 1
                continue
            span = sum(a.gaps[:4])
            if len(a.gaps) < 4 or span > 1:
                audit[day, "no_A5"] += 1
                continue
            returns = [c for c in calls[i+2:] if c.b and c.start-a.start <= 8]
            if not returns:
                audit[day, "unknown"] += 1
                continue
            target = returns[0]
            trio = b, a, target
            if any(starts[c.start] != 1 for c in trio):
                audit[day, "tie"] += 1
                continue
            if day != "103a" and (b.row in bad or target.row in bad):
                audit[day, "credit"] += 1
                continue
            rows = tuple(c.row for c in trio)
            cell = (a.start-b.start < 2, sum(0 < a.start-c.start <= 8 for c in calls) < 3)
            later = next((c.row for c in returns if c.start > a.start+span), 0)
            audit[day, "kept"] += 1
            yield Trial(rec, rows, span, target.start-a.start, later,
                        bool(close.intersection(rows)), cell)
    for day in DAYS:
        print(day, counts[day], {key: n for (d, key), n in audit.items() if d == day})


def summarize(days):
    for day, trials in days.items():
        for slow in (False, True):
            xs = [x for x in trials if (x.span >= HALF) == slow]
            losses = [x for x in xs if x.lag <= x.span]
            print(day, "slow" if slow else "fast", len(xs), len(losses),
                  sum(bool(x.later) for x in losses), sum(x.lag <= HALF for x in xs),
                  sum(x.lag <= 1 for x in xs), sum(x.close for x in xs))


def compare(days, block=None, draws=0, offset=D(0)):
    # Within any permutation the two day denominators are constant.
    # Average over all assigned spans at each target to get the exact null mean.
    obs, null, decks = {}, {}, []
    for day, trials in days.items():
        if day == "103a":
            continue
        slow = sum(x.span >= HALF for x in trials)
        fast = len(trials)-slow
        if not slow or not fast:
            continue
        obs[day] = null[day] = 0.
        for _, group in groupby(trials, key=lambda x: x.rec):
            xs = list(group)
            width = block or len(xs)
            for i in range(0, len(xs), width):
                part = xs[i:i+width]
                weights = [[(1/slow if y.span >= HALF else -1/fast)
                            if x.lag <= y.span+offset else 0. for y in part] for x in part]
                obs[day] += sum(row[k] for k, row in enumerate(weights))
                null[day] += sum(map(sum, weights))/len(part)
                if len(part) > 1:
                    decks.append((weights, list(range(len(part)))))
    if not obs:
        print("No mixed dates")
        return
    delta = [obs[d]-null[d] for d in obs]
    print("block", block, "offset", offset, "date: D, expected, excess")
    for d in obs:
        print(d, round(obs[d], 6), round(null[d], 6), round(obs[d]-null[d], 6))
    print("means", mean(obs.values()), mean(null.values()), mean(delta))
    if len(delta) > 1:
        print("drop one excess", [(sum(delta)-v)/(len(delta)-1) for v in delta])
    if draws:
        rng = Random(20261220)
        extreme = 0
        for _ in range(draws):
            diff = 0.
            for weights, order in decks:
                rng.shuffle(order)
                diff += sum(row[k]-row[j] for j, (row, k) in enumerate(zip(weights, order)))
            extreme += diff >= -1e-12
        print("upper", extreme, draws, (extreme+1)/(draws+1))


def predict(days, verbose):
    scores = []
    for day, trials in days.items():
        train = [x for d, xs in days.items() if d not in (day, "103a")
                 for x in xs if x.lag > 1]
        losses = []
        for x in trials:
            p = q = None
            if x.lag > 1:
                peers = [y for y in train if y.cell == x.cell]
                p = (1+sum(y.lag <= 3 for y in peers))/(2+len(peers))
                q = min(1, max(0, p+(.10 if x.span < HALF else -.10)))
                losses.append(((p-(x.lag <= 3))**2, (q-(x.lag <= 3))**2))
            if verbose:
                print("row", day, x.rec, *x.rows, x.span, x.lag, x.later,
                      x.close, x.cell, p, q)
        if losses:
            means = tuple(map(mean, zip(*losses)))
            print("brier", day, len(losses), sum(1 < x.lag <= 3 for x in trials), *means)
            if day != "103a":
                scores.append(means)
    if scores:
        print("development Brier", *map(mean, zip(*scores)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs=2, type=Path)
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    days = {d: [] for d in DAYS}
    for x in events(*read(args.csv)):
        days[x.rec[2:6]].append(x)
    print("view class eligible lost replacement by500ms by1s near_mark")
    summarize(days)
    compare(days, draws=9999)
    compare(days, 5, 9999)
    for offset in (-EPS, EPS):
        compare(days, offset=offset)
    predict(days, args.rows)
    print("mark guard")
    clean = {d: [x for x in xs if not x.close] for d, xs in days.items()}
    summarize(clean)
    compare(clean)
    predict(clean, False)
