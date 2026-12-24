"""After the vote, exploratory: only callers who are 6 dB or more louder on their own tag than on every other one.

Usage: python3 -I experiments/hump-answer/loud.py DIR LAGS      (NumPy, pandas)   LAGS: folder with <tag A>_<tag B>.csv from peaks.py
A call with a marked caller below that margin, or without a measured margin, counts as a call of nobody known. A run may begin only if no such call
came in the 8 s before it, because that call could belong to the same whale.
"""
import importlib.util
import pathlib
import sys

import numpy as np
import pandas as pd

spec = importlib.util.spec_from_file_location("s", pathlib.Path(__file__).with_name("score.py"))
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)
d, need = s.table(sys.argv[1]), 6.
margin = {}
for f in pathlib.Path(sys.argv[2]).glob("*.csv"):
    a, b = f.stem[:9], f.stem[10:]
    for ta, tb, l in pd.read_csv(f)[["t_a", "t_b", "louder_a"]].to_numpy():
        for k, t, v in ((a, ta, l), (b, tb, -l)):
            key = k, round(t, 1)
            margin[key] = min(margin.get(key, 99), v)
low = np.array([w in ("focal", "pfocal") and margin.get((a, round(t, 1)), -99) < need for a, t, w in zip(d.tag, d.t, d.who)])
d.loc[low, "who"] = "unknown"
groups = {}
for g, x in d.groupby("group"):
    c, tags = s.calls(x)
    unclear = c.end.to_numpy()[(c.who == "?").to_numpy()]
    tr = s.trains(c, tags, True)
    groups[g] = {k: (np.array([t for t in st if not ((unclear > t - s.QUIET) & (unclear <= t)).any()]), t_, e) for k, (st, t_, e) in tr.items()}
r, mean, ci, p, each = s.score(groups)
print(f"callers louder by {need:.0f} dB or more: {r} of {sum(v[2] for v in each.values())} runs begin as answers, by chance {mean:.1f} ({ci[0]:.0f} to {ci[1]:.0f}), two-sided p {p:.4f}")
print("  by group: " + ", ".join(f"{g} {a} against {b:.1f} of {m}" for g, (a, b, m) in each.items()))
