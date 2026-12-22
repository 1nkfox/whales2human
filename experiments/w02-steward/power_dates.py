"""Design calculation 2 for experiments/w02-steward/plan.md: resample whole public dates.

    python3 -I experiments/w02-steward/power_dates.py WORK_DIR

WORK_DIR is the self-test folder (it holds the converted dev/ and a1/ inputs). The runner
selects the trips on the 13 public dates (7 development, 6 later) and applies G1. A new run
is imitated by drawing k dates with replacement, keeping all their G1 trips, and applying
the frozen verdict. Scenarios: development dates, later dates, all 13, and the same draws
with the fast labels permuted across the drawn trips (no effect). Spent data, design only.
"""
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import w02_steward as R  # noqa: E402

SEED, REPS = 20261222, 20000


def by_date(folder):
    res = R.run(folder, allow_spent=True)
    out = defaultdict(list)
    for e in res["kept"]:
        out[e["date"]].append((e["fast"], e["away"]))
    return out


def verdict(trips, ndates):
    fn = sum(f for f, _ in trips)
    n = len(trips)
    sn = n - fn
    if n < 10 or fn < 3 or sn < 3 or ndates < 3:
        return "INSUFFICIENT"
    fa = sum(a for f, a in trips if f)
    sa = sum(a for f, a in trips if not f)
    ok = sum(f == a for f, a in trips)
    p = fisher(fa, fn - fa, sa, sn - sa)
    diff = fa / fn - sa / sn
    if diff >= 0.5 and ok >= 0.8 * n and p <= 0.05:
        return "HELD"
    if diff < 0.25 or p > 0.20:
        return "FAILED"
    return "WEAKENED"


_cache = {}


def fisher(a, b, c, d):
    k = (a, b, c, d)
    if k not in _cache:
        _cache[k] = R.fisher_exact([[a, b], [c, d]], alternative="greater")[1]
    return _cache[k]


def main():
    work = Path(sys.argv[1])
    dev, later = by_date(work / "dev"), by_date(work / "a1")
    scen = {"development dates": dev, "later dates": later, "all 13 dates": {**dev, **later}}
    rng = np.random.default_rng(SEED)
    for name, d in scen.items():
        keys = sorted(d)
        n = sum(len(v) for v in d.values())
        fast = sum(f for v in d.values() for f, _ in v)
        away_f = sum(a for v in d.values() for f, a in v if f)
        away_s = sum(a for v in d.values() for f, a in v if not f)
        print(f"\n{name}: {len(keys)} dates, {n} G1 trips, fast {away_f}/{fast} away, slower {away_s}/{n - fast} away")
        print("  k dates | mean trips | P(>=20 trips) | held | weakened | failed | insufficient | "
              "held if >=20 trips | no effect: held / failed")
        for k in (3, 4, 5, 6, 8, 10):
            tally = defaultdict(int)
            big = big_held = 0
            null = defaultdict(int)
            trips_n = []
            for _ in range(REPS):
                pick = rng.integers(0, len(keys), k)
                trips = [t for i in pick for t in d[keys[i]]]
                nd = k  # each draw stands for one new date
                v = verdict(trips, nd)
                tally[v] += 1
                trips_n.append(len(trips))
                if len(trips) >= 20:
                    big += 1
                    big_held += v == "HELD"
                f = rng.permutation([t[0] for t in trips])
                null[verdict(list(zip(f, [t[1] for t in trips])), nd)] += 1
            print(f"  {k:7d} | {np.mean(trips_n):10.1f} | {big / REPS:13.2f} | {tally['HELD'] / REPS:4.2f} | "
                  f"{tally['WEAKENED'] / REPS:8.2f} | {tally['FAILED'] / REPS:6.2f} | {tally['INSUFFICIENT'] / REPS:12.2f} | "
                  f"{(big_held / big if big else float('nan')):18.2f} | {null['HELD'] / REPS:.3f} / {null['FAILED'] / REPS:.2f}")


if __name__ == "__main__":
    main()
