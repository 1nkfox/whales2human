"""Reported without a vote: the three years of the Northeast Channel together.

    python3 after.py                reads pace.csv, sides-pace.csv and last-pace.csv, and the three tables of tracks"""
import csv
from pathlib import Path

import numpy as np

import aeon as A
import sides as B

F, P = A.F, A.P
HERE = Path(__file__).resolve().parent
YEARS = {"2023": "", "2022": "sides-", "2024": "last-"}


def tables(stem, years=YEARS):
    """Rows of the Northeast Channel only, one file for each year, written beside nothing: P.read and F.read take paths"""
    import tempfile
    out = []
    for y in years:
        f = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False)
        with open(HERE / f"{YEARS[y]}{stem}.csv") as g:
            f.write(next(g))
            f.writelines(x for x in g if x.split(",")[1].startswith("aeon1"))
        f.close()
        out.append(f.name)
    return out


def ratio(day, week, n, m, reps=4000):
    u, i = np.unique(week, return_inverse=True)
    N, M = np.bincount(i, n), np.bincount(i, m)
    k = np.random.default_rng(0).integers(0, len(u), (reps, len(u)))
    return N.sum() / M.sum(), np.percentile(N[k].sum(1) / M[k].sum(1), [2.5, 97.5]), len(u)


def main():
    show = lambda name, s, c, more: print(f"  {name:52s} {s:+.2f}  95% [{c[0]:+.2f}, {c[1]:+.2f}]  {more}")
    # course
    D, X = [], []
    for path in tables("tracks"):
        day, x = F.pairs(F.read(path)[0])
        D.append(day)
        X.append(x)
    day, x = np.concatenate(D), np.concatenate(X)
    n = x[:, 0] * x[:, 1] * x[:, 2]
    s, c, w = ratio(day, A.weeks(day), n, abs(n))
    show("shared course", s, c, f"{len(day)} pairs, {len(np.unique(day))} station-days, {w} weeks")
    # pace
    d = P.read(tables("pace"))
    p = P.pairs(d)
    z, at = P.centred(d, p), d["station_day"]
    gap = abs(P.turn(d["bearing"][p[:, 0]] - d["bearing"][p[:, 1]]))
    A.alike("  shared pace", d, z, p)
    count = np.log([(d["recording"] == r).sum() for r in d["recording"]])
    A.alike("  shared pace, number of whales taken out", d, A.without(d, p, count), p)
    A.alike("  shared pace, number, noise, loudness, clock out", d,
            A.without(d, p, count, d["noise"], d["snr"], np.sin(np.pi * d["hour"] / 12), np.cos(np.pi * d["hour"] / 12)), p)
    B.contrast("near minus far", d, z, p[gap < 90], p[gap >= 90])
    # being together, or only the same day
    c = np.unique(p)
    q = []
    for v in np.unique(at[c]):
        i = c[at[c] == v]
        a, b = (i[k] for k in np.triu_indices(len(i), 1))
        q.append(np.c_[a, b][d["recording"][a] != d["recording"][b]])
    q = np.vstack(q)
    h = abs(d["hour"][q[:, 0]] - d["hour"][q[:, 1]])
    A.alike("  same day, other recording", d, z, q)
    A.alike("  the same, up to 1.5 hours apart", d, z, q[h <= 1.5])
    A.alike("  the same, 1.5 to 6 hours apart", d, z, q[(h > 1.5) & (h <= 6)])
    A.alike("  the same, more than 6 hours apart", d, z, q[h > 6])
    B.contrast("one recording minus same day", d, z, p, q)
    B.contrast("one recording minus same day within 1.5 hours", d, z, p, q[h <= 1.5])
    # level or change
    e, l = np.log(d["early"]), np.log(d["late"])
    k = p[np.isfinite(e + l)[p].all(1)]
    g = np.clip(l - e, -0.3, 0.3)
    A.alike("  level with level, whales heard in both halves", d, P.centred(d, k), k)
    A.alike("  change with change, the same whales", d, g - np.nanmean(g[np.unique(k)]), k)
    slow = P.centred(d, p)
    m = np.abs(np.log(d["pace"][p[:, 0]]) - np.log(d["pace"][p[:, 1]]))
    rng = np.random.default_rng(0)
    o = [c[(d["season"][c] == d["season"][i]) & (abs(d["hour"][c] - d["hour"][i]) >= P.AWAY)] for i in p[:, 0]]
    o = np.array([abs(np.log(d["pace"][i]) - np.log(d["pace"][rng.choice(j)])) for i, j in zip(p[:, 0], o)])
    print(f"  middle difference in pace: {np.expm1(np.median(m)):.0%} in one recording, {np.expm1(np.median(o)):.0%} for whales of other days. Middle pace {np.median(d['pace'][c]):.2f} s")


if __name__ == "__main__":
    main()
