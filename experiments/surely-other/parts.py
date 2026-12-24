"""Recount of @abarsegov's test of one track cut in two (comment on #2671, 24 December), written from the text of their plan. Their program was read and not run.

    python3 parts.py DATA PARTS      DATA from fetch.sh, PARTS a folder with two files of experiments/turned at 475cec12403:
    parts.csv.gz  SHA-256 26223b8f8e6cb570e1b3493b4335f125f184a4589d3989ad7f6d49a9ca1ef966
    gaps.csv      SHA-256 d74f7e5934b038e644aa6a7ab90cc1dd027650a503277600267ca9588524ce4b
    from https://raw.githubusercontent.com/abarsegov/whales2human/475cec12403/experiments/turned/"""
import csv
import gzip
import sys
from pathlib import Path

import numpy as np

import other as O

data, folder = Path(sys.argv[1]), Path(sys.argv[2])


def pk(x):
    return np.array([[float(v) for v in y.split("/")] for y in x.split()]).reshape(-1, 2)


def clear(p):
    k = p[(p[:, 0] > O.LOW) & (p[:, 0] < O.HIGH)]
    return k[0] if len(k) and k[0, 1] >= O.STRONG and (len(k) < 2 or k[0, 1] >= O.LEAD * k[1, 1]) else None


def judge(p, q):
    a, b = clear(p), clear(q)
    if a is None or b is None:
        return None
    g = abs(a[0] - b[0])
    return 1 if g < O.SAME else -1 if g > O.OTHER and not O.shows(p, a[1], b[0]) and not O.shows(q, b[1], a[0]) else 0


def rate(kind, day):
    one, two = np.array(kind) == 1, np.array(kind) == -1
    g = np.unique(day, return_inverse=True)[1]
    k = g.max() + 1
    W = O.draws(k, 4000, seed=1)
    v = (W @ np.bincount(g, two, k)) / np.maximum(W @ np.bincount(g, one, k), 1)
    return f"read as one {one.sum()}, neither {len(kind) - one.sum() - two.sum()}, as two {two.sum()}: {two.sum() / max(one.sum(), 1):.1%} ({np.percentile(v, 2.5):.1%} to {np.percentile(v, 97.5):.1%}) on {k} dates"


bearing = {}
for n, (f, st) in O.PACE.items():
    R = {}
    for r in csv.DictReader(open(data / "aeon" / f)):
        if r["station_day"][:-8] == st:
            R.setdefault(r["recording"], []).append((r["whale"], float(r["bearing"])))
    for rec, v in R.items():
        for w, b in v:
            bearing[n, rec, w] = min([O.turn(b - c) for x, c in v if x != w], default=999.0)
few = {(r["season"], r["recording"], r["whale"]): float(r["under_0.3"]) for r in csv.DictReader(open(folder / "gaps.csv"))}
P = {}
for r in csv.DictReader(gzip.open(folder / "parts.csv.gz", "rt")):
    P.setdefault((r["season"], r["recording"], r["whale"]), {}).setdefault(r["split"], {})[r["part"]] = (pk(r["peaks"]), float(r["from"]), float(r["to"]), int(r["clicks"]))
names = {k[0] for k in P} - {"2022"}
use = [k for k in P if k[0] in names and bearing[k] > 25 and P[k]["time"]["0"][3] >= 150]
one = [k for k in use if few[k] < .05]
print(f"{len([k for k in P if k[0] in names])} tracks outside 2022, {len(use)} with no other within 25 degrees, {len(one)} of them with few quick clicks; {', '.join(sorted(names))}")
entrance = set(O.ENTRANCE)
for split in ("time", "loudness", "mixed"):
    J = [(k, judge(P[k][split]["0"][0], P[k][split]["1"][0])) for k in one]
    J = [(k, j) for k, j in J if j is not None]
    print(split)
    for lab, f in (("all", lambda k: True), ("entrance", lambda k: k[0] in entrance), ("  2023", lambda k: k[0] == "2023"), ("  2024 to 2025", lambda k: k[0] == "2024"), ("inside the Gulf", lambda k: k[0] not in entrance)):
        S = [(k, j) for k, j in J if f(k)]
        print(f"  {lab:18s} {rate([j for _, j in S], [k[0] + k[1].split('.')[1][:8] for k, _ in S])}")
    if split == "time":
        gap = {k: (P[k][split]["1"][1] + P[k][split]["1"][2] - P[k][split]["0"][1] - P[k][split]["0"][2]) / 120 for k, _ in J}
        print(f"  minutes between the middles of the parts: median {np.median(list(gap.values())):.1f}, largest {max(gap.values()):.1f}")
        for lab, lo, hi in (("under 3 minutes", 0, 3), ("3 to 4", 3, 4), ("4 or more", 4, 99)):
            S = [(k, j) for k, j in J if lo <= gap[k] < hi]
            print(f"  {lab:18s} {rate([j for _, j in S], [k[0] + k[1].split('.')[1][:8] for k, _ in S])}")
        S = [(k, judge(P[k][split]['0'][0], P[k][split]['1'][0])) for k in use]
        S = [(k, j) for k, j in S if j is not None]
        print(f"  quick clicks let in {rate([j for _, j in S], [k[0] + k[1].split('.')[1][:8] for k, _ in S])}")

# the same in the next recording: whole tracks, both alone on their bearing, from the tables of #2310
print("whole tracks of two recordings 12 to 27 minutes apart, both with no other whale within 25 degrees")
for lab, group in (("all but 2022", sorted(names)), ("entrance, 2023 to 2025", ["2023", "2024"]), ("  2023", ["2023"]), ("  2024 to 2025", ["2024"]), ("entrance, 2022", ["2022"])):
    N = {}
    for n in group:
        f, st = O.PACE[n]
        peaks = {(r["recording"], r["whale"]): pk(r["peaks"]) for r in csv.DictReader(open(data / "who" / f"{n}-peaks.csv"))}
        T = [(float(r["hour"]), float(r["bearing"]), r["recording"], peaks.get((r["recording"], r["whale"]), np.zeros((0, 2)))) for r in csv.DictReader(open(data / "aeon" / f))
             if r["station_day"][:-8] == st and bearing[n, r["recording"], r["whale"]] > 25]
        T = [x for x in T if clear(x[3]) is not None]
        for x in T:
            for y in T:
                if 0.2 < y[0] - x[0] < 0.45:
                    a = O.turn(x[1] - y[1])
                    N.setdefault(0 if a < 3 else 1 if a < 6 else 2 if a < 12 else 3 if a < 25 else 4, []).append(judge(x[3], y[3]))
    print(f"  {lab:24s} " + "; ".join(f"{b} degrees: one {N.get(i, []).count(1)}, neither {N.get(i, []).count(0)}, two {N.get(i, []).count(-1)}" for i, b in enumerate(("under 3", "3 to 6", "6 to 12", "12 to 25", "over 25"))))
