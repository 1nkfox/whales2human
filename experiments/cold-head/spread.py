"""After the scores: how much does the pulse interval of one whale move, and between what?

Usage: python3 -I experiments/cold-head/spread.py S19A.csv S06_DIR
Exchanges are split at silences of the wearer over 60 s.
"""
import importlib.util
import pathlib
import sys

import numpy as np
import pandas as pd

spec = importlib.util.spec_from_file_location("score", pathlib.Path(__file__).with_name("score.py"))
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)
d = s.read(*sys.argv[1:3])
rows = []
for tag, g in d.groupby("tag"):
    g = g.sort_values("at")
    run = (g["at"].diff() > 60).cumsum()
    q = g.groupby(run).y.agg(["size", "median", "std"])
    q = q[q["size"] >= 5]
    if len(q) >= 2:
        rows.append((tag, len(q), 100 * q["std"].median(), 100 * q["median"].std(), 100 * (q["median"].max() - q["median"].min())))
t = pd.DataFrame(rows, columns=["tag", "exchanges", "inside", "between", "range"])
print(t.round(2).to_string(index=False))
print(f"median over {len(t)} tags: inside an exchange {t.inside.median():.2f}%, between exchanges {t.between.median():.2f}%, largest shift {t['range'].max():.1f}%")
m = pd.read_csv(sys.argv[1])
m = m[(m.Focal == 1) & (m.Tag != "sw133b")]
v = m[[f"IPI{k}" for k in range(1, 41)]].apply(pd.to_numeric, errors="coerce")
who = v.where(v > 0).median(axis=1).groupby(m.Name).median().sort_values()
gap = 100 * np.diff(np.log(who.values))
print(f"{len(who)} named wearers from {who.iloc[0]:.2f} to {who.iloc[-1]:.2f} ms; neighbors in this list differ by {np.median(gap):.1f}% in the median, {np.sum(gap < 2)} of {len(gap)} by less than 2%")
