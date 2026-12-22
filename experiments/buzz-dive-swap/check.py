import hashlib
import itertools
import math
import runpy
import sys
from pathlib import Path

import numpy as np
import pandas as pd


def complete(tag, end):
    span = slice(end-4, end+1)
    return (end >= 4 and all(tag.u[span])
            and np.isfinite([tag.z[span], tag.x[span], tag.s[span]]).all())


def rebuild(a, b):
    pool = []
    last_shallow = -1
    for j, t in enumerate(a.t):
        if a.z[j] < 20:
            last_shallow = j
        if not complete(a, j) or a.z[j] < 20:
            continue
        pool.append(j)
        i = reader["first"](b, t+90)
        if i >= len(b.t) or not complete(b, i-1) or not b.u[i]:
            continue
        if not (b.z[i] >= 20 and np.isfinite(b.x[i])):
            continue

        def cost(k):
            depth = abs(a.z[k]-a.z[j])
            slope = abs((a.z[k]-a.z[k-1]) - (a.z[j]-a.z[j-1]))
            activity = abs(sum(a.x[k-4:k]) - sum(a.x[j-4:j]))
            return depth/100 + slope/30 + abs(a.s[k]-a.s[j])/10 + activity, -k

        choices = [k for k in pool if k < last_shallow and k+5 <= j and a.x[k-1] == a.x[j-1]]
        if choices:
            k = min(choices, key=cost)
            h = max(u for u in range(i-5, i) if b.t[u]+60 <= t)
            yield (int(b.row[i]), int(a.row[j]), int(a.row[k]), a.x[j], a.x[k], b.x[i],
                   b.x[h], cost(k)[0], round(b.t[i]-t-60, 1), last_shallow, not any(b.x[i-2:i]))


def verify(df):
    costs, misses = [], []
    for row in df.itertuples():
        p = [row.H, row.C]
        for base, mark in itertools.product((row.H, row.C), (row.X, row.Z)):
            odds = base/(1-base) * 1.5**(mark-row.q)
            p.append(odds/(1+odds))
        np.testing.assert_allclose(p[2:], [row.D, row.R, row.F, row.G], rtol=0, atol=1e-12)
        costs.append([-math.log(v if row.Y else 1-v) for v in p])
        misses.append([(v >= .5) != row.Y for v in p])
    gain = np.array(costs)[:, 3] - np.array(costs)[:, 2]
    np.testing.assert_allclose(gain, df.saving, rtol=0, atol=1e-12)
    print("loss / misses", np.mean(costs, axis=0), np.sum(misses, axis=0))
    return np.mean(costs, axis=0)


folder, report = map(Path, sys.argv[1:])
root = Path(__file__).resolve().parents[1] / "buzz-direction"
for name, digest in runpy.run_path(str(root / "score.py"))["FILES"]:
    if hashlib.sha256((folder / name).read_bytes()).hexdigest() != digest:
        raise ValueError(name)
reader = runpy.run_path(str(root / "check.py"))
tags = reader["records"](folder)
data = pd.read_csv(report)
results = []
columns = "target cue earlier X Z Y before distance lag run quiet".split()
for pair in reader["SAMPLES"][3:]:
    for a, b in itertools.permutations(pair.split()):
        actual = data[(data.A == a) & (data.B == b)].sort_values("target")
        expected = list(rebuild(tags[a], tags[b]))
        np.testing.assert_allclose(actual[columns].to_numpy(float), expected, rtol=0, atol=1e-10)
    group = int(pair.split()[1][:3])
    df = data[data.group == group].sort_values("target")
    assert set(df.B) == set(pair.split()) == set(df.A)
    print(group, len(df), "different flags", (df.X != df.Z).sum())
    scores = verify(df)
    first = df.drop_duplicates(["A", "earlier"])
    counts = df.earlier.value_counts()
    top = counts[counts == counts.max()].index.min()
    trimmed = df[df.earlier != top]
    print("first use n / saving", len(first), first.saving.mean(),
          "remove row / n / saving", top, len(trimmed), trimmed.saving.mean())
    results.append([*scores, first.saving.mean(), trimmed.saving.mean()])
assert len(data) == data.target.nunique() and set(data.group) == {241, 245, 255, 259}
print("verified", len(data), "equal groups H C D R F G / first / trimmed", np.mean(results, axis=0))
