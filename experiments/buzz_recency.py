"""T-746. Rank two wearer movements at equal companion buzz-bin counts."""
import argparse
import hashlib
import sys
import warnings
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from statistics import mean

import numpy as np
import rdata

sys.path.insert(0, str(Path(__file__).resolve().parent / "buzz-direction"))
from score import FILES, LATE, MIN, Tag


def read(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != FILES[1][1]:
        raise ValueError("Unexpected S160W release")
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", 'Missing constructor for R class "POSIX')
        obj = rdata.read_rda(path)
    m = obj["mtab"]
    m["baseline"] = obj["fitBool_baseline"]
    tags = {}
    for pair in LATE.values():
        for tag in pair:
            g = m[m.ind == "sw19_"+tag].sort_values("datetime")
            raw = g.datetime.to_numpy(float)*10
            t = np.rint(raw).astype(np.int64)
            if np.max(abs(t-raw)) > .0001 or not np.all(np.diff(t) == MIN):
                raise ValueError("Check time grid")
            tags[tag] = Tag(t, g.index.to_numpy(int), g.baseline.fillna(False).to_numpy(bool),
                            g.depth_first.to_numpy(float, na_value=np.nan), None,
                            g.BUZZ_pres.to_numpy(float, na_value=np.nan), None)
    return tags


def phase(step):
    return 1 if step > 20 else -1 if step < -20 else 0


def eligible(a, b, counts):
    for i, t in enumerate(b.t):
        j = a.before(t, 0)
        if i < 4 or i+1 >= len(b.t) or j < 3 or t-a.t[j] >= 2*MIN:
            counts["edge"] += 1
            continue
        x, y = slice(j-3, j+1), slice(i-4, i+2)
        if not (a.base[x].all() and b.base[y].all()):
            counts["mask"] += 1
            continue
        if not (np.isfinite(a.z[x]).all() and np.isfinite(b.z[y]).all()
                and np.isin(np.r_[a.mark[x], b.mark[i-4:i]], [0, 1]).all()):
            counts["missing"] += 1
            continue
        if b.z[i] < 20:
            counts["shallow"] += 1
            continue
        flags = a.mark[x]
        balance = sum(flags[2:])-sum(flags[:2])
        if balance == 0:
            counts["equal"] += 1
            continue
        counts["recent" if balance > 0 else "older"] += 1
        da, db = a.z[j]-a.z[j-1], b.z[i]-b.z[i-1]
        key = int(sum(flags)), phase(da), phase(db), int(b.mark[i-1])
        yield key, balance > 0, i, j, (a.z[j], b.z[i], 2*da, 2*db)


def outcomes(b, i):
    before, last, after = abs(np.diff(b.z[i-2:i+2]))
    return (after-last, after, last-before)


def compare(a, b, name, details):
    counts = Counter()
    cells = defaultdict(lambda: ([], []))
    for key, recent, i, j, v in eligible(a, b, counts):
        cells[key][int(recent)].append((i, j, v))
    choices = []
    for key, (old, new) in cells.items():
        for (i, j, v), (k, l, w) in product(new, old):
            if 5 <= abs(i-k) <= 60:
                choices.append((sum(abs(x-y) for x, y in zip(v, w)), i, k, j, l, key))
    used, occupied, scores, thin = set(), set(), [], []
    for distance, i, k, j, l, key in sorted(choices):
        if i in used or k in used:
            continue
        used.update((i, k))
        windows = set(range(i-4, i+2)) | set(range(k-4, k+2))
        keep = abs(i-k) >= 6 and occupied.isdisjoint(windows)
        x, y = outcomes(b, i), outcomes(b, k)
        result = tuple(1. if p < q else .5 if p == q else 0. for p, q in zip(x, y))
        scores.append(result)
        if keep:
            occupied.update(windows)
            thin.append(result)
        if details:
            print("case", name, b.row[i], b.row[k], a.row[j], a.row[l], *key,
                  distance, int(keep), *x, *y, *result)
    print(name, len(b.t), dict(counts), "edges", len(choices), "unmatched",
          counts["recent"]+counts["older"]-len(used), "scores", summary(scores))
    return scores, thin


def summary(rows):
    return len(rows), [sum(col) for col in zip(*rows)]


def run(tags, details):
    groups = defaultdict(list)
    for group, (a, b) in LATE.items():
        left = compare(tags[a], tags[b], b, details)
        right = compare(tags[b], tags[a], a, details)
        for label, x, y in zip(("all", "thin"), left, right):
            data = x+y
            print(label, group, summary(data))
            if data:
                groups[label].append((group, [mean(col) for col in zip(*data)]))
    for label, rows in groups.items():
        for omit in [None]+[name for name, _ in rows]:
            kept = [v for name, v in rows if name != omit]
            print(label, "omit", omit, [mean(col) for col in zip(*kept)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file", type=Path)
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    run(read(args.file), args.rows)
