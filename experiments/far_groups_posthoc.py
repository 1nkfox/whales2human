"""Usage: python3 -I experiments/far_groups_posthoc.py

Post hoc, after far_groups.py was scored; nothing here enters a reading. Imports that scorer unchanged.

Its shifts have two weaknesses. They lose pairs of codas at the ends of a leg, and they undo any tendency of two groups
to call in the same half-minutes. This measures the first on groups that call at random, and repeats question 1 with
every ordered pair of groups measured against its own average over all lags. It also repeats the control with codas of
the three located groups only, and then without A after D: A lies almost on the way from D to the ship, so its answer
to D could follow D's coda at the array within a second (far_groups.py --gate, earliest lags).
"""

import importlib.util
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("far_groups", HERE / "far_groups.py")
fg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fg)

TAGS = (537 / 0.85) / (3104 / 7), 0.072317  # joining on the tags and the error of its logarithm, by the recount


def main():
    array = fg.Array(np.loadtxt(HERE / "far-groups-ship.csv", delimiter=",", skiprows=1).T)
    c = fg.read_calls(HERE / "far-groups-codas.csv", array)
    legs = fg.trains(c, array)

    rng, kept, found = np.random.default_rng(3), [], []
    for _ in range(300):
        random = [
            (period, {g: rng.uniform(60 * lo, 60 * hi, len(x)) for g, x in t.items()})
            for (period, t), (lo, hi, _) in zip(legs, fg.LEGS.values(), strict=True)
        ]
        mean, sd, top = fg.scan(random, rng, 300)
        seen = fg.answers(random)
        kept.append(seen.sum() / mean.sum())
        found.append((top >= ((seen - mean) / sd).max()).mean() <= 0.05)
    print(
        f"groups that call at random: pairs over shifted pairs {np.mean(kept):.3f}, p <= 0.05 in {np.mean(found):.3f} of 300 days"
    )

    seen, (mean, _, _) = fg.answers(legs), fg.scan(legs, rng, 5000)

    def largest(counts):
        """The largest excess over a pair's own average, in Poisson standard deviations."""
        own = mean * counts.sum(2, keepdims=True) / mean.sum(2, keepdims=True)
        z = (counts - own) / np.sqrt(np.maximum(own, 0.5))
        return z.max(), z.argmax()

    z, at = largest(seen)
    null = np.array([largest(fg.answers(fg.shifted(legs, rng)))[0] for _ in range(5000)])
    period, k, b = np.unravel_index(at, seen.shape)
    first, second = fg.ORDER[k]
    print(f"each pair of groups against its own average: largest {second} after {first}, {fg.LAGS[b]:g}-{fg.LAGS[b + 1]:g} s, "
          f"{seen[period, k, b]:.0f} codas, z {z:+.2f}, p {(1 + (null >= z).sum()) / (1 + len(null)):.4f}")  # fmt: skip
    for period, name in enumerate(("legs 1-4", "legs 5a-5c")):
        shown = [
            f"{b} after {a} {seen[period, k].sum() / mean[period, k].sum():.2f}" for k, (a, b) in enumerate(fg.ORDER)
        ]
        print(f"{name}, codas at all lags up to 40 s over the shifted ones: " + ", ".join(shown))

    group = np.full(len(c.t), "")
    for g in fg.GROUPS:
        group[np.any([fg.members(c, g, leg) for leg in fg.LEGS], 0)] = g
    k = np.flatnonzero(c.steady & (group != ""))
    i, j = (k[x] for x in np.triu_indices(len(k), 1))
    lag, far = c.t[j] - c.t[i], np.abs(c.angle[i] - c.angle[j]) >= fg.APART
    use = far & (group[i] != group[j]) & (np.abs(fg.wrap(c.heading[i] - c.heading[j])) < 10)
    for name, keep in (
        ("A, C and D", use),
        ("A, C and D without A after D", use & ~((group[i] == "D") & (group[j] == "A"))),
    ):
        count = [((lag[keep] >= a) & (lag[keep] < b)).sum() for a, b in (fg.NEAR, fg.LOCAL)]
        ours, se = fg.corrected(*fg.ratio(lag[keep], (c.t[i][keep] // fg.BLOCK).astype(int)))
        print(f"control between {name}: {count[0]} pairs within a second, {count[1]} at 3-10 s, " + fg.show("J", ours, se)
              + "; " + fg.show("tags over it", TAGS[0] / ours, np.hypot(se, TAGS[1])))  # fmt: skip


if __name__ == "__main__":
    main()
