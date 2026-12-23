"""Recount the primary rise forecast by walking backward from each third mark."""
import sys
from functools import cache
from math import log, log1p
from pathlib import Path

import numpy as np
from scipy.io import loadmat

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import EARLY, LATE, T, read_calls, refit, verify


def episodes(day, data, folder):
    name = f"sw{day}prh{13 if day == '16_134a' else 10}.mat"
    mat = loadmat(verify(folder/name, "S06/"+name), squeeze_me=True, variable_names=["p", "pitch", "fs"])
    step = 800000 if day == "16_134a" else 1000000
    assert step*mat["fs"] == T
    stop = min(len(mat["p"])*step, EARLY.get(day, np.inf)*T)

    @cache
    def read(t, field="p"):
        if t < T or t > stop:
            return np.nan
        # Half-open window on ticks at multiples of step.
        block = mat[field][(t-T+step-1)//step:(t+step-1)//step].astype(float)
        return np.median(block) if np.isfinite(block).all() else np.nan

    @cache
    def rising(t):
        d, before = read(t), read(t-2*T)
        if not np.isfinite(d+before):
            return None
        return bool(d > 1 and before-d >= .20)

    calls = [c for c in data if c[1][2:6] == day[3:]]
    ordered = sorted((m[2], i, rec, m) for i, rec, r, m in calls if r > 1 and len(m) >= 3)
    used = set()
    for t, i, rec, marks in ordered:
        start, second = marks[:2]
        a, b = second-start, t-second
        if min(a, b) < 100000 or t >= stop:
            continue
        if any(start-20000 <= v <= t for j, _, _, seq in calls if j != i for v in seq):
            continue
        if not (rising(start) and rising(t)):
            continue
        k = t//T
        while k >= 3 and rising(k*T):
            k -= 1
        if k >= start//T or (k >= 3 and rising(k*T) is None) or k+1 in used:
            continue
        depth = [read(t-j*T) for j in range(6)]
        pitch, earlier = read(t, "pitch"), read(t-2*T, "pitch")
        if not np.isfinite([*depth, pitch, earlier]).all():
            continue
        v = (depth[2]-depth[0])/2
        q = (a-b)/(a+b)
        prior = [r for _, seg, r, seq in calls if seg == rec and start-10*T <= seq[0] < start]
        x = [log(depth[0]), v, (depth[5]-depth[0])/5, pitch, pitch-earlier, log1p((t-(k+1)*T)/T),
             min(60, (depth[0]-1)/v), np.abs(np.diff(depth)).sum(), prior.count(1),
             sum(r > 1 for r in prior), log((a+b)/T), abs(q), q]
        used.add(k+1)  # Keep the first decision even if the outcome is censored.
        end = (t//T+1)*T
        while end <= t+60*T and rising(end):
            end += T
        if end > t+60*T:
            if t+60*T <= stop and np.isfinite(read(t+60*T)):
                yield i, x, 60.
        elif rising(end) is False:
            yield i, x, (end-t)/T


if __name__ == "__main__":
    s01, folder, s19 = map(Path, sys.argv[1:])
    calls = list(read_calls(s01, False))
    calls.extend(c for c in read_calls(s19, True) if c[1][2:6] == "103a")
    rows = []
    for day in [*EARLY, *sorted(LATE+["16_103a"])]:
        group = list(episodes(day, calls, folder))
        print("date", day, len(group))
        rows.extend((day, *r) for r in group)
    days, ids, x, y = zip(*rows)
    x, y = np.array(x), np.array(y)
    train = np.isin(days, list(EARLY))
    base, _ = refit(x[:, :-1], y, train)
    aug, slope = refit(x, y, train)
    print("train", train.sum(), "test", (~train).sum(), "slope", slope)
    pred = np.clip(np.column_stack([base, aug]), 0, 60)
    errors = []
    for day in sorted(set(days)-EARLY.keys()):
        sel = np.array(days) == day
        for j in np.flatnonzero(sel):
            print("case", day, ids[j], *(f"{v:.8f}" for v in (y[j], *pred[j])))
        mae = np.abs(y[sel, None]-pred[sel]).mean(axis=0)
        print("MAE", day, *mae)
        errors.append(mae)
    if errors:
        print("equal-date MAE", *np.mean(errors, axis=0))
