"""T-1351 against strangers whose hunts begin as far apart as the real pair's. Made after the score of strangers.py.
python replay_1351.py clall.txt"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "hunt-together"))
import hunt_together as h  # noqa: E402

LEAST_SEEN, N = .8, 5000


def record(clicks, tag):
    """hunting by minute, and the minutes at which a hunt begins"""
    t = np.unique(clicks[tag][0])
    n = np.bincount((t // 60).astype(int))
    w = h.cs.Whale(*clicks[tag])
    return (n >= h.LEAST).astype(float), (w.start[w.hunt] // 60).astype(int)


def corr(x, y, keep):
    x, y = x[keep], y[keep]
    return np.corrcoef(x, y)[0, 1] if len(x) >= 60 and x.std() and y.std() else np.nan


def onset(r, o, s, e):
    """first minute in s..e at which ten minutes of rest end and hunting begins; the record's own first hunting minute counts"""
    x = np.r_[np.zeros(10), r]
    k = [i for i in range(len(r)) if r[i] and not x[i:i + 10].any() and s <= i + o < e]
    return k[0] + o if k else None


def main():
    clicks = h.cs.read(Path(sys.argv[1]))
    n = {}
    for k in clicks:
        n[k[:8]] = n.get(k[:8], 0) + 1
    lone = {k: record(clicks, k) for k in clicks if n[k[:8]] == 1 and len(clicks[k][0]) > 100}
    lone = {k: v for k, v in lone.items() if len(v[1]) >= 4}
    dates = {d: v for d, v in ((d, h.minutes(clicks, g, d)) for d, g in h.NEAR.items()) if v}
    rng = np.random.default_rng(1)
    print(f"{len(lone)} whales alone on their date")
    begin = {}
    for d, v in dates.items():
        begin[d] = [[onset(r, o, p[1], p[2]) for o, r in p[0]] for p in v]
        print(f"  {d}: first hunts in the common record begin", ", ".join(f"{abs(a - b)} min apart" for a, b in begin[d]))
    for start, text in ((0, "the strangers' first hunts"), (None, "any of the strangers' hunts")):
        for strict in (False, True):
            real = np.nanmean([np.nanmean([h.phi(p, strict=strict) for p in v] + [np.nan]) if any(np.isfinite(h.phi(p, strict=strict)) for p in v) else np.nan for v in dates.values()])
            pool = {}
            for d, v in dates.items():
                for i, p in enumerate(v):
                    got, m = [], np.arange(p[1], p[2])
                    while len(got) < 400:
                        a, b = rng.choice(sorted(lone), 2, replace=False)
                        x = []
                        for k, f in zip((a, b), begin[d][i]):
                            r, at = lone[k]
                            q = m - f + (at[0] if start == 0 else rng.choice(at))
                            x.append(np.where((q >= 0) & (q < len(r)), r[np.clip(q, 0, len(r) - 1)], np.nan))
                        seen = np.isfinite(x[0]) & np.isfinite(x[1])
                        if seen.mean() < LEAST_SEEN and rng.random() > .02:       # a few shorter ones, so that long pairs find anyone
                            continue
                        c = corr(x[0], x[1], seen & (p[3] if strict else True))
                        got.append(c)
                    pool[d, i] = np.array(got)
            null = np.nanmean([np.nanmean([rng.choice(pool[d, i], N) for i in range(len(v))], 0) for d, v in dates.items()], 0)
            print(f"  {text}, {'away from shared clicks' if strict else 'all minutes'}: real {real:+.3f}, strangers {null.mean():+.3f} (95% to {np.quantile(null, .95):+.3f}), p {(1 + (null >= real).sum()) / (N + 1):.4f}")


if __name__ == "__main__":
    main()
