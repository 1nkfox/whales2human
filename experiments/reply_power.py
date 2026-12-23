"""Could the twenty retired reply tests on S01 have found an effect? See reply-power-plan.md.

python3 -I experiments/reply_power.py --dialogues CSV --test rare_invites [--reproduce] [--worlds 200]

Imports each test's own program unchanged (cases, baseline, model, folds and rule). Every reply stays as recorded, with all its
dependence. Only the cues are handed out again, within the strata in which the test shuffles them, so that a chosen link exists.
"""
import argparse
import importlib
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
TESTS = """regular_invites fast_invites rare_invites quick_answer_quick_return speedup_invites opener_invites opening_pause_invites
floor_holding stereotyped_run interrupted_yields switch_contagion matched_repeats long_coda_long_pause rare_answers_rare count_direction
cross_transition tempo_following regularity_following ending_following change_following""".split()
SIZES = (0, .1, .2, .3, .4, .5)
LIMIT, SWEEPS = .05 / 21, 300


def load(name, path):
    m = importlib.import_module(name)
    recs = m.read(Path(path))
    freq = m.frequencies(recs)
    cs = m.collect(recs, m.DEV, freq, Counter())
    return m, cs, m.folds(m.views_of(recs, freq, cs))


def strata(cs):
    g = defaultdict(list)
    for i, c in enumerate(cs):
        g[c["tag"], c["k"]].append(i)
    return [np.array(v) for v in g.values() if len(v) > 1]


def pull(m, cs, r):
    """Weight of each case for a cue one unit higher, for a link of size r (a correlation) beyond the baseline."""
    y = np.array([c["y"] for c in cs], float)
    sd = m.cue_values(cs).std()
    if m.KIND == "binary":                       # log odds per standard deviation of the cue, on the scale of a correlation
        return lambda v: np.pi / 3 ** .5 * r / (1 - r * r) ** .5 / sd * y * v
    if m.KIND == "multiclass":
        same = np.array([c["f"] for c in cs])[:, None] == y
        q = same.mean()
        return lambda v: np.pi / 3 ** .5 * r / (1 - r * r) ** .5 / (q * (1 - q)) ** .5 * (v == y)
    X = np.column_stack([np.ones(len(cs)), np.array([c["base"] for c in cs], float)])
    e = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    return lambda v: r / (1 - r * r) / sd / e.std() * e * v


def plant(m, cs, groups, weight, rng):
    """Draw an order of the cues with probability proportional to exp(total weight), by swaps inside strata.
    For yes/no replies this is the exact law of the cues under a logistic link, given the replies."""
    order = m.shuffle(cs, rng)
    now = weight(m.cue_values(cs, order))
    for _ in range(SWEEPS):
        a, b = [], []
        for g in groups:
            p = rng.permutation(g)
            h = len(p) // 2
            a.append(p[:h])
            b.append(p[h:2 * h])
        a, b = np.concatenate(a), np.concatenate(b)
        new = order.copy()
        new[a], new[b] = order[b], order[a]
        w = weight(m.cue_values(cs, new))
        take = np.log(rng.random(len(a))) < w[a] + w[b] - now[a] - now[b]
        a, b = a[take], b[take]
        order[a], order[b] = new[a], new[b]
        now[a], now[b] = w[a], w[b]
    return order


def coefficient(m, cs, order):
    if m.KIND == "multiclass":
        return 1.
    A = np.column_stack([np.array([c["base"] for c in cs], float), m.cue_values(cs, order)])
    return float(m.fit(A, np.array([c["y"] for c in cs], float))[1][-1])


def link(m, cs, order=None):
    """Partial correlation of cue and reply beyond the baseline, all cases together. For the class test, the share of same classes."""
    v, y = m.cue_values(cs, order), np.array([c["y"] for c in cs], float)
    if m.KIND == "multiclass":
        return (v == y).mean()
    X = np.column_stack([np.ones(len(cs)), np.array([c["base"] for c in cs], float)])
    v, y = (u - X @ np.linalg.lstsq(X, u, rcond=None)[0] for u in (v, y))
    return float(v @ y / (v @ v * (y @ y)) ** .5)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--dialogues", required=True)
    a.add_argument("--test", choices=TESTS, required=True)
    a.add_argument("--reproduce", action="store_true")
    a.add_argument("--worlds", type=int, default=200)
    a.add_argument("--sizes", type=float, nargs="+", default=SIZES)
    a = a.parse_args()
    m, cs, fs = load(a.test, a.dialogues)
    per = lambda order=None: np.array([b - x for b, x, _, _ in m.lodo(fs, order).values()])
    real = per()
    n = [len(f[2]) for f in fs.values()]
    print(f"{a.test}: {m.KIND}, {len(cs)} cases, by date {n}, gain {real.mean():+.5f}, {(real > 0).sum()}/{len(real)} dates, coefficient {coefficient(m, cs, None):+.4f}, link {link(m, cs):+.3f}", flush=True)
    if a.reproduce:
        return
    rng = np.random.default_rng(1)
    # A shuffled planted cue is a shuffled cue, so one set of shuffles serves every world.
    null = np.sort([per(m.shuffle(cs, rng)).mean() for _ in range(1000)])
    p_of = lambda g: (1 + (null >= g).sum()) / 1001
    print(f"  shuffled 95th percentile {np.quantile(null, .95):+.5f}, p {p_of(real.mean()):.4f}")
    groups = strata(cs)
    for r in a.sizes:
        weight, out = pull(m, cs, r), []
        for w in range(a.worlds):
            rng = np.random.default_rng([w, int(100 * r)])
            order = plant(m, cs, groups, weight, rng)
            g = per(order)
            ok = g.mean() > 0 and coefficient(m, cs, order) > 0
            p = p_of(g.mean())
            out.append((ok and (g > 0).sum() >= 5 and p <= LIMIT, ok and p <= .05, not ok, g.mean() <= real.mean(), g.mean(), link(m, cs, order)))
        out = np.array(out, float)
        s = out[:, :4].mean(0) * 100
        print(f"  size {r:.1f}: frozen rule {s[0]:.0f}%, single test at .05 {s[1]:.0f}%, verdict FAIL {s[2]:.0f}%, gain no better than the real one {s[3]:.0f}%, median gain {np.median(out[:, 4]):+.5f}, link reached {np.median(out[:, 5]):+.3f}", flush=True)


if __name__ == "__main__":
    main()
