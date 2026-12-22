"""After a comment by @tutaf on #1338: copy real trains onto a second list, so that the maker is known, and let each list miss clicks.

missed.py clall.txt SHARE      made-up cases in which each list misses this share of clicks: 0, 0.005 or 0.01
missed.py clall.txt real       the tolerant rule on the real pairs
Own code for the made-up cases; the rule is that of click_maker.py. "Tolerant" also accepts an edge gap of two or three beats.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import click_maker as m  # noqa: E402

strict = m.breaks


def tolerant(t, first, last):
    i, j = np.argmin(np.abs(t - first)), np.argmin(np.abs(t - last))
    out = [np.nan, np.nan]
    if i >= 1 and i + 3 < len(t):
        out[0] = min(abs(np.log((t[i] - t[i - 1]) / np.median(np.diff(t[i:i + 4])) / k)) for k in (1, 2, 3))
    if j >= 3 and j + 1 < len(t):
        out[1] = min(abs(np.log((t[j + 1] - t[j]) / np.median(np.diff(t[j - 3:j + 1])) / k)) for k in (1, 2, 3))
    return out


def onsets(t):
    n = np.searchsorted(t, t + 60) - np.arange(len(t))
    return np.flatnonzero((n >= 20) & (np.diff(t, prepend=t[0] - 9e9) > 120))


def train(t, i, rng):
    """Ten minutes of real clicks from an onset, starting at zero."""
    x = t[i:np.searchsorted(t, t[i] + 600)]
    return x - x[0]


def case(maker, other, third, rng, miss):
    """Lists of two whales. The first train to start is copied onto the list of whoever has not begun yet."""
    late = rng.uniform(20, 300)
    if third is None:
        lists = [maker, np.r_[maker[maker < late], other + late]]
    else:
        l2 = rng.uniform(20, 300)
        lists = [np.r_[third[third < late], maker + late], np.r_[third[third < l2], other + l2]]
    out = []
    for x in lists:
        x = np.unique(x + rng.normal(0, 1e-4, len(x)))
        out.append(x[rng.random(len(x)) >= miss])
    out[1] = out[1] + rng.uniform(0, .15)
    return out


def real(clicks):
    m.breaks = tolerant
    label, told, when, delay = m.usable(clicks)
    order = m.signs(when[told], delay[told])
    share, p, _, _ = m.score(label[told], when[told], order, np.random.default_rng(20261222))
    print(f"  tolerant on sw19_241a/b: {told.sum()} of {len(told)} named, heard first in {share:.1%}, p {p:.4f}")
    m.develop(clicks)
    import apply
    apply.show(apply.owners(apply.cs.read(Path(sys.argv[1]))))


def main():
    clicks = m.read(sys.argv[1])
    if sys.argv[2] == "real":
        return real(clicks)
    n = 120         # cases per pair and direction
    starts = {t: onsets(clicks[t][0]) for p in m.CLOSE for t in p[:2]}
    for miss in (float(sys.argv[2]),):
        rng = np.random.default_rng(20261222)
        tally = {(w, r): [0, 0, 0] for w in ("tagged", "third") for r in ("as planned", "tolerant")}
        for a, b, _ in m.CLOSE:
            for x, y in ((a, b), (b, a)):
                if not len(starts[x]) or not len(starts[y]):
                    continue
                away = [t for t in starts if t[:8] != x[:8] and len(starts[t])]
                for k in range(n):
                    third = None
                    if k % 2:
                        t = away[rng.integers(len(away))]
                        third = train(clicks[t][0], rng.choice(starts[t]), rng)
                    la, lb = case(train(clicks[x][0], rng.choice(starts[x]), rng), train(clicks[y][0], rng.choice(starts[y]), rng), third, rng, miss)
                    for rule, f in (("as planned", strict), ("tolerant", tolerant)):
                        m.breaks = f
                        for s in m.bouts(la, lb):
                            q, name = tally["third" if k % 2 else "tagged", rule], m.maker(la, lb, s)
                            q[0] += 1
                            q[1] += name is not None
                            q[2] += name == "a"
        for (w, r), (total, named, right) in tally.items():
            print(f"  misses {miss:.1%}, {w} whale made them, {r:10s}: {named} of {total} named ({named / total:.0%})"
                  + (f", right {right / named:.1%}" if w == "tagged" else ""))


if __name__ == "__main__":
    main()
