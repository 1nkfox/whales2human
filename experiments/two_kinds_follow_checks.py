"""Checks of two-kinds-follow-plan.md, and later ones marked "added". python experiments/two_kinds_follow_checks.py INPUTS"""
import collections
import sys

import numpy as np

import two_kinds as K
import two_kinds_follow as F

root = sys.argv[1]
ALL = {**F.KNOWN, **{w: v for w, v in F.NEW.items()}}


def sounds(rr):
    x, owner, order, _ = K.spectra(root, rr)
    n = np.bincount(owner, minlength=len(rr))
    mean = lambda v: np.bincount(owner, v, minlength=len(rr)) / np.maximum(n, 1)
    p = np.exp(x)
    y, c = mean(np.log(F.HZ[x.argmax(1)])), mean(np.log((p * F.HZ).sum(1) / p.sum(1)))
    return [dict(r, y=a, cen=b) for r, a, b, m in zip(rr, y, c, n) if m]


auto = {int(r["codanum"]): r["autovbycoda"] for r in K.table(root, "S58B/codasp.csv")}
new = sounds(F.rows(root, F.NEW))
names, B, S = F.slopes(new)
F.report("planned", new)
F.report("centroid", [dict(r, y=r["cen"]) for r in new])
F.report("30 m and deeper", [r for r in new if r["z"] >= 30])
F.report("only 1+1+3", [r for r in new if r["cell"][1] == "1+1+3"])
F.report("only 5R1", [r for r in new if r["cell"][1] == "5R1"])
print("equal weights:", round(float(B.mean()), 4), "| sd of whales", round(float(B.std(ddof=1)), 4))
for w in names:
    keep = [r for r in new if r["whale"] != w]
    print("  without", w, "T %+.4f [%+.4f, %+.4f]" % F.pooled(*F.slopes(keep)[1:]))
print("added: automatic label a too"), F.report("  ", [r for r in new if auto.get(r["k"]) == "a"])

fork = sounds(F.rows(root, F.AGAIN))
F.report("FORK on two other days", fork) if len(F.slopes(fork)[0]) > 1 else print("FORK on two other days:", [round(float(v[0]), 3) for v in F.slopes(fork)[1:]], len(fork), "codas")
ii = sounds(F.rows(root, ALL, "i"))
F.report("i codas, all whales with S of 0.5 or more", ii)
old = sounds(F.rows(root, F.KNOWN))
F.report("a codas, known whales", old)
shallow = lambda rr: [r for r in rr if r["z"] < 30]
F.report("added: a codas above 30 m, all whales", shallow(old + new))
F.report("added: i codas above 30 m, all whales", shallow(ii))

# added: time inside the cell as a rival of depth, and the order of codas kept
level = {}
with open(K.checked(root, "S182C/clickspec.csv"), encoding="utf-8-sig") as f:
    cols = [i for i, h in enumerate(f.readline().strip().split(",")) if i > 1 and 1000 <= float(h) < 10000]
    for line in f:
        v = line.rstrip("\n").split(",")
        level.setdefault(int(float(v[0])), []).append(np.mean([np.log(float(v[i])) for i in cols]))
new = [dict(r, level=float(np.mean(level[r["k"]]))) for r in new]
x, y = F.centred(new, "x"), F.centred(new, "y")
who, cells = np.array([r["whale"] for r in new]), [r["cell"] for r in new]
for key in ("t", "level"):
    c, got = F.centred(new, key), []
    for w in names:
        m = who == w
        left = x[m] - c[m] * (c[m] @ x[m]) / (c[m] @ c[m])
        got.append((w, left @ y[m] / (left @ left), left @ left))
    got = [g for g in got if g[2] >= F.MIN_SXX]
    print(f"added: {'time' if key == 't' else 'loudness'} held fixed as a straight line inside cells:", ", ".join(f"{w} {b:+.3f} (S {q:.1f})" for w, b, q in got),
          "T %+.4f [%+.4f, %+.4f]" % F.pooled(np.array([g[1] for g in got]), np.array([g[2] for g in got])))
rng, null = np.random.default_rng(K.SEED), []
groups = [np.flatnonzero([d == c for d in cells]) for c in dict.fromkeys(cells)]
for _ in range(20000):
    v = y.copy()
    for g in groups:
        v[g] = np.roll(y[g], rng.integers(len(g)))
        if rng.random() < .5:
            v[g] = v[g][::-1]
    null.append(sum(x[who == w] @ v[who == w] for w in names) / S.sum())
obs = sum(x[who == w] @ y[who == w] for w in names) / S.sum()
print(f"added: sounds rotated and flipped inside cells, order kept, slope over all whales {obs:+.4f}, two-sided p {(1 + (np.abs(null) >= abs(obs) - 1e-12).sum()) / 20001:.5f}")

print("added: loudest frequency in kHz of a and i codas by depth, all whales, median of codas (codas, whales)")
edges = [0, 5, 10, 20, 30, 50, 100, 200, 1000]
for lab, rr in (("a", old + new), ("i", ii)):
    for typ in (None, "1+1+3"):
        out = []
        for lo, hi in zip(edges, edges[1:]):
            q = [r for r in rr if lo <= max(r["z"], 0) < hi and typ in (None, r["cell"][1])]
            out.append(f"{lo}-{hi} m {np.exp(np.median([r['y'] for r in q])) / 1000:.2f} ({len(q)}, {len({r['whale'] for r in q})})" if q else f"{lo}-{hi} m none")
        print("  ", lab, typ or "all types", "; ".join(out))

print("added: at 5 to 20 m, a against i on an axis from the other whales. Clicks by score, 0 = mean i, 1 = mean a of the same tag")
tags = {"ATWOOD": "sw061b", "FORK": "sw085a", "FORK 2": "sw078a", "PINCHY": "sw090a"}
data = {}
for w, tag in tags.items():
    cs, xx, owner, _, _ = K.load(root, (tag,))
    z = np.array([cs[o]["z"] for o in owner])
    m = (z >= 5) & (z < 20)
    data[w] = xx[m], np.array([cs[o]["hand"] or "?" for o in owner])[m], owner[m], np.array([cs[o]["bout"] for o in owner])[m]
total = np.zeros(6, int)
for w, (xx, h, o, bt) in data.items():
    a = np.mean([v[0][v[1] == "a"].mean(0) - v[0][v[1] == "i"].mean(0) for q, v in data.items() if q[:4] != w[:4] and min((v[1] == "a").sum(), (v[1] == "i").sum()) > 0], 0)
    s = xx @ a
    u = (s - s[h == "i"].mean()) / (s[h == "a"].mean() - s[h == "i"].mean())
    c = np.histogram(u, [-9, -.1, .3, .7, 1.1, 1.5, 9])[0]
    sd = [u[h == v].std() for v in "ia"]
    print(f"   {w}: {len(set(o[h == 'i']))} i and {len(set(o[h == 'a']))} a codas; below -.1, to .3, to .7, to 1.1, to 1.5, above: {c}; middle {K.middle(u).mean():.3f}; sd i {sd[0]:.2f}, a {sd[1]:.2f}")
