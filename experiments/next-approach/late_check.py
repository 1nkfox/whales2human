"""Which check of a yes catches approaches that were noted late? Made-up logs only. See "Check of a yes" in plan.md.

  python3 -I late_check.py [--runs 500]

Every approach has a true start and a noted one. If the rule says yes, 30 compared approaches are drawn, and a viewer
who hears nothing gives their true starts. A yes is kept if at most 3 of the 30 are doubtful. An approach is doubtful if
  over 4    it was noted over 4 seconds late (the first wording)
  4 or up   it was noted 4 seconds late or more
  order     it counted as following a fresh coda, but all its fresh codas came in the second of the true start or later
  off by 1  the same, with a viewer who is up to 1 second off either way
"""

import argparse
import multiprocessing as mp
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from next_approach import BACK, LOGS, RATES, REST, WIN, begins, both, earlier, fitted, judge, simulate

DRAWN, ALLOWED = 30, 3
ON_APPROACH = {"closing": 4.0, "broken": 0.25}
CASES = [  # settings of the made-up log, share of approaches that begin in the second of a coda, delays of the notes
    ("no effect, 1 in 6 starts with a coda, noted 3 s late", {}, 0.16, "all 3"),
    ("no effect, 1 in 6 starts with a coda, noted 4 s late", {}, 0.16, "all 4"),
    ("no effect, 1 in 6 starts with a coda, only those 4 s late", {}, 0.16, "those 4"),
    ("no effect, 1 in 6 starts with a coda, 0-4 s late", {}, 0.16, "upto 4"),
    ("no effect, calls x4 on approach, 0-10 s late", ON_APPROACH, 0, "upto 10"),
    ("a coda doubles new approaches, noted exactly", {"effect": 2.0}, 0, "all 0"),
    ("a coda doubles new approaches, 0-4 s late", {"effect": 2.0}, 0, "upto 4"),
    ("a coda triples new approaches, noted exactly", {"effect": 3.0}, 0, "all 0"),
    ("a coda triples new approaches, 0-4 s late", {"effect": 3.0}, 0, "upto 4"),
    ("a coda triples new approaches, noted 4 s late", {"effect": 3.0}, 0, "all 4"),
]


def job(task):
    seed, size, case, rate, share, delay = task
    rng = np.random.default_rng(seed)
    length, day, nearing, touching, coda = simulate(rng, rate=rate, **size, **case)
    films, starts = np.nonzero(begins(nearing))
    with_coda = rng.random(films.size) < share
    coda[films[with_coda], starts[with_coda]] = True
    kind, most = delay.split()
    late = rng.integers(0, int(most) + 1, films.size) if kind == "upto" else np.full(films.size, int(most))
    if kind == "those":
        late[~with_coda] = 0
    true, end = {}, nearing.shape[1]
    for f, r, d in zip(films, starts, late, strict=True):
        n = r
        while n < min(r + d, end) and nearing[f, n]:
            nearing[f, n] = False
            n += 1
        if n < end and nearing[f, n]:
            true[f, n] = r

    moving = nearing | touching
    placed, noted = both(length, moving, begins(nearing), coda, np.zeros_like(coda))
    if judge(day, placed, noted, rng, 400)[0] != "yes":
        return [False] * 5
    under_way, _ = earlier(moving, begins(nearing))
    doubtful = []
    for (f, n), r in true.items():
        p = n
        while p > max(n - BACK, 0) and not moving[f, p - 1]:
            p -= 1
        before = np.flatnonzero(under_way[f, :p])
        if p < 2 * WIN or (before.size and p - before[-1] - 1 < REST):
            continue
        fresh = np.flatnonzero(coda[f, p - WIN : p]) + p - WIN
        if (fresh.size > 0) != coda[f, p - 2 * WIN : p - WIN].any():
            seen = r + rng.integers(-1, 2)
            doubtful.append((n - r > 4, n - r >= 4, *(fresh.size > 0 and fresh[0] >= x for x in (r, seen))))
    assert len(doubtful) == placed[:, :, [1, 3]].sum()  # the same approaches as the program compares
    return [True, *(rng.permutation(doubtful)[:DRAWN].sum(0) <= ALLOWED)]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", type=int, default=500)
    ap.add_argument("--procs", type=int, default=4)
    a = ap.parse_args()
    with mp.get_context("fork").Pool(a.procs) as pool:
        for log_name, log in LOGS:
            for rate, per_second in RATES.items():
                print(f"\n{log_name}; approaches begin in {rate}% of 10-second windows")
                print(f"{'truth':58s} yes | yes kept by the check: over 4  4 or up  order  off by 1")
                for name, case, share, delay in CASES:
                    size = fitted(log, case, per_second, 1)
                    tasks = [(7919 * i + 29, size, case, per_second, share, delay) for i in range(a.runs)]
                    yes, *kept = np.mean(pool.map(job, tasks, chunksize=4), 0)
                    print(
                        f"{name:58s}{yes:4.0%} | {kept[0]:30.0%} {kept[1]:8.0%} {kept[2]:6.0%} {kept[3]:9.0%}",
                        flush=True,
                    )


if __name__ == "__main__":
    main()
