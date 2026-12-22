"""Do slow clicks come in groups of one preferred size? Rule and score. Input: click times, no sound.

A voice is one direction in one file: click times in seconds.
beat    median of the gaps of 2.5-8 s that are under 1.5 times their lower quartile
train   clicks with gaps of at most 25 s
break   a gap over 1.2 beats; it ends a group
score   pairs of groups of equal size within a voice. Groups of one click are not counted.
null    in every train the same clicks and the same number of groups, dealt out at random, every way equally
        likely. This is a renewal process: gaps shuffled inside the train, with the number of lone clicks kept.
D       (seen - expected) / SD, summed over the voices of an encounter first. Above 0: more equal than chance.
Test: mean D over encounters against 9,999 draws from the null.
Run without arguments for the self-tests."""
import math
import numpy as np

BREAK, LONGEST, LEAST, DRAWS, NEAR = 1.2, 25.0, 8, 9999, .2


def beat(t):
    g = np.diff(t); g = g[(g > 2.5) & (g < 8)]
    return float(np.median(g[g < 1.5 * np.quantile(g, .25)])) if len(g) >= 5 else None


def steady(t, m):
    """At least 40% of the gaps up to 25 s lie within a tenth of the beat."""
    g = np.diff(t); g = g[g <= LONGEST]
    return len(g) > 0 and np.mean(abs(g / m - 1) <= .1) >= .4


def groups(t, m, end, cut=BREAK, sure=False):
    """Group sizes per train. A group that the start or end of the file may have cut is left out.
    sure: a gap within a fifth of a beat (NEAR) of 2, 3, ... beats may hide missed clicks of an even series. It then ends the
    train, and the groups on both sides of it are left out."""
    out, n, torn = [[]], 1, t[0] < cut * m
    for d in np.diff(t):
        r = d / m; hides = sure and d <= LONGEST and r > 1.5 and abs(r - round(r)) <= NEAR
        if r <= cut: n += 1; continue
        if not torn and not hides: out[-1].append(n)
        n, torn = 1, hides
        if hides or d > LONGEST: out.append([])
    if not torn and end - t[-1] >= cut * m: out[-1].append(n)
    return [g for g in out if g]


def voice(t, end, cut=BREAK, sure=False):
    """Trains that can vary (two or more groups of two or more clicks, not all pairs), or [] if the voice does not qualify."""
    t = np.asarray(t, float)
    m = beat(t) if len(t) >= LEAST else None
    if m is None or not steady(t, m): return []
    g = [[n for n in x if n > 1] for x in groups(t, m, end, cut, sure)]
    return [x for x in g if len(x) > 1 and sum(x) > 2 * len(x)]


def deal(sizes, n, rng):
    """n random ways to share the clicks of a train among its groups, two or more to each."""
    k, m = len(sizes), sum(sizes) - len(sizes) - 1       # k - 1 bars among m places
    bars = np.sort(np.argsort(rng.random((n, m)), 1)[:, :k - 1], 1)
    return np.diff(np.c_[np.full(n, -1), bars, np.full(n, m)], axis=1) + 1


def same(a):
    """Pairs of equal size in every row."""
    return sum((c := (a == s).sum(1)) * (c - 1) / 2 for s in range(2, a.max() + 1))


def threes(a): return (a == 3).sum(1) * 1.


def encounter(voices, rng, draws=DRAWS, score=same):
    """D of an encounter and its draws under the null. None if nothing can vary."""
    seen, z = 0., np.zeros(draws)
    for v in voices:
        seen += float(score(np.array([sum(v, [])]))[0]); z += score(np.concatenate([deal(x, draws, rng) for x in v], 1))
    return ((seen - z.mean()) / z.std(), (z - z.mean()) / z.std()) if len(voices) and z.std() > 0 else None


def test(encounters, seed=20261222, draws=DRAWS, score=same):
    rng = np.random.default_rng(seed); E = [r for e in encounters if (r := encounter([v for v in e if v], rng, draws, score))]
    if not E: return dict(n=0, p=1., d=np.zeros(0))
    d = np.array([a for a, _ in E]); z = np.mean([b for _, b in E], 0)
    return dict(n=len(d), mean=float(d.mean()), p=float((1 + (z >= d.mean() - 1e-9).sum()) / (draws + 1)), positive=int((d > 0).sum()),
                without_best=float(np.sort(d)[:-1].mean()) if len(d) > 1 else math.nan, d=d)


def main(a): return a["n"] > 0 and a["p"] <= .05 and a["positive"] >= .6 * a["n"] and a["without_best"] > 0


def verdict(a, b):
    """a: all breaks. b: only breaks that no missed click of an even series can make (sure)."""
    if a["n"] < 12: return "too few cases",
    if not main(a): return "not shown",
    return ("one preferred size",) if b["n"] >= 6 and b["p"] <= .05 else ("equal sizes, but regular fading is not excluded",)


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    t = np.cumsum([20, 4.5, 4.5, 7, 4.5, 4.5, 9, 4.5, 4.5, 40, 4.5, 6, 4.5, 4.5])
    assert abs(beat(t) - 4.5) < 1e-9 and groups(t, 4.5, 600) == [[3, 3, 3], [2, 3]] == voice(t, 600)
    assert groups(t, 4.5, t[-1] + 1)[-1] == [2] and groups(t - 19, 4.5, 600)[0] == [3, 3]
    q = np.cumsum([20, 5, 5, 7, 5, 5, 10, 5, 5, 7, 5, 5, 8, 5])         # the gap of 10 may hide a click
    assert groups(q, 5., 600) == [[3, 3, 3, 3, 2]] and groups(q, 5., 600, sure=True) == [[3], [3, 2]]
    a = deal([3, 3, 2], 30000, rng); assert (a.sum(1) == 8).all() and a.min() == 2
    u, n = np.unique(a, axis=0, return_counts=True); assert len(u) == 6 and n.min() > 4700     # 6 ways, equally likely
    # gaps shuffled inside a train, kept when no click is alone, give the same chances
    s = [tuple(q) for q in (np.diff(np.r_[0, np.sort(rng.choice(np.arange(1, 8), 2, replace=False)), 8]) for _ in range(30000)) if min(q) > 1]
    assert abs(np.mean([len(set(q)) == 1 for q in s]) - np.mean(same(a) == 3)) < .02
    assert same(np.array([[3, 3, 3, 2, 2, 5]]))[0] == 4 and threes(np.array([[3, 3, 2]]))[0] == 2
    print("self-tests pass")
