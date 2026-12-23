"""Is one whale of a pair only a second direction of the other? Its clicks would then follow at a steady lag. After the score, no vote.

    python3 far_first_ghost.py far-first-test.csv far-first-ghosts.csv WORK [WORK ...]

For every pair: the lag from each click of one whale to the nearest click of the other, and how often it stays within 20 ms from one click to the next.
The same after one whale's clicks are moved by 7 to 40 s shows what chance gives. The score is repeated without the pairs that stay above chance."""
import pickle
import sys
from pathlib import Path

import numpy as np

import far
import lander


def held(a, b, near=0.02, reach=1.5):
    """Share of neighbouring clicks of a (0.2 to 3 s apart) whose lag to the nearest click of b changes by less than 20 ms"""
    if len(a) < 6 or len(b) < 6:
        return np.nan, 0
    i = np.clip(np.searchsorted(b, a), 1, len(b) - 1)
    lag = np.where(abs(b[i] - a) < abs(b[i - 1] - a), b[i] - a, b[i - 1] - a)
    ok = (np.diff(a) > 0.2) & (np.diff(a) < 3) & (abs(lag[1:]) < reach) & (abs(lag[:-1]) < reach)
    return ((abs(np.diff(lag)) < near) & ok).sum() / max(ok.sum(), 1), int(ok.sum())


def main():
    files, (out, *works) = far.read(sys.argv[1])[0], sys.argv[2:]
    works = [Path(w) for w in works]
    where = {p.stem: p for w in works for p in (w / "clicks").glob("*.npz")}
    cal = {w: pickle.load(open(w / "far.pkl", "rb"))["cal"] for w in works}
    day, x = far.pairs(files)
    rows, k = [], 0
    for key, whales in files.items():
        n = len(far.pairs({key: whales})[0])
        if not n:
            continue
        p = where[key[0]]
        c = cal[p.parent.parent]
        with np.load(p) as z:
            d, u = lander.directions(z["d"], c, 11.8)
        t, az = d[:, 0].astype(float), lander.azel(u, c["up"])[0]
        for i, a in enumerate(whales):
            for b in whales[:i]:
                if not len(far.pairs({key: [b, a]})[0]):
                    continue
                lo, hi = max(a[0, 0], b[0, 0]) - far.WINDOW / 2, min(a[-1, 0], b[-1, 0]) + far.WINDOW / 2
                ts = []
                for w in (a, b):
                    m = (t >= lo) & (t <= hi) & (abs(far.turn(az - np.interp(t, w[:, 0], w[:, 1]))) < far.HALF)
                    s = np.sort(t[m])
                    ts.append(s[np.r_[True, np.diff(s) > 0.12]] if len(s) else s)
                share, count = held(*ts)
                back, _ = held(*ts[::-1])
                span = hi - lo
                null = [max(held(ts[0], np.sort((ts[1] - lo + s) % span + lo))[0], held(np.sort((ts[1] - lo + s) % span + lo), ts[0])[0]) for s in np.linspace(7, min(40, span - 7), 60)]
                rows.append((key[0], day[k], x[k, 0], max(share, back), np.nanpercentile(null, 95), count, *x[k, 1:3]))
                k += 1
    assert k == len(day)
    with open(out, "w") as f:
        f.write("recording,station_day,cosine,lag_held,chance_95,clicks\n")
        f.writelines(f"{r[0]},{r[1]},{r[2]:.3f},{r[3]:.3f},{r[4]:.3f},{r[5]}\n" for r in rows)
    h, n95 = np.array([r[3] for r in rows]), np.array([r[4] for r in rows])
    print(f"{len(rows)} pairs. Lag held in {np.median(h):.0%} of clicks (median), at most {h.max():.0%}. Chance: 95% below {np.median(n95):.0%}")
    for name, keep in (("all pairs", h >= 0), ("lag held no more than chance gives", h <= n95), ("lag held in less than 20%", h < 0.2)):
        s, q, N, _ = far.agree(day[keep], *x[keep, :3].T)
        print(f"  {name:36s} {s:+.2f} ({q[0]:+.2f} to {q[1]:+.2f})  {keep.sum()} pairs, {len(N)} station-days")


main()
