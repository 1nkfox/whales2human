"""T-663. Rank switches against repeats from the same recording."""
import argparse
from collections import Counter, defaultdict
from itertools import combinations, product
from statistics import median
from math import floor
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pair_range as pr


def sample(root):
    data = pr.read(root)
    dates = pr.dates(root, data)
    links, report, marks = pr.link(data)
    direct, screening = pr.direct(links, marks)
    rows = {r["row"]: r for r in data}
    depth = {tag: pr.load_depth(root, tag) for tag in pr.S06}
    print(len(rows), report)

    def history(r):
        p = depth.get(r["tag"])
        end = r["clicks"][-1]
        k = floor(10*end)
        if p is None or k < 100 or k >= len(p) or not np.isfinite(p[k-100:k+1]).all():
            return None
        count = sum(v["rec"] == r["rec"] and v["wearer"] and
                    end-30 <= v["clicks"][-1] <= end for v in data)
        return [p[k], p[k]-p[k-100], count]

    def ratio(r):
        return r["gaps"][-1]/median(r["gaps"][:-1])

    for pair, seq in direct.items():
        found = dates[pair[0]]+dates[pair[1]]
        found.pop("unmatched", None)
        day, = found
        count = Counter()
        for j, cue in enumerate(seq):
            # Index both links in the current caller's order.
            def ordered(link):
                x, y = rows[link["ra"]], rows[link["rb"]]
                return (x, y) if cue["s"] == 1 else (y, x)

            a, b = ordered(cue)
            if j+1 == len(seq):
                count["last"] += 1
                continue
            u, v = ordered(seq[j+1])
            if not all(r["rec"] == w["rec"] and r["clicks"][-1] < w["t"] <= r["t"]+8
                       for r, w in ((a, u), (b, v))):
                count["follow-up"] += 1
                continue
            if any(r["tag"] == m["tag"] and r["t"] < m["t"] < w["t"]
                   for r, w in ((a, u), (b, v)) for m in data):
                count["intervening"] += 1
                continue
            ha, hb = history(a), history(b)
            if ha is None or hb is None:
                count["depth"] += 1
                continue
            key = tuple(rows[cue[k]]["rec"] for k in ("ra", "rb"))
            count["used"] += 1
            features = ha+hb+[a["n"], a["clicks"][-1]-a["t"]]
            yield (day, key, a["tag"], [r["row"] for r in (a, b, u, v)],
                   features, ratio(a), ratio(b), int(v["wearer"]))
        print(day, screening[pair], count)


def ranks(groups, dates, values, target):
    # Each component lists all possible sums of pair wins for one stratum.
    components, observed, totals = [], defaultdict(float), Counter()
    for idx in groups.values():
        n = sum(target[idx])
        if n == 0 or n == len(idx):
            continue
        day = dates[idx[0]]
        totals[day] += n*(len(idx)-n)
        def wins(positive):
            return sum(1 if values[i]-values[j] > 1e-9 else
                       .5 if abs(values[i]-values[j]) <= 1e-9 else 0
                       for i in positive for j in idx if j not in positive)
        observed[day] += wins([i for i in idx if target[i]])
        components.append((day, [wins(c) for c in combinations(idx, n)]))
    if not totals:
        print("no mixed groups")
        return
    def score(parts):
        return sum(w/totals[d] for (d, _), w in zip(components, parts))/len(totals)
    actual = sum(observed[d]/totals[d] for d in totals)/len(totals)
    null = [score(v) for v in product(*(v for _, v in components))]
    print("mixed", len(components), "wins/pairs",
          [(d, observed[d], totals[d]) for d in totals], "mean", actual,
          "at least observed", sum(v >= actual-1e-12 for v in null), "of", len(null),
          "floor", 1/len(null))


def score(cases, rows):
    dates, keys, caller, ids, X, a, b, target = zip(*cases)
    X, a, b, target = map(np.asarray, (X, a, b, target))
    print("B threshold positives, switches, disagreements", sum(b >= 1.5),
          sum(target[b >= 1.5]), sum((a >= 1.5) != (b >= 1.5)))
    for k in (1, 2, 3, 4):
        groups = defaultdict(list)
        for i, key in enumerate(keys):
            groups[(key, caller[i], X[i, 5] > 0, X[i, 6])[:k]].append(i)
        print("level", k, "groups", len(groups))
        ranks(groups, dates, b, target)
        if k == 3:
            for name, values in (("A", a), ("binary", (b >= 1.5).astype(int))):
                print(name)
                ranks(groups, dates, values, target)
            for key, idx in groups.items():
                if np.ptp(target[idx]):
                    print("mixed rows", key, [(ids[i][0], target[i].item()) for i in idx])

    days = sorted(set(dates))
    folds = [np.array(dates) == d for d in days]
    if len(days) < 2:
        print("No held-date comparison", Counter(dates))
        return

    def fit(x):
        pred, slope = np.empty(len(x)), []
        for test in folds:
            train = x[~test]
            sd = train.std(0)
            z = (x-train.mean(0))/np.where(sd > 0, sd, 1)
            m = target[~test].mean()
            a = z[~test]
            beta = np.linalg.solve(a.T@a+np.eye(a.shape[1]), a.T@(target[~test]-m))
            pred[test] = np.clip(m+z[test]@beta, 0, 1)
            slope.append(beta[-1])
        return pred, np.array(slope)

    def errors(p):
        return np.array([np.mean((target[t]-p[t])**2) for t in folds])

    base, _ = fit(X)
    full, slopes = fit(np.c_[X, b])
    gain = errors(base)-errors(full)
    if rows:
        for i, day in enumerate(dates):
            print("case", day, *ids[i], *X[i], a[i], b[i], target[i], base[i], full[i])
    for d, t in zip(days, folds):
        print(d, "n, B", t.sum(), target[t].sum())
    for name, p in (("repeat", np.zeros(len(X))), ("base", base), ("ratio", full)):
        print(name, errors(p), errors(p).mean())
    print("slopes", slopes, "gain", gain, gain.mean(), "omit",
          (gain.sum()-gain)/(len(days)-1))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    cases = list(sample(args.root))
    if cases:
        score(cases, args.rows)
