"""After the score: usual clicks alone. Usage: usual.py clall.txt ListOfTagsUsed.txt sizefromIPIs.xlsx

Some lists hold the fast clicks of a chase, others do not. So the number of all clicks cannot be compared between tags.
Here a click counts if the gap after it is 0.25 to 4 s. Also: the share of fast clicks and of pauses by tag.
"""
import importlib.util
import pathlib
import sys

import numpy as np
import pandas as pd

here = pathlib.Path(__file__).with_name("score.py")
spec = importlib.util.spec_from_file_location("score", here)
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)
src = here.read_text()
old = "v.append((np.log(t[b - 1] - t[a]), np.log(b - a),"
assert old in src
g = {"__name__": "usual"}
exec(compile(src.replace(old, "v.append((np.log(t[b - 1] - t[a]), np.log(((h > .25) & (h < 4)).sum()),"), "usual", "exec"), g)
d, all_clicks = g["table"](), s.table()
d["fast"] = 1 - np.exp(d.number.values - all_clicks.number.values)
d["share"] = np.exp(d.number + d.gap - d.time)  # usual clicks times their gap, as a share of the hunt
print("clicks with a gap below 0.25 s or above 4 s, share of all listed, median and range by place: " + ", ".join(f"{p} {100 * q.fast.median():.0f}% ({100 * q.fast.min():.0f} to {100 * q.fast.max():.0f})" for p, q in d.groupby("place")))
sets = [("all tags", d), ("tags with under 10% of fast clicks", d[d.fast < .1].reset_index(drop=True)), ("without Norway", d[d.place != "Norway"].reset_index(drop=True)), ("without Norway and Kaikoura", d[~d.place.isin(["Norway", "Kaikoura"])].reset_index(drop=True))]
for word, q in sets:
    for how, w in (("", ""), ("place", ", place taken out"), ("depth", ", depth taken out")):
        if how and word != "all tags":
            continue
        m, lo, hi = s.ci(q, q[list(s.NAMES)].values, how)
        print(f"usual clicks, {word}{w}, {len(q)} tags: " + "; ".join(f"{k} {a:+.2f} ({b:+.2f} to {c:+.2f})" for k, a, b, c in zip(s.NAMES, m, lo, hi)) + (f" -> {s.verdict(lo, hi)}" if not how else ""))
for p, q in d.groupby("place"):
    print(f"   {p}: {len(q)} tags, {np.exp(q['size'].median()):.1f} m, gap {np.exp(q.gap.median()):.2f} s, hunt {np.exp(q.time.median()) / 60:.0f} min, {np.exp(q.number.median()):.0f} usual clicks, filling {100 * q.share.median():.0f}% of the hunt")
