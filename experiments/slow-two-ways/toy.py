"""Does ways.py stay silent in made-up tables where nothing reacts?

    python3 -I toy.py                 all five worlds, about half an hour
    python3 -I toy.py kinds fading    some of them

No file is read. 100 made-up seasons for each world, 300 recordings a season, one bout in each at a moment that does
not depend on the clicks of the listeners. Every season gets the whole of ways.py: its scores, its own 500 rotations
and the verdict of rule A. A rotation cannot vouch for itself, so the seasons are made anew each time.

independent   three listeners, each active in a step with chance 0.25, steps independent. Three of four recordings
              last 533 s, the others 293 s
shared        two listeners, active in the same steps, with chance 0.25 a step
runs          three listeners that switch on and off (chance 0.12 a step) and click only while a shared state is on,
              which switches with chance 0.03 a step. Activity comes in runs and the listeners depend on each other
kinds         the world a review of version 2 built against it. Recordings of 293 s, two listeners active in the same
              steps. Half of the recordings: a bout of 100 s, and 6 active steps in every 24. The others: a bout of
              20 s, and 1 to 6 active steps in every 12. So the length of a bout goes with the kind of listener.
              The onset step is 25 to 29; the review had 20 to 24, where version 3 has no case
fading        three listeners, steps independent, the chance of an active step falls evenly from 0.5 at the first
              step of a recording to 0.1 at its last. Lengths as in "independent"

Limits, written before the first run: in every world the mean of A over the seasons lies within 0.0075 of zero, a
quarter of its size limit, and each direction of A is called in at most 7 of the 100 seasons. A rule that calls a
direction in 2.5% of seasons passes 7 in fewer than one run in a hundred.

Also printed: the mean null score of a season, and in how many seasons it lies beyond 0.0075, where the null check of
ways.py gives no verdict."""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ways as W

WORLDS = ("independent", "shared", "runs", "kinds", "fading")


def season(seed, world):
    rng = random.Random(seed)
    R, S, B, L = {}, {}, {}, {}
    for k in range(300):
        name = f"TOY.2030{1 + k // 28:02d}{1 + k % 28:02d}T{k % 24:02d}0000Z.{k}"
        R[name], S[name] = (293 if world == "kinds" or k % 4 == 0 else 533), "toy"
        n = R[name] // 5 + 1
        if world == "kinds":
            i, long = rng.randrange(25, 30), rng.random() < 0.5
            B[name] = [(500 * i, 500 * (i + (20 if long else 4)), False)]
            m = rng.randrange(1, 7)
            unit = [2] * 6 + [0] * 18 if long else [2] * m + [0] * (12 - m)
            shift = rng.randrange(len(unit))
            state = [unit[(shift + j) % len(unit)] for j in range(n)]
            L[name] = [(0, list(state)), (900, list(state))]
            continue
        begin = rng.randrange(6000, R[name] * 100 - 6000)
        B[name] = [(begin, min(begin + rng.randrange(1800, 9000), R[name] * 100), False)]
        if world == "independent":
            L[name] = [(600 * u, [2 * (rng.random() < 0.25) for _ in range(n)]) for u in range(3)]
        elif world == "fading":
            L[name] = [(600 * u, [2 * (rng.random() < 0.5 - 0.4 * j / (n - 1)) for j in range(n)]) for u in range(3)]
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
    for world in sys.argv[1:] or WORLDS:
        a, b, v, m = [], [], [], []
        for seed in range(100):
            R, S, B, L = season(seed, world)
            T = W.prepare(R, L)
            rows = W.measure(R, S, B, L, T)
            a.append(W.point(rows, "A"))
            b.append(W.point(rows, "B"))
            null = W.nulls(R, S, B, L, T, range(W.NULLS))["A"]
            v.append(W.verdict("A", rows, null))
            m.append(W.mean(null))
            print(f"\r  {world} {seed + 1}  ", end="", file=sys.stderr)
        print("\r" + " " * 30 + "\r", end="", file=sys.stderr)
        se = lambda x: (sum((y - W.mean(x)) ** 2 for y in x) / (len(x) - 1) / len(x)) ** 0.5
        f = lambda d, s: sum(1 for x in v if x[0] == d and bool(x[1]) == s)
        ok = abs(W.mean(a)) <= 0.0075 and f(1, False) + f(1, True) <= 7 and f(-1, False) + f(-1, True) <= 7
        print(f"  {world:12s} A {W.mean(a):+.4f} (se {se(a):.4f})   B {W.mean(b):+.4f} (se {se(b):.4f})   "
              f"A in 100 seasons: above {f(1, False) + f(1, True)}, below {f(-1, False) + f(-1, True)}, small {f(0, True)}, open {f(0, False)}, "
              f"no verdict {sum(1 for x in v if x[0] is None)}. {'Holds' if ok else 'FAILS'}. "
              f"Mean null score of a season {W.mean(m):+.4f}, beyond 0.0075 in {sum(abs(x) > 0.0075 for x in m)} seasons", flush=True)
