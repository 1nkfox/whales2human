"""Chosen after the score: trying to break "companions leave the surface together". together.py clall.txt S06

Here every dive counts, with or without clicks. Same clocks. Prints counts only.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import left_before_click as m  # noqa: E402

tags = m.pressure(Path(sys.argv[2]))
dives = {t: m.departures(*v) for t, v in tags.items()}
END = {t: len(p) / fs for t, (p, fs) in tags.items()}
UP = {}                                     # for each dive: when the whale came up before it (last time deeper than 50 m)
for t, (p, fs) in tags.items():
    below = np.flatnonzero(p > 50) / fs
    UP[t] = np.array([below[k - 1] if (k := np.searchsorted(below, x)) else np.nan for x in dives[t]])


def cases(move=None):
    """Date, pair, gap from the first whale's departure to its companion's, that companion's stay at the surface, the first whale's stay."""
    out = []
    for d in m.DATES:
        g = m.cs.SHARED_CLICKS[d][0]
        g = {t: o + (move(k) if move else 0) for k, (t, o) in enumerate(g.items())}
        for x in g:
            for y in g:
                if x == y:
                    continue
                for i, leave in enumerate(dives[x]):
                    at = leave + g[x] - g[y]
                    if not 0 <= at < END[y]:
                        continue
                    j = np.searchsorted(dives[y], at)
                    if j == len(dives[y]) or not UP[y][j] <= at:         # companion not up, or its arrival not on the record
                        continue
                    out.append((d, x + y[-1], dives[y][j] - at, dives[y][j] - UP[y][j], leave - UP[x][i]))
    return out


real = cases()
gap, stay, first = (np.array([r[k] for r in real]) for k in (2, 3, 4))
day = np.array([r[0] for r in real])
rng = np.random.default_rng(20261222)
luck = [cases(lambda k: rng.choice([-1, 1]) * rng.uniform(1200, 5400) if k else 0) for _ in range(999)]


def line(name, use, null, got):
    p = (1 + (np.array(null) >= got).sum()) / (len(null) + 1)
    print(f"  {name:44s} {got:3d} of {use:3d}, by luck {np.mean(null):4.1f}, p {p:.5f}")


print("one whale's day moved by 20 to 90 min")
for s in (10, 30, 60, 120):
    line(f"companion leaves within {s} s", len(gap), [sum(r[2] < s for r in q) for q in luck], (gap < s).sum())
for d in m.DATES:
    k = day != d
    line(f"within 60 s, without {d}", k.sum(), [sum(r[2] < 60 and r[0] != d for r in q) for q in luck], (gap[k] < 60).sum())
print("stricter: both whales up at once as they were, the companion leaving at any moment of its own stay with equal chance")
for name, k in (("all", stay > 0), ("both stays under 25 min", (stay < 1500) & (first < 1500)), ("a stay of 25 min or more", (stay >= 1500) | (first >= 1500))):
    draw = (rng.random((99999, k.sum())) < np.minimum(60 / stay[k], 1)).sum(1)
    line(f"within 60 s, {name}", k.sum(), draw, (gap[k] < 60).sum())
print("  by date: " + ", ".join(f"{d} {(gap[day == d] < 60).sum()} of {(day == d).sum()}" for d in m.DATES))
near = [r for r in real if r[2] < 60]
print("  first to leave: " + ", ".join(f"{n[2:]} {sum(r[1] == n for r in near)}" for n in sorted({r[1] for r in near})))
