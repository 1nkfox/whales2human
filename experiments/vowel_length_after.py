"""Later checks for vowel-length-plan.md, all chosen after the score.

python experiments/vowel_length_after.py INPUTS
"""
import math
import pathlib
import sys

import numpy as np
from scipy import stats

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import vowel_length as V  # noqa: E402

every = V.read(sys.argv[1])
rows = [r for r in every if r["whale"] in V.FOUR]
y = np.array([r["y"] for r in rows])
lab = np.array([r["i"] for r in rows])
who = np.array([r["whale"] for r in rows])
start = np.array([r["start"] for r in rows])
agree = np.array([r["agree"] for r in rows])
gs = V.groups(rows)
rng = np.random.default_rng(4)


def ratio(parts):
    """Ratio of sums over bouts with a leave-one-bout-out 95% interval."""
    s = np.array([p for p in parts if p[1]], float)
    b, n = s[:, 0].sum() / s[:, 1].sum(), len(s)
    left = (s[:, 0].sum() - s[:, 0]) / (s[:, 1].sum() - s[:, 1])
    half = stats.t.ppf(.975, n - 1) * math.sqrt((n - 1) / n * ((left - left.mean()) ** 2).sum())
    return f"{b:+.4f} s [{b - half:+.4f}, {b + half:+.4f}], {int(s[:, 1].sum())} changes in {n} bouts"


def jumps(g, z, ok=None):
    """Sum over neighbours with different labels of (i length - a length), and their number."""
    near = start[g[1:]] - start[g[:-1]] - y[g[:-1]] < 10
    turn = (z[1:] != z[:-1]) & near
    if ok is not None:
        turn &= ok[1:] & ok[:-1]
    return (np.where(z[1:], 1, -1) * (y[g[1:]] - y[g[:-1]]))[turn].sum(), turn.sum()


print("A. Change of length where the label changes, i minus a")
parts = [jumps(g, lab[g]) for g in gs if len(g) > 1]
print("all:", ratio(parts))
null_top, null_n = np.zeros(20000), np.zeros(20000)
for g in gs:
    if 0 < lab[g].sum() < len(g):
        t = np.array([jumps(g, np.roll(lab[g], s)) for s in range(len(g))])[rng.integers(len(g), size=20000)]
        null_top, null_n = null_top + t[:, 0], null_n + t[:, 1]
b = sum(p[0] for p in parts) / sum(p[1] for p in parts)
null = null_top / np.maximum(null_n, 1)
print(f"labels rotated inside each bout: two-sided p = {(1 + (abs(null) >= abs(b)).sum()) / 20001:.4f}")
print("both labels confirmed by the automatic class:", ratio([jumps(g, lab[g], agree[g]) for g in gs if len(g) > 1]))
for w in V.FOUR:
    print(f"without {w}:", ratio([jumps(g, lab[g]) for g in gs if len(g) > 1 and who[g[0]] != w]))

print("\nB. Before and after a change of label, signed so that a published-size effect is -0.132")
runs = []
for g in gs:
    cut = [0] + [j for j in range(1, len(g)) if lab[g[j]] != lab[g[j - 1]]] + [len(g)]
    runs.append([g[p:q] for p, q in zip(cut, cut[1:])])
for k in range(4):
    parts = []
    for r in runs:
        d = [(1 if lab[q[0]] else -1) * (y[q[k]] - y[p[-1 - k]]) for p, q in zip(r, r[1:]) if len(p) > k and len(q) > k]
        parts.append((sum(d), len(d)))
    print(f"coda {k + 1} after against coda {k + 1} before:", ratio(parts))

for name, first, last in ("over the two codas before the change", -3, -1), ("over the two codas after it", 0, 2):
    parts = []
    for r in runs:
        d = [(1 if lab[q[0]] else -1) * ((y[p[last]] - y[p[first]]) if first < 0 else (y[q[last]] - y[q[first]])) for p, q in zip(r, r[1:]) if len(p) > 2 and len(q) > 2]
        parts.append((sum(d), len(d)))
    print(name, "(runs of three or more on both sides):", ratio(parts))

print("\nC. All a and i codas of one tag, by the time between them")
edge = [0, 10, 60, 600, 3600, 1e9]
near = [{} for _ in edge[1:]]
for g in V.groups(rows, "tag"):
    for p in g[lab[g]]:
        for q in g[~lab[g]]:
            gap = max(start[p] - start[q] - y[q], start[q] - start[p] - y[p])
            s = near[int(np.searchsorted(edge, gap, side="right")) - 1 if gap > 0 else 0].setdefault((rows[p]["bout"], rows[q]["bout"]), [0, 0])
            s[0] += y[p] - y[q]
            s[1] += 1
for lo, hi, s in zip(edge, edge[1:], near):
    v = np.array(list(s.values()))
    print(f"{lo:g} to {hi:g} s: {v[:, 0].sum() / v[:, 1].sum():+.4f} s, {int(v[:, 1].sum())} pairs from {len(v)} bout pairs")

print("\nD. Whole bouts")
one = [g for g in gs if lab[g].all() or not lab[g].any()]
for w in V.FOUR:
    a = [y[g].mean() for g in one if who[g[0]] == w and not lab[g[0]]]
    i = [y[g].mean() for g in one if who[g[0]] == w and lab[g[0]]]
    if a and i:
        print(f"{w}: bouts of a only {np.mean(a):.3f} s ({len(a)}), of i only {np.mean(i):.3f} s ({len(i)}), difference {np.mean(i) - np.mean(a):+.3f}")
print("days with both labels, i minus a:", {rows[g[0]]["tag"]: round(float(y[g][lab[g]].mean() - y[g][~lab[g]].mean()), 3) for g in V.groups(rows, "tag") if 0 < lab[g].sum() < len(g)})
within = sum(((y[g] - y[g].mean()) ** 2).sum() for g in gs)
print(f"share of the spread of all lengths that lies between bouts: {1 - within / ((y - y.mean()) ** 2).sum():.2f}")
