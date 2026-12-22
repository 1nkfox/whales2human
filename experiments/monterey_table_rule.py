"""Usage: python3 -s -E experiments/monterey_table_rule.py DATA_DIR

What the released Monterey click table's own rule does to pace. The authors' presence.R (S470O) keeps a detection when its
gap, rounded to the nearest quarter second, equals that of its neighbours in a run of six or more. DATA_DIR/clicks_soldeg.csv
is the released table, DATA_DIR/raw/*.tsv.gz are the authors' daily detections of 2015-2018, spectrogram rows only.

Prints 1. whether the rule rebuilds the released rows, 2. what it does to planted trains, 3. what it does to runs in the
real detections that are found by a rule equally strict at every pace. Added after the plan: 4. whether the real clicks
missing from the table were lost by the authors' detector or by the rule, 5. released runs as even as a machine.
Dates after 10 December 2018 are never opened.
"""

import csv
import datetime as dt
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

import monterey_accuracy as ma

STEP, RUN, LEAST, SLOWEST = 0.25, 6, 0.4, 2.0  # s, gaps, s, s: the authors' settings
RATIO = 1.25  # our runs: neighbouring gaps within this factor, whatever the pace
ERROR = 0.0038  # s, timing error of a listed click in the pilot
EVEN = 0.008  # s, SD of the gaps of a run; ERROR alone gives 0.0054


def runs(same, ok):
    """(first, last) of stretches of RUN or more gaps; same[i] says that gap i goes on from gap i-1."""
    start = np.flatnonzero(ok & ~np.concatenate([[False], same[1:] & ok[:-1] & ok[1:]]))
    out = []
    for a in start:
        b = a + 1
        while b < len(ok) and ok[b] and same[b]:
            b += 1
        if b - a >= RUN:
            out.append((a, b))
    return out


def released(gaps):
    """The authors' runs: gaps that round to one quarter second, 0.5 to 2 s."""
    q = np.round(gaps / STEP)
    return runs(np.concatenate([[False], q[1:] == q[:-1]]), (gaps >= LEAST) & (q * STEP <= SLOWEST))


def steady(gaps):
    """Our runs over the same paces."""
    r = np.abs(np.diff(np.log(np.maximum(gaps, 1e-3))))
    return runs(np.concatenate([[False], r <= np.log(RATIO)]), (gaps >= LEAST) & (gaps < SLOWEST + STEP / 2))


def mask(some, n):
    out = np.zeros(n, bool)
    for a, b in some:
        out[a:b] = True
    return out


def spread(gaps, some):
    """Median over runs of the SD of the log gap."""
    return np.median([np.log(gaps[a:b]).std() for a, b in some]) if some else np.nan


def planted(rng, jitter, miss, stray, n=600, clicks=60):
    """Trains of 60 clicks, 0.45-2 s apart: pace, share of clicks kept, spread kept, share of kept gaps 1.5 times too long."""
    out = []
    for pace in np.exp(rng.uniform(np.log(0.45), np.log(2.0), n)):
        t = np.cumsum(pace * np.exp(rng.normal(0, jitter, clicks)))
        t = t[rng.random(clicks) >= miss] + 0
        t = t + rng.normal(0, ERROR, len(t))
        t = np.sort(np.concatenate([t, rng.uniform(0, t[-1], rng.poisson(stray * t[-1]))]))
        g = np.diff(t)
        some = released(g)
        kept = mask(some, len(g))
        out.append((pace, kept.sum() / clicks, spread(g, some), np.mean(g[kept] > 1.5 * pace) if some else np.nan))
    return np.array(out)


def lost(raw):
    """Of our clicks judged real and not listed, how many did the authors' detector have? raw: {date: times}"""
    read = lambda name: list(csv.DictReader((ma.HERE / f"monterey-accuracy-{name}.csv").open()))
    marks = {r["number"]: [v for k, v in r.items() if k != "number"] for r in read("marks")}
    windows = {w["id"]: w for w in read("windows")}
    had = defaultdict(list)
    for r in read("key"):
        if r["kind"] == "own" and ma.real(marks[r["number"]]):
            w = windows[r["clip"]]
            t = float(r["second"]) - float(w["ahead"]) + int(w["second"]) - ma.MARGIN - ma.START
            near = np.abs(raw.get(dt.date.fromisoformat(w["date"]), np.array([9e9])) - t).min() <= ma.SAME
            had["all"].append((near, int(w["cell"]) * int(w["extra"])))
            had[w["kind"]].append((near, int(w["cell"]) * int(w["extra"])))
    print("4. real clicks not listed that the authors' detector had, plain and weighted:")
    for k, v in had.items():
        v = np.array(v, float)
        print(f"  {k}: {v[:, 0].sum():.0f} of {len(v)}, {(v[:, 0] * v[:, 1]).sum() / v[:, 1].sum():.2f}")


