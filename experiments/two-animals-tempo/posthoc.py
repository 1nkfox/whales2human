"""Checks chosen after the score of score.py. Needs NumPy.

python3 -I posthoc.py S19A.csv
"""

import sys

import numpy as np
import score

MIN_OVERLAPS = (2, 3, 5, 10)
DRAWS = 999


def main(s19a: str) -> None:
    corpus = score.Corpus(score.read(s19a, "S19A"))
    rng = np.random.default_rng(score.SEED)
    print(
        "1. The step by how often the two voices overlap in their exchange. OVERLAP is at least once."
    )
    names = ["OVERLAP"]
    for p in corpus.pairs:
        for k in MIN_OVERLAPS:
            p[f"OVERLAP>={k}"] = p["ALL"] & (p["overlaps"] >= k)
        p["NEVER"] = p["ALL"] & (p["overlaps"] == 0)
    for name in [f"OVERLAP>={k}" for k in MIN_OVERLAPS] + ["NEVER"]:
        score.ARMS[name] = (name, name)
        names.append(name)
    score.report(corpus, tuple(names), rng, 15.0, 0.0)

    print(
        "\n2. The codas that have a SIZE step: their step in each arm, codas counted equally."
    )
    arms = [corpus.arm(n) for n in score.DECIDING]

    def steps(z: np.ndarray) -> np.ndarray:
        """Step of every coda in each arm; zero where it has none."""
        return np.array(
            [
                np.bincount(
                    a.I, weights=a.C * np.abs(z[a.I] - z[a.J]), minlength=len(z)
                )
                for a in arms
            ]
        )

    has_size = np.zeros(len(corpus.z), bool)
    has_size[arms[2].I] = True
    real = steps(corpus.z)
    turned = np.array([steps(corpus.rotate(rng)) for _ in range(DRAWS)])
    print(
        "   day    codas  ALL      OVERLAP  SIZE     SIZE - ALL  sd of that under rotation"
    )
    for d, day in [*enumerate(corpus.days), (None, "all")]:
        m = has_size & ((corpus.day == d) if d is not None else True)
        if m.any():
            a, o, s = real[:, m].mean(1)
            sd = (turned[:, 2, m] - turned[:, 0, m]).mean(1).std()
            print(
                f"   {day:6s} {m.sum():4d}  {a:+.4f}  {o:+.4f}  {s:+.4f}  {s - a:+.4f}     {sd:.4f}"
            )
    good = np.array([r["good"] for r in corpus.rows])
    wearer = np.array([r["focal"] for r in corpus.rows])
    print(
        f"\n3. Codas with pulse intervals that pass the quality limit: wearer {good[wearer].sum()} of {wearer.sum()}, "
        f"other voices {good[~wearer].sum()} of {(~wearer).sum()}"
    )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
