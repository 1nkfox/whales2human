"""Looked at after the score of other.py, no vote.   python3 after.py DATA"""
import sys
from pathlib import Path

import numpy as np

import other as O

data = Path(sys.argv[1])
d = O.load(data, O.ENTRANCE)
curve = O.make_curve(d)
H, k = O.background(d, "day", O.CLOSE), d["day"].max() + 1
W = O.draws(k, 4000)
m = ~d["far"] & (d["kind"] == -1)


def table(d, m):
    b, a = d["b"][m], d["a"][m]
    return O.table(b, d["z"][a], d["z"][b], O.turn(d["bear"][a] - d["bear"][b]) < O.CLOSE, d["anchor"][m], d["day"][b], k)


q = lambda x: f"({np.nanpercentile(x, 2.5):+.2f} to {np.nanpercentile(x, 97.5):+.2f})"
S = table(d, m)


def bracket(S, H):
    """As in the plan, but a true same whale is only as close as all pairs of one spacing, chance pairs included. This makes misreading as large as it can be"""
    s1, sw, sa, su = H[..., 1] / H[..., 0], H[..., 3] / H[..., 2], S[..., 1] / S[..., 0], S[..., 3] / S[..., 2]
    return [np.interp(np.clip((su - x) / (s1 - x), 0, 1), *curve) for x in (sa, sw)]


print("one whale as close as all pairs of one spacing, 59.2% and not 84.3%")
for lab, v, w in zip(("E_lo", "E_hi"), bracket(S.sum(0), H.sum(0)), bracket(W @ S, W @ H)):
    print(f"  {lab} {v:+.2f} {q(w)}")
v, w = O.numbers(S.sum(0), H.sum(0), curve), O.numbers(W @ S, W @ H, curve)
print(f"what is left of the finding with all of E_hi taken off: {v['b_all'] - v['E_hi']:+.2f} {q(w['b_all'] - w['E_hi'])}, above 0 in {np.mean(w['b_all'] > w['E_hi']):.1%} of draws")
print("slope on anchored whales only")
e = O.load(data, O.ENTRANCE, apart=O.CLOSE)
far_apart = O.turn(d["bear"][d["b"]] - d["bear"][d["a"]]) >= O.CLOSE
for lab, x, use in (("as planned", d, m), ("pair itself 12 degrees or more apart", d, m & far_apart), ("anchor 12 degrees or more from its partner", e, ~e["far"] & (e["kind"] == -1))):
    s = table(x, use)
    r = W @ s
    print(f"  {lab:46s} {s[:, 4].sum() / s[:, 5].sum():+.2f} {q(r[:, 4] / r[:, 5])}  {s[:, 0].sum():.0f} pairs, {len(np.unique(x['b'][use & x['anchor']]))} whales, {(s[:, 0] > 0).sum()} dates")
s = table(d, m)
lo = []
for g in np.flatnonzero(s[:, 0]):
    r = np.delete(s, g, 0).sum(0)
    lo.append(r[4] / r[5])
print(f"  leaving out one date at a time {min(lo):+.2f} to {max(lo):+.2f}")
# chance: anchored whales with their earlier whale taken from 24 to 72 hours away
r, pool = np.random.default_rng(5), {}
for n in np.flatnonzero(d["far"] & (d["kind"] == -1)):
    pool.setdefault(d["b"][n], []).append(d["a"][n])
    pool.setdefault(d["a"][n], []).append(d["b"][n])
n = np.flatnonzero(m & d["anchor"])
n = n[[x in pool for x in d["b"][n]]]
b = d["b"][n]
real = O.slopes(b, d["z"][d["a"][n]], d["z"][b], np.ones(len(b), bool), d["day"][b], k).sum(0)
z = []
for _ in range(4000):
    a = np.array([pool[x][r.integers(len(pool[x]))] for x in b])
    t = O.slopes(b, d["z"][a], d["z"][b], np.ones(len(b), bool), d["day"][b], k).sum(0)
    z.append(t[0] / t[1])
z = np.array(z)
print(f"  {len(n)} pairs that can be swapped: {real[0] / real[1]:+.2f}, whales of other days in their place {z.mean():+.2f}, 95% below {np.percentile(z, 95):+.2f}, as high in {((z >= real[0] / real[1]).sum() + 1) / 4001:.4f}")