def main(data):
    table = ma.table(data)[1]
    unit = {d: str(v[0]) for v in ma.visits(sorted(table)) for d in v}
    rebuilt = missing = extra = 0
    per = defaultdict(lambda: np.zeros(3))
    bins, edges = np.zeros((2, 28)), np.linspace(LEAST, SLOWEST + STEP / 2, 29)
    spreads = defaultdict(lambda: ([], []))
    first, raw, even, rows_in = dt.date(2015, 8, 1), {}, [], 0
    for path in sorted((data / "raw").glob("*.tsv.gz")):
        day = dt.datetime.strptime(path.name[5:13], "%Y%m%d").date()
        if not first <= day <= ma.LAST or not path.stat().st_size:
            continue
        rows = np.loadtxt(path, ndmin=2, delimiter="\t")
        if len(rows) < RUN + 1:
            continue
        g = np.diff(rows[:, 0])
        raw[day] = rows[:, 0]
        theirs, ours = released(g), steady(g)
        rows_in += sum(b - a for a, b in theirs)
        even += [(g[a:b].mean(), b - a, day) for a, b in theirs if b - a >= 10 and g[a:b].std() <= EVEN]
        a, b = mask(theirs, len(g)), mask(ours, len(g))
        mine = np.round(rows[1:, 0][a], 3)
        real = np.round(table.get(day, np.array([])), 3)
        rebuilt += len(mine)
        near = lambda u, v: np.array([len(v) > 0 and np.abs(v - q).min() < 0.002 for q in u], bool)
        missing += int((~near(real, mine)).sum())
        extra += int((~near(mine, real)).sum())
        u = unit.get(day, f"none {day}")
        per[u] += (b.sum(), (a & b).sum(), a.sum())
        for x, y in ours:
            k = min(np.searchsorted(edges, np.median(g[x:y]), "right") - 1, 27)
            bins[:, k] += (y - x, a[x:y].sum())
            spreads[u][0].append(np.log(g[x:y]).std())
        spreads[u][1].extend(np.log(g[x:y]).std() for x, y in theirs)
    print(f"1. rule rebuilt {rebuilt} rows; released rows not rebuilt {missing}, rebuilt rows not released {extra}")
    rng = np.random.default_rng(ma.SEED)
    print("2. planted trains: jitter of gaps, clicks missed, strays per s: share kept, spread kept, kept gaps too long")
    for jitter, miss, stray in (
        *((j, 0, 0) for j in (0.02, 0.05, 0.1, 0.15, 0.2)),
        *((0.05, m, 0) for m in (0.05, 0.1, 0.2)),
        *((0.05, 0, s) for s in (0.05, 0.1, 0.3)),
    ):
        r = planted(rng, jitter, miss, stray)
        q = np.abs((r[:, 0] / STEP) % 1 - 0.5) < 0.2
        fast = r[:, 0] < 1
        print(
            f"{jitter:.2f} {miss:.2f} {stray:.2f}: {r[:, 1].mean():.2f}, {np.nanmean(r[:, 2]):.3f}, {np.nanmean(r[:, 3]):.3f};",
            f"pace near a rounding edge {r[q, 1].mean():.2f}, away from it {r[~q, 1].mean():.2f};",
            f"under 1 s {r[fast, 1].mean():.2f}, slower {r[~fast, 1].mean():.2f}",
        )
    many = {u: v for u, v in per.items() if v[0] >= 100}
    share = np.array([v[1] / v[0] for v in many.values()])
    boot = [np.mean(rng.choice(share, len(share))) for _ in range(2000)]
    print(f"3. real runs steady within {RATIO}: {len(many)} units with 100 or more such gaps, mean share released", end=" ")
    print(f"{share.mean():.2f} ({np.percentile(boot, 2.5):.2f} to {np.percentile(boot, 97.5):.2f})")
    both = np.array([(np.median(a), np.median(b)) for u, (a, b) in spreads.items() if u in many and a and b])
    print(f"spread within runs, median over {len(both)} units: ours {np.median(both[:, 0]):.3f}, released {np.median(both[:, 1]):.3f};", end=" ")
    print(f"released lower in {(both[:, 1] < both[:, 0]).sum()} units")
    print("share released by median gap of the run, s:")
    for k in range(28):
        if bins[0, k]:
            print(f"  {edges[k]:.3f}-{edges[k + 1]:.3f}: {bins[1, k] / bins[0, k]:.2f} of {bins[0, k]:.0f}")
    lost(raw)
    pace, size = np.array([e[0] for e in even]), np.array([e[1] for e in even])
    print(f"5. released runs of 10 or more gaps with SD up to {1000 * EVEN:.0f} ms: {len(even)} runs, {size.sum()} clicks", end=" ")
    print(f"({100 * size.sum() / rows_in:.1f}% of the table) on {len({e[2] for e in even})} dates; by mean gap, s:")
    values, where = np.unique(pace.round(2), return_inverse=True)
    top = np.argsort(np.bincount(where, size))[::-1][:10]
    print("  ", ", ".join(f"{values[k]:.2f}: {np.bincount(where, size)[k]:.0f}" for k in top))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
