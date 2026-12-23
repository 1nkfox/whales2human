"""Chosen after the score: do listeners move by kind of remark at all, and how much data would the test need?

  posthoc.py ZIP            all remarks of all listeners
  posthoc.py ZIP --need     random shares of them: how often do steps 1 and 2 of T-1079 pass?
"""
import multiprocessing as mp
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import score  # noqa: E402

KINDS = ["backchannel", "fragment", "inform", "assess", "suggest", "ask"]
SIZE, DRAWS = 27, 2000            # calls in an exchange, as in the whale data on average


def everyone(strangers, start, rng, quiet=False):
    """All usable calls of all listeners, cut into exchanges of 27."""
    out, meetings = [], sorted({m for m, _ in score.P})
    for (m, w), q in sorted(score.P.items()):
        if not q["complete"]:
            continue
        d = m
        while strangers and d[:-1] == m[:-1]:
            d = meetings[rng.integers(len(meetings))]
        v = score.heard(d, w if (d, w) in score.P else "A")
        k = np.flatnonzero(score.usable(q, v))
        rows = [k[i:i + SIZE] for i in range(0, len(k) - score.whale.LEAST, SIZE)]
        rows = [r for r in rows if len(r) >= score.whale.LEAST]
        out.append({"who": m[:-1] + w, "date": m, "q": q, "heard": v, "rows": rows})
    return score.table(out, start=start, quiet=quiet), out


def total(e, kind, who, n):
    """The pair sum of the kind likeness: products of sums per listener and kind, own pairs taken out."""
    cell, size = 6 * who + kind, 6 * len(n)
    s = np.stack([np.bincount(cell, v, size) for v in (e / np.sqrt(n[who])[:, None]).T], 1).reshape(len(n), 6, -1)
    return (s.sum(0) ** 2 - (s ** 2).sum(0)).sum(0)


def whole(name, t, length=False):
    who = np.unique(t["who"], return_inverse=True)[1]
    c = score.whale.Codas(t["date"], t["who"], t["ex"], None, t["call"][:, 0], None)
    e = np.hstack([score.whale.steady(score.whale.surprise(t[v + "y"], t[v + "x"], c.whale), c) for v in ("after", "before")])
    kind, n = t["call"][:, 3].astype(int), np.bincount(who).astype(float)
    if length:                                                # six equal classes of length in place of the kinds
        took = t["call"][:, 1] - t["call"][:, 0]
        kind = np.searchsorted(np.quantile(took, np.arange(1, 6) / 6), took)
    rng, real = np.random.default_rng(1), total(e, kind, who, n)
    turn = score.whale.rotations(t["ex"], DRAWS, rng)
    null = np.array([total(e[turn[:, i]], kind, who, n) for i in range(DRAWS)])
    z = (real - null.mean(0)) / null.std(0)
    p = (1 + (null >= real).sum(0)) / (1 + DRAWS)
    print(f"{name}: {len(e)} calls, {len(n)} listeners")
    print("  z after ", *(f"{v:6.2f}" for v in z[:5]), "  p", *(f"{v:.4f}" for v in p[:5]))
    print("  z before", *(f"{v:6.2f}" for v in z[5:]), "  p", *(f"{v:.4f}" for v in p[5:]), flush=True)
    return e, kind, who


def by_kind(name, sample):
    """Share of time nodding in agreement: 3 s before the remark, during it, the 5 s after. Mean of listeners."""
    print(name, "share of time in a nod of agreement: 3 s before, during, first 2 s after, 5 s after (listeners)")
    rows = {}
    for d in sample:
        if d["rows"]:
            v, f = d["heard"][np.concatenate(d["rows"])], score.cover(d["q"]["layers"][0])
            a, b = v[:, 0], v[:, 1]
            x = np.column_stack([(f(a) - f(a - 3)) / 3, (f(b) - f(a)) / np.maximum(b - a, .01), (f(b + 2) - f(b)) / 2, (f(b + 5) - f(b)) / 5])
            for k in range(6):
                m = (v[:, 3] == k) & (b - a > .05)
                if m.sum() >= 5:
                    rows.setdefault(k, []).append(x[m].mean(0))
    for k in range(6):
        r = np.array(rows[k])
        print(f"  {KINDS[k]:12}", *(f"{v:.3f}" for v in r.mean(0)), f" ({len(r)})", flush=True)


def need(job):
    """Steps 1 and 2 on a random share of the exchanges of all listeners. There is no largest date to leave out."""
    calls, strangers, start, s = job
    rng = np.random.default_rng([2, calls, strangers, start, s])
    t = FULL[strangers, start]
    size = np.bincount(t["ex"])
    order = rng.permutation(len(size))
    chosen = order[:np.searchsorted(np.cumsum(size[order]), calls) + 1]
    m = np.isin(t["ex"], chosen)
    t = {k: v[m] for k, v in t.items()}
    who, ex = (np.unique(t[k], return_inverse=True)[1] for k in ("who", "ex"))
    c = score.whale.Codas(t["date"], t["who"], ex, None, t["call"][:, 0], None)
    e = np.hstack([score.whale.steady(score.whale.surprise(t[v + "y"], t[v + "x"], c.whale), c) for v in ("after", "before")])
    kind, n = t["call"][:, 3].astype(int), np.bincount(who).astype(float)
    turn = score.whale.rotations(ex, 500, rng)
    real, null = total(e, kind, who, n), np.array([total(e[turn[:, i]], kind, who, n) for i in range(500)])
    sd = np.where(null.std(0) > 0, null.std(0), np.inf)       # a measure that never occurs in the share scores 0
    z, zn = (real - null.mean(0)) / sd, (null - null.mean(0)) / sd
    top = int(z[:5].argmax())
    return score.whale.tail(z[:5].max(), zn[:, :5].max(1)) <= .01, score.whale.tail(z[:5] - z[5:], zn[:, :5] - zn[:, 5:])[top] <= .05


FULL = {}
if __name__ == "__main__":
    score.load(sys.argv[1])
    rng = np.random.default_rng(0)
    if "--need" in sys.argv:
        for strangers in (False, True):
            for start in (False, True):
                FULL[strangers, start] = everyone(strangers, start, rng)[0]
        print("remarks  window from   people: step 1, steps 1 and 2   strangers: step 1, steps 1 and 2   (of 40)")
        with mp.get_context("fork").Pool(int(sys.argv[sys.argv.index("--need") + 1])) as pool:
            for start in (False, True):
                for calls in (2071, 4000, 8000, 16000, 24000):
                    v = [np.array(pool.map(need, [(calls, q, start, s) for s in range(40)], chunksize=1)) for q in (False, True)]
                    print(f"{calls:7}  {'first word' if start else 'last word':12}", *(f"{a[:, 0].sum():12} {a.all(1).sum():12}" for a in v), flush=True)
        sys.exit()
    for strangers in (False, True):
        label = "strangers" if strangers else "people"
        t, sample = everyone(strangers, False, rng)
        whole(label + ", 5 s from the end of the remark", t)
        by_kind(label, sample)
        whole(label + ", the same by length and not by kind", t, length=True)
        whole(label + ", listener silent from the start of the remark to 5 s after it", everyone(strangers, False, rng, quiet=True)[0])
        whole(label + ", 5 s from its first word", everyone(strangers, True, rng)[0])
