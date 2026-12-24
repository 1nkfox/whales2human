"""Does the real end of the companion's hunt matter in this score, beyond when hunts began and how long the listener's own were?
@Shalimov04 found in #2509 that it does not in #2501. Here the listeners keep their real hunts, and only the companions' lengths change places.

ends.py dives.csv        about half a minute. No plan, written after the score."""
import sys
from itertools import permutations

import numpy as np

import stop_other_sea as s


def score(g, ends):
    """the planned score with the companion's hunts ending as in `ends`"""
    out = []
    for a, b in permutations(g.start, 2):
        own, gap = g.length[a], g.start[a][:, None] - g.start[b][None]
        i, j = np.nonzero((abs(gap) >= g.near) & (abs(gap) < g.far))
        age, x = g.start[b][j] + ends[b][j] - g.start[a][i], own[i]
        for k in np.flatnonzero((age >= s.YOUNG) & (x > age)):
            other = np.delete(own, i[k])
            other = other[other > age[k]]
            if len(other):
                out.append(x[k] - other.mean())
    return np.mean(out), len(out)


def deal(g, w, hours, fit, rng):
    """lengths of whale w swapped between hunts begun less than `hours` apart, each short enough to end before the next dive if fit"""
    v, t = g.length[w].copy(), g.start[w]
    room = np.maximum(np.r_[np.diff(t), np.inf], v) if fit else np.full(len(v), np.inf)
    for x, y in rng.integers(len(v), size=(8 * len(v), 2)):
        if abs(t[x] - t[y]) < 60 * hours and v[x] <= room[y] and v[y] <= room[x]:
            v[x], v[y] = v[y], v[x]
    return v


def main():
    d, rng = s.load(sys.argv[1]), np.random.default_rng(2477)
    for name, how in (("begun 3 to 15 min apart", {}), ("any start", {"near": 0, "far": 600})):
        g = s.Group(d, **how)
        real, n = score(g, g.length)
        assert np.isclose(real, g.score(g.length))
        print(f"{name}: {real:+.2f} min, {n} cases")
        for label, hours, fit in (("whole record", 1e9, False), ("fits before its next dive", 1e9, True), ("fits, swapped within 6 hours", 6, True)):
            null = np.array([score(g, {w: deal(g, w, hours, fit, rng) for w in g.length}) for _ in range(1999)])
            lo, hi = np.quantile(null[:, 0], [.025, .975])
            print(f"  companion's ends dealt, {label:29s} {null[:, 0].mean():+.2f} ({lo:+.2f} to {hi:+.2f}), {null[:, 1].mean():.0f} cases, p {(1 + (null[:, 0] <= real + 1e-9).sum()) / 2000:.4f}", flush=True)


if __name__ == "__main__":
    main()
