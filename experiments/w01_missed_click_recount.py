"""Independent recount of the S02 missed-click verdict (no code shared with closing.py).

Reads the Pacific CSV with pandas, uses nclicks for the number of gaps, and
rebuilds eligibility, trigger, peers, the missed-click flag and the date
bootstrap from the written rules in experiments/w01-missed-click-plan.md and
discoveries/closing.md.
"""
import hashlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd

SHA = "96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf"


def pace_of(g):
    q = g[:8]
    if len(q) < 8 or q.min() < 0.015 - 1e-9 or q[:2].max() > 0.23 + 1e-9:
        return None
    j = 1 if q[1] > q[0] else 0
    window = q[j + 1:j + 7] if q[j] >= 0.1 - 1e-9 else q[:6]
    p = float(np.median(window))
    return p if 0.03 <= p <= 0.06 else None


def main(path):
    digest = hashlib.sha256(Path(path).read_bytes()).hexdigest()
    assert digest == SHA, "S02 checksum differs"
    df = pd.read_csv(path, encoding="utf-8-sig", low_memory=False)
    ici = [c for c in df.columns if c.startswith("ICI")]
    calls = []
    for _, r in df.iterrows():
        n = int(r["nclicks"]) - 1
        g = r[ici].to_numpy(dtype=float)[:n]
        if n < 8:
            continue
        p = pace_of(g)
        if p is not None:
            calls.append((r["date"], g, p))
    print("eligible", len(calls))
    rows = []  # date, hit, flag, ref
    for d, g, p in calls:
        idx = np.nonzero(g[7:] >= 0.1)[0]
        if not len(idx):
            continue
        k = int(idx[0]) + 8  # number of gaps up to and including the trigger
        left = len(g) - k
        T, B = g[k - 1], g[k - 2]
        if left > 0:
            N = g[k]
            flag = N <= 1.25 * B and 0.8 <= T / (B + N) <= 1.2
        else:
            flag = 0.8 <= T / (2 * B) <= 1.2
        e0 = g[:k].sum()
        cand = []
        for d2, h, p2 in calls:
            if d2 != d or len(h) < k or h[7:k].max() >= 0.1:
                continue
            dt, dp = abs(h[:k].sum() - e0), abs(p2 - p)
            if dt <= 0.1 and dp <= 0.01:
                cand.append((dt + 4 * dp, len(h) - k <= 2))
        ref = None
        if cand:
            cand.sort(key=lambda c: c[0])
            ref = float(np.mean([c[1] for c in cand[:3]]))
        nb = g[k] / B if left > 0 else np.nan
        rows.append((d, left <= 2, flag, ref, left, T / B, nb))
    t = pd.DataFrame(rows, columns=["date", "hit", "flag", "ref", "left", "tb", "nb"])
    # Post hoc after review: breakdown, sensitivity variants, planted control.
    print("flagged by remaining (0,1,2,3+):",
          [f"{int(t.flag[t.left.clip(upper=3) == j].sum())}/{int((t.left.clip(upper=3) == j).sum())}"
           for j in range(4)])
    has_n = t.nb.notna()
    looser = np.where(has_n, (t.tb / (1 + t.nb)).between(0.7, 1.3) & (t.nb <= 1.5),
                      (t.tb / 2).between(0.7, 1.3))
    two = t.flag | np.where(has_n, (t.tb / (2 + t.nb)).between(0.8, 1.2) & (t.nb <= 1.25),
                            (t.tb / 3).between(0.8, 1.2))
    m_all = t.dropna(subset=["ref"])
    base = (m_all.hit.sum() - m_all.ref.sum()) / len(m_all)
    for name, drop in (("looser", looser), ("two missed", two), ("T/B>=1.6", t.tb >= 1.6)):
        m = t[~np.asarray(drop, dtype=bool)].dropna(subset=["ref"])
        adv = (m.hit.sum() - m.ref.sum()) / len(m)
        print(f"variant {name}: dropped {int(np.asarray(drop, dtype=bool).sum())}, "
              f"kept {int(m.hit.sum())}/{len(m)} vs {m.ref.sum():.2f}, share {adv / base:.2f}")
    fired = {True: [0, 0], False: [0, 0]}
    for d, g, p in calls:
        if np.any(g[7:] >= 0.1):
            continue
        for i in range(8, len(g) - 1):
            h = np.concatenate([g[:i], [g[i] + g[i + 1]], g[i + 2:]])
            hit_idx = np.nonzero(h[7:] >= 0.1)[0]
            if not len(hit_idx) or int(hit_idx[0]) + 7 != i:
                continue
            T, B = h[i], h[i - 1]
            after = len(h) > i + 1
            f = (h[i + 1] <= 1.25 * B and 0.8 <= T / (B + h[i + 1]) <= 1.2) if after \
                else 0.8 <= T / (2 * B) <= 1.2
            fired[after][0] += int(f)
            fired[after][1] += 1
    print("planted control flag fires: click follows %d/%d, fused gap last %d/%d"
          % (*fired[True], *fired[False]))
    print("forecasts", len(t), "hits", int(t.hit.sum()), "flagged", int(t.flag.sum()))
    rng = np.random.default_rng(20261222)
    out = {}
    for name, sub in (("full", t), ("kept", t[~t.flag])):
        m = sub.dropna(subset=["ref"])
        o, e = int(m.hit.sum()), m.ref.sum()
        per = m.groupby("date").apply(lambda x: (x.hit - x.ref).sum())
        vals = per.to_numpy()
        b = np.array([rng.choice(vals, len(vals)).sum() for _ in range(5000)])
        lo, hi = np.percentile(b, [2.5, 97.5])
        out[name] = ((o - e) / len(m), lo)
        print(f"{name}: matched {o}/{len(m)} vs {e:.2f}, adv/case {(o - e) / len(m):.4f}, "
              f"dates {len(vals)}, bootstrap 95% [{lo:.2f}, {hi:.2f}]")
    share = out["kept"][0] / out["full"][0]
    ok = out["full"][1] > 0 and share >= 0.5 and out["kept"][1] > 0
    print(f"retained share {share:.3f}; rival does not account: {ok}")


if __name__ == "__main__":
    main(sys.argv[1])
