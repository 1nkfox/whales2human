"""C2 with B replaced at the same distance from A1. Added after a comment on #1404.

Usage: python3 -I experiments/ending-change/same_distance.py S19A.csv
"""
import importlib.util
import pathlib
import sys

import numpy as np

spec = importlib.util.spec_from_file_location("score", pathlib.Path(__file__).with_name("score.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
d = m.read(sys.argv[1])
pairs, good, t = m.pairs(d), d.Ending.notna().values, d.TsTo.values
rng = np.random.default_rng(3)
for name in m.NAMES:
    z, real, null, weight = d[name].values, [], [], []
    for tag in sorted({p[0] for p in pairs}):
        use = [(a, b, k, t[k] - t[a]) for q, a, b, k, _, _ in pairs if q == tag and k >= 0 and good[k]]
        if len(use) < 10:
            continue
        a, b, k, lag = map(np.array, zip(*use))
        step = z[b] - z[a]
        near = [np.flatnonzero((np.abs(np.log(lag / x)) < np.log(1.25)) & (np.arange(len(lag)) != i)) for i, x in enumerate(lag)]
        ok = [i for i, n in enumerate(near) if len(n)]
        real.append(np.mean([step[i] * z[k[i]] for i in ok]))
        null.append([np.mean([step[i] * z[k[rng.choice(near[i])]] for i in ok]) for _ in range(500)])
        weight.append(len(ok) ** .5)
    w = np.array(weight) / sum(weight)
    fake, now = w @ np.array(null), w @ np.array(real)
    print(f"{name:7} excess {now - fake.mean():+.3f}  p {(1 + np.sum(np.abs(fake - fake.mean()) >= abs(now - fake.mean()))) / 501:.4f}  dates {len(real)}")
