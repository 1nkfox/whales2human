"""Second calculation of the days needed. Usage: check.py S19A.csv S06_DIR

Shares no code with power.py. Rotations come from quaternions, matched moments from
a full one-second grid and significance from a sign-flip test.
"""
import glob
import sys

import numpy as np
import pandas as pd
from scipy.io import loadmat
from scipy.spatial.transform import Rotation

random = np.random.RandomState(7)
table = pd.read_csv(sys.argv[1])
table = table[(table.Tag != "sw133b") & table.Focal.notna()]
table["day"] = table.Date.str.replace("מרץ", "03").str.replace("מאי", "05")
NAMES, RATES = ["Voice", "Dive", "Turn", "Effort"], [0, .05, .1, .2, 1 / 3]


def seconds(tag):
    """Depth, orientation and rotation speed once a second."""
    m = loadmat(glob.glob(f"{sys.argv[2]}/*_{tag[2:]}prh*.mat")[0])
    fs = float(m["fs"][0, 0])
    at = np.round(np.arange(0, len(m["p"]) / fs - 1) * fs).astype(int)
    angle = np.c_[m["head"][at], -m["pitch"][at], m["roll"][at]]
    good = np.isfinite(angle).all(1)
    turn = Rotation.from_euler("ZYX", np.where(good[:, None], angle, 0))
    speed = np.degrees((turn[:-1].inv() * turn[1:]).magnitude())
    return m["p"][at, 0], turn.apply([1, 0, 0]), np.r_[speed, 0], good


def outcomes(depth, axis, speed, good, own):
    n = len(depth)
    y = np.full((n, 4), np.nan)
    for t in range(10, n - 11):
        if not good[t - 10:t + 11].all():
            continue
        a, b = axis[t - 10:t].mean(0), axis[t:t + 10].mean(0)
        y[t] = (((own > t) & (own <= t + 10)).any(), (depth[t + 10] - 2 * depth[t] + depth[t - 10]) / 10,
                np.degrees(np.arctan2(np.linalg.norm(np.cross(a, b)), a @ b)),
                np.log((speed[t:t + 9].sum() + 1e-6) / (speed[t - 10:t - 1].sum() + 1e-6)))
    return y


def prepared(tag, rows):
    depth, axis, speed, good = seconds(tag)
    other = rows[rows.Focal == 0]
    ends = np.sort((other.TsTo + other.Duration).values)
    if not len(ends):
        return None
    y = outcomes(depth, axis, speed, good, rows[rows.Focal == 1].TsTo.values)
    near = y[max(0, int(ends[0]) - 600):int(ends[-1]) + 600]
    top = np.nanpercentile(near, 90, axis=0)
    top[0] = 1
    return depth, y, top, ends


def moved(item, offset):
    depth, y, top, ends = item
    for z in np.round(ends + offset).astype(int):
        if not 0 <= z < len(y) or not np.isfinite(y[z]).all():
            continue
        lo, hi = max(0, z - 300), min(len(y), z + 301)
        grid = np.r_[lo:max(lo, z - 9), min(hi, z + 10):hi]
        grid = grid[(np.abs(depth[grid] - depth[z]) <= max(5, .25 * abs(depth[z]))) & np.isfinite(y[grid, 1])]
        if len(grid):
            yield y[z] - y[random.permutation(grid)[:10]].mean(0), np.maximum(top - y[z], 0)


def main():
    scores = []
    for _day, group in table.groupby("day"):
        items = [i for i in (prepared(tag, rows) for tag, rows in group.groupby("Tag")) if i]
        rows = []
        for _ in range(60):
            got = [g for i in items for g in moved(i, random.uniform(30, 600) * random.choice([-1, 1]))]
            if len(got) >= 5:
                base, gain = map(np.array, zip(*got))
                u = random.rand(len(got))
                rows.append([(base + gain * (u < q)[:, None]).mean(0) for q in RATES])
        if len(rows) >= 30:
            scores.append(np.array(rows))
    print("dates", len(scores))
    sizes = [n for n in range(4, 61)] + list(range(64, 161, 4))
    result = np.zeros((len(sizes), len(RATES), 4))
    alarms = np.zeros(4)
    for i, n in enumerate(sizes):
        days = random.randint(0, len(scores), (1000, n))
        x = np.array([[scores[d][random.randint(len(scores[d]))] for d in row] for row in days])
        flips = random.choice([-1, 1], (999, n))
        for j in range(len(RATES)):
            for k in range(4):
                v = x[:, :, j, k]
                real, null = v.sum(1), np.abs(v @ flips.T)
                p = (1 + (null >= np.abs(real)[:, None] - 1e-9).sum(1)) / 1000
                result[i, j, k] = ((p <= .05) & (real > 0)).mean()
                if n == len(scores) and j == 0:
                    alarms[k] = (p <= .05).mean()
    print("false alarms", dict(zip(NAMES, alarms.round(3).tolist())))
    for k, name in enumerate(NAMES):
        for j, q in enumerate(RATES[1:], 1):
            low = np.flatnonzero(result[:, j, k] < .8)
            last = low[-1] + 1 if len(low) else 0
            print(f"{name:6} q {q:.2f}  N80 {sizes[last] if last < len(sizes) else None}")


main()
