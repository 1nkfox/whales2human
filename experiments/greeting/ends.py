"""Post hoc look at G4: where do the repeats at the end come from?

Usage: python3 -I experiments/greeting/ends.py S02.csv S782M.csv
"""
import importlib.util
import pathlib
import sys

import numpy as np
import pandas as pd

spec = importlib.util.spec_from_file_location("score", pathlib.Path(__file__).with_name("score.py"))
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)
rng = np.random.default_rng(4)
a = pd.read_csv(sys.argv[1], low_memory=False)
a = a[a.date.str.len() == 10]
a = a.assign(day=a["loc"] + a.date, at=pd.to_numeric(a.coda_number, errors="coerce")).dropna(subset=["at"])


def repeats(sets, back=0, k=3000):
    """Repeats in six calls that end `back` calls before the last, minus the rest, against random turns."""
    real, null = [], np.zeros(k)
    for kind in sets:
        same = (kind == np.roll(kind, 1)).astype(float)
        same[0] = np.nan
        n = len(kind)
        use = np.arange(n - 5 - back, n - back)
        rest = np.setdiff1d(np.arange(1, n), use)
        real.append(np.nanmean(same[use]) - np.nanmean(same[rest]))
        table = np.array([np.nanmean(same[(use + j) % n]) - np.nanmean(same[np.setdiff1d(np.arange(1, n), (use + j) % n)]) for j in range(n)])
        null += table[rng.integers(n, size=k)]
    null /= len(sets)
    d = np.mean(real) - null.mean()
    return f"days {len(sets):3}  {d:+.3f}  p {(1 + np.sum(np.abs(null - null.mean()) >= abs(d))) / (k + 1):.4f}"


sets, place, year, mixed = [], [], [], []
for day, g in a.sort_values("at", kind="stable").groupby("day"):
    n = g.nclicks.values
    if len(n) >= 20 and np.mean(np.diff(n) < 0) >= .5 * np.mean([np.mean(np.diff(rng.permutation(n)) < 0) for _ in range(60)]):
        sets.append(g.coda_type.astype(str).values)
        place.append(g["loc"].iloc[0])
        year.append(int(g.date.iloc[0][:4]))
        mixed.append(g.clan_name.nunique() > 1)
place, year, mixed = map(np.array, (place, year, mixed))
pick = lambda m: [q for q, ok in zip(sets, m) if ok]
print("Pacific, all", repeats(sets))
print("  one clan in the day", repeats(pick(~mixed)))
print("  Galapagos", repeats(pick(place == "GAL")), "| elsewhere", repeats(pick(place != "GAL")))
print("  before 1996", repeats(pick(year < 1996)), "| from 1996", repeats(pick(year >= 1996)))
for back in (0, 6, 12):
    print(f"  six calls ending {back} before the last", repeats(pick(np.array([len(q) >= 40 for q in sets])), back))
print("  number of different types in the last six calls against six in the middle", round(np.mean([len(set(q[-6:])) for q in sets]), 2), round(np.mean([len(set(q[len(q) // 2 - 3:len(q) // 2 + 3])) for q in sets]), 2))
