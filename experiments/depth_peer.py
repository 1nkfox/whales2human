"""T-792. One recipient forecast per common 40 s block on 078."""
import argparse
import hashlib
import math
from collections import Counter, defaultdict
from decimal import Decimal
from itertools import combinations, pairwise
from pathlib import Path
from statistics import mean, median
from typing import NamedTuple

SHA = "266067769bb2265945480ff9ab85028fa4ed2055f4a096410525f5f87a808eb2"
CS = dict(a=0, b=122422, c=246684, d=305339)
S = 10**9


class Case(NamedTuple):
    t: int
    b: str
    near: str
    far: str
    count: int
    opposite: bool
    errors: tuple


def read(path):
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != SHA:
            raise ValueError("Check S429C file")
    bins = defaultdict(list)
    counts = Counter()
    with path.open("rb") as f:
        next(f)
        for line in f:
            if b'"sw15_078' not in line:
                continue
            i, t, tag, depth = line.split()
            k = tag.decode()[-2]
            stamp = round(Decimal(t.decode())*S)+CS[k]*10**7
            bins[stamp//(10*S), k].append((stamp, int(i[1:-1]),
                                            math.nan if depth == b"NA" else float(depth)))
            counts[k] += 1
    for v in bins.values():
        v.sort()
    print("clicks", dict(counts))
    return bins


def pace(bin_rows):
    gaps = [y[0]-x[0] for x, y in pairwise(bin_rows)]
    if len(gaps) >= 5 and min(gaps) >= S//4 and max(gaps) <= 3*S//2:
        return math.log(median(gaps)/S)


def shared(x, y, strict):
    lag = sorted(a[0]-b[0] for a in x for b in y if abs(a[0]-b[0]) <= 3*S)
    size = min(len(x), len(y))
    n = max(3, math.ceil(size/10)) if strict else max(4, math.ceil(size/5))
    return any(q-p <= 4_000_000 for p, q in zip(lag, lag[n-1:]))


def select(bins, tags, strict, details):
    counts, stops = Counter(), Counter()
    for j in range(0, max(i for i, k in bins if k in tags)+1, 4):
        hist, logs, change, z = {}, {}, {}, {}
        for tag in tags:
            parts = [bins.get((j+i, tag), []) for i in range(3)]
            g = list(map(pace, parts))
            if None in g or not math.isfinite(parts[-1][-1][2]):
                continue
            hist[tag] = sum(parts, [])
            logs[tag] = g
            change[tag] = g[2]-g[1]
            z[tag] = hist[tag][-1][2]
        if len(hist) < 3:
            counts["short"] += 1
            continue
        if any(shared(x, y, strict) for x, y in combinations(hist.values(), 2)):
            counts["shared"] += 1
            continue
        counts[len(hist)] += 1
        for b in hist:
            others = sorted((abs(z[b]-z[k]), k) for k in hist if k != b)
            if len(set(dist for dist, _ in others)) != len(others):
                stops["tie"] += 1
                continue
            near, far = others[0][1], others[-1][1]
            group = mean(change[k] for _, k in others)
            pred = .75*logs[b][2]+.25*logs[b][1]
            updates = (0., change[near], change[far], group, change[near]-group)
            forecasts = [pred+.1*v for v in updates]
            target = pace(bins.get((j+3, b), []))
            if target is None:
                stops["continuation"] += 1
                continue
            opposite = change[near]*change[far] < 0
            errors = tuple((p-target)**2 for p in forecasts)
            stops["scored"] += 1
            if details:
                print("case", j*10, b, near, far, len(hist), int(opposite),
                      *(hist[k][-1][1] for k in (b, near, far)),
                      others[0][0], others[-1][0], *updates[1:4], target, *forecasts)
            yield Case(j*10, b, near, far, len(hist), opposite, errors)
    print("blocks", dict(counts), "recipients", dict(stops))


def score(label, rows):
    blocks = defaultdict(list)
    for r in rows:
        blocks[r.t].append(r.errors)
    within = [[mean(col) for col in zip(*v)] for v in blocks.values()]
    loss = [mean(col) for col in zip(*within)]
    print(label, len(rows), len(blocks), *loss)
    return loss


def run(bins, details):
    rows = list(select(bins, "abcd", False, details))
    score("all", rows)
    score("opposite", [r for r in rows if r.opposite])
    for n in (3, 4):
        score(f"tags {n}", [r for r in rows if r.count == n])
    for tag in CS:
        score("B "+tag, [r for r in rows if r.b == tag])
        score("omit B "+tag, [r for r in rows if r.b != tag])
    for h in sorted({r.t//3600 for r in rows}):
        score(f"omit hour {h}", [r for r in rows if r.t//3600 != h])
    score("without d", list(select(bins, "abc", False, False)))
    score("strict", list(select(bins, "abcd", True, False)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file", type=Path)
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    run(read(args.file), args.rows)
