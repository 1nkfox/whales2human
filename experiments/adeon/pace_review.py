"""Checks asked for in the review of #1978, made after all scores.

    python3 pace_review.py day table.csv [table.csv ...]                two whales of one recording against two whales of the same day in different recordings
    python3 pace_review.py wording out.csv WORK [WORK ...]              the table of pace.py with a steady interval as the plan words it

The plan calls an interval steady if it is within a fifth of the one before. The frozen code in pace.py takes a fifth of the later interval."""
import sys
from pathlib import Path

import numpy as np

import pace as P


def sums(day, z, p):
    u, i = np.unique(day[p[:, 0]], return_inverse=True)
    n = np.bincount(i)
    a, b = z[p[:, 0]], z[p[:, 1]]
    return u, np.bincount(i, a * b) / n, np.bincount(i, (a * a + b * b) / 2) / n


def day(paths):
    d = P.read(paths)
    p = P.pairs(d)
    z, at, pace = P.centred(d, p), d["station_day"], np.log(d["pace"])
    c = np.unique(p)
    q = []
    for x in np.unique(at[c]):
        i = c[at[c] == x]
        a, b = (i[k] for k in np.triu_indices(len(i), 1))
        q.append(np.c_[a, b][d["recording"][a] != d["recording"][b]])
    q = np.vstack(q)
    print(", ".join(Path(x).name for x in paths))
    P.line("one recording", d, z, p)
    P.line("same day, other recording", d, z, q)
    (u, *A), (v, *B) = sums(at, z, p), sums(at, z, q)
    w = np.intersect1d(u, v)
    A, B = [x[np.isin(u, w)] for x in A], [x[np.isin(v, w)] for x in B]
    f = lambda k: A[0][k].sum(-1) / A[1][k].sum(-1) - B[0][k].sum(-1) / B[1][k].sum(-1)
    r = np.percentile(f(np.random.default_rng(0).integers(0, len(w), (4000, len(w)))), [2.5, 97.5])
    print(f"  one recording minus same day             {f(np.arange(len(w))):+.2f}  95% [{r[0]:+.2f}, {r[1]:+.2f}]  {len(w)} station-days that have both")
    v = P.strangers(d, z, p)
    print(f"  whales of other days, middle of the draws {v.mean():+.2f}")
    n = np.unique(at[p[:, 0]], return_counts=True)[1]
    s = np.array([np.delete(x, k).sum() for k in range(len(u)) for x in sums(at, z, p)[1:]]).reshape(-1, 2)
    s = s[:, 0] / s[:, 1]
    print(f"  station-days with one pair {(n == 1).sum()} of {len(n)}. Without any one station-day {s.min():+.2f} to {s.max():+.2f}")
    rng = np.random.default_rng(0)
    far = [c[(d["season"][c] == d["season"][a]) & (abs(d["hour"][c] - d["hour"][a]) >= P.AWAY)] for a in p[:, 0]]
    e = [abs(pace[a] - pace[rng.choice(m)]) for a, m in zip(p[:, 0], far) if len(m)]
    say = lambda x: f"{100 * np.expm1(np.mean(x)):.0f}%"
    print(f"  two whales of one recording differ in pace by {say(abs(pace[p[:, 0]] - pace[p[:, 1]]))}, whales of other days by {say(e)}")


def wording(out, works):
    def steady(t):
        i = np.diff(t)
        ok = (i > 0.35) & (i < 2)
        k = ok[1:] & ok[:-1] & (abs(np.diff(i)) < 0.2 * i[:-1])
        return i[1:][k], t[2:][k]

    P.pace = steady
    P.table(out, [Path(x) for x in works], 4)


if __name__ == "__main__":
    day(sys.argv[2:]) if sys.argv[1] == "day" else wording(sys.argv[2], sys.argv[3:])
