"""Are the two scores of ways.py centred on zero in made-up tables where nothing reacts?

    python3 -I toy.py

No file is read. 100 made-up seasons for each of three worlds, 300 recordings a season, one bout in each at a moment
that does not depend on the listeners. Three of four recordings are 533 s long, the others 293 s.

independent   three listeners, each active in a step with chance 0.25, steps independent
shared        two listeners, active in the same steps, with chance 0.25 a step (example 2.2 of the review)
runs          three listeners that switch on and off (chance 0.12 a step) and click only while a shared state is on,
              which switches with chance 0.03 a step. Activity comes in runs and the listeners depend on each other.

Printed for each world: the mean score over the seasons and its standard error."""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ways as W


def season(seed, world):
    rng = random.Random(seed)
    R, S, B, L = {}, {}, {}, {}
    for k in range(300):
        name = f"TOY.2030{1 + k // 28:02d}{1 + k % 28:02d}T{k % 24:02d}0000Z.{k}"
        R[name], S[name] = (533 if k % 4 else 293), "toy"
        begin = rng.randrange(6000, R[name] * 100 - 6000)
        B[name] = [(begin, min(begin + rng.randrange(1800, 9000), R[name] * 100), False)]
        n = R[name] // 5 + 1
        if world == "independent":
            L[name] = [(600 * u, [2 * (rng.random() < 0.25) for _ in range(n)]) for u in range(3)]
        elif world == "shared":
            state = [2 * (rng.random() < 0.25) for _ in range(n)]
            L[name] = [(0, list(state)), (900, list(state))]
        else:
            slow, on = [], rng.random() < 0.5
            for _ in range(n):
                on = on if rng.random() > 0.03 else not on
                slow.append(on)
            L[name] = []
            for u in range(3):
                s, on = [], rng.random() < 0.5
                for j in range(n):
                    on = on if rng.random() > 0.12 else not on
                    s.append(2 * (on and slow[j]))
                L[name].append((600 * u, s))
    return R, S, B, L


if __name__ == "__main__":
    for world in ("independent", "shared", "runs"):
        out = {"A": [], "B": [], "A_own": [], "B_own": []}
        for seed in range(100):
            R, S, B, L = season(seed, world)
            rows = W.measure(R, S, B, L, W.prepare(R, L))
            for k in out:
                if W.point(rows, k) is not None:
                    out[k].append(W.point(rows, k))
        se = lambda x: (sum((v - W.mean(x)) ** 2 for v in x) / (len(x) - 1) / len(x)) ** 0.5
        print(f"  {world:12s} A {W.mean(out['A']):+.4f} (se {se(out['A']):.4f})   B {W.mean(out['B']):+.4f} (se {se(out['B']):.4f})   "
              f"same recording, earlier: A {W.mean(out['A_own']):+.4f} (se {se(out['A_own']):.4f})   B {W.mean(out['B_own']):+.4f} (se {se(out['B_own']):.4f})")
