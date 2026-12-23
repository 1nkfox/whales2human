"""Primary-only recount using raw tick searches and augmented least squares."""
import csv
import hashlib
import sys
from decimal import Decimal
from itertools import accumulate
from math import log
from pathlib import Path

import numpy as np
from scipy.io import loadmat

T = 10_000_000
EARLY = dict(zip("14_106a 14_114b 14_119a 15_061b 15_078a 15_085a 15_090a".split(),
                 [30625, 23360, 33440, 26800, 35570, 34230, np.inf]))
LATE = "15_091a 15_097a 15_100b 16_115b 16_134a".split()


def verify(path, key):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    root = Path(__file__).parents[1]
    pins = [h for name in ("inputs.sha256", "recipient-pace.sha256")
            for h, f in map(str.split, (root / name).read_text().splitlines()) if f == key]
    if set(pins) != {digest}:
        raise ValueError(key)
    return path


def sample(day, data, folder):
    suffix = "13" if day == "16_134a" else "10"
    name = f"sw{day}prh{suffix}.mat"
    mat = loadmat(verify(folder/name, "S06/"+name), squeeze_me=True, variable_names=["p", "pitch", "fs"])
    step = round(T/mat["fs"])
    assert step == (800000 if suffix == "13" else 1000000)
    values = np.column_stack([mat["p"], mat["pitch"]]).astype(float)
    stop = min(len(values)*step, EARLY.get(day, np.inf)*T)
    ticks = np.arange(len(values), dtype=np.int64)*step

    def read(end, depth_only=False):
        first, after = np.searchsorted(ticks, [end-T//2, end])
        block = values[first:after, :1 if depth_only else 2]
        if end-T//2 < 0 or end > stop or not np.isfinite(block).all():
            return np.full(block.shape[1], np.nan)
        return np.median(block, axis=0)

    calls = [(i, rec, role, marks) for i, rec, role, marks in data if rec[2:6] == day[3:]]
    for i, rec, role, marks in calls:
        if role <= 1 or len(marks) < 3:
            continue
        t = marks[0]
        issue = t+8_000_000
        g, h = marks[1]-t, marks[2]-marks[1]
        if min(g, h) < 100000 or marks[2] > issue or issue >= stop:
            continue
        if any(t-20000 <= m <= issue for j, _, _, seq in calls if j != i for m in seq):
            continue
        d, p = read(t)
        d2, p2 = read(t-2*T)
        d5, p5 = read(t-5*T)
        di, pi = read(issue)
        if not (p*(d-d2) > 0):
            continue
        n = -1 if p > 0 else 1
        q = (g-h)/(g+h)
        prior = [r for _, segment, r, seq in calls if segment == rec and t-10*T <= seq[0] < t]
        x = [n, d, d-d2, d-d5, p, p2, p5, di-d, pi-p, prior.count(1), sum(r > 1 for r in prior),
             log((g+h)/T), abs(q), q, n*q]
        y = read(issue+5*T, True)[0]-di
        if np.isfinite([*x, y]).all():
            yield day, i, x, y


def refit(x, y, train):
    center, sd = x[train].mean(axis=0), x[train].std(axis=0)
    z = (x-center)/np.where(sd > 0, sd, 1)
    z[:, np.ptp(x[train], axis=0) == 0] = 0
    design = np.column_stack([np.ones(len(z)), z])
    reg = np.sqrt(10)*np.eye(design.shape[1])[1:]
    coef = np.linalg.lstsq(np.vstack([design[train], reg]), np.r_[y[train], np.zeros(len(reg))], rcond=None)[0]
    return design @ coef, coef[-1]


if __name__ == "__main__":
    source, folder = map(Path, sys.argv[1:])
    data = []
    with verify(source, "S01/sperm-whale-dialogues.csv").open(newline="") as stream:
        for i, row in enumerate(csv.DictReader(stream), 2):
            fields = ["TsTo"] + [f"ICI{k}" for k in range(1, int(row["nClicks"]))]
            marks = tuple(accumulate(round(T*Decimal(row[f])) for f in fields))
            data.append((i, row["REC"], int(row["Whale"]), marks))
    days, ids, x, y = zip(*(r for day in [*EARLY, *LATE] for r in sample(day, data, folder)))
    x, y = np.array(x), np.array(y)
    train = np.isin(days, list(EARLY))
    base, _ = refit(x[:, :-1], y, train)
    augmented, slope = refit(x, y, train)
    print("train", train.sum(), "test", (~train).sum(), "interaction", slope)
    errors = []
    for day in [*EARLY, *LATE]:
        sel = np.array(days) == day
        print("date", day, sel.sum(), "down", sum(x[sel, 0] == 1))
        if day in LATE and sel.any():
            for j in np.flatnonzero(sel):
                print("case", day, ids[j], *(f"{v:.10f}" for v in (y[j], base[j], augmented[j])))
            mse = [np.mean((p[sel]-y[sel])**2) for p in (base, augmented)]
            print("mse", day, *mse)
            errors.append(mse)
    print("equal-date MSE", *np.mean(errors, axis=0))
