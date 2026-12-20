"""T-358. Test a historical EC1 vs EC2 score at an incoming fifth click."""
import argparse
import csv
import hashlib
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import accumulate, combinations
from pathlib import Path
from statistics import median

import numpy as np
from openpyxl import load_workbook
from scipy.io import loadmat
from scipy.spatial.distance import cdist

UNITS = "ADFJNRTUVKP"
# T-37 views and suspected release seconds, before the 30 s buffer.
STOPS = {"106a": 30655, "114b": 23390, "119b": 31620, "061b": 26830,
         "078a": 35600, "085a": 34260, "090b": 32485, "103a": None}
TEST = "103a"
S = 1_000_000_000
MS = S // 1000
HERE = Path(__file__).parent


def checked(root, name):
    hashes = {path: sha for sha, path in
              (line.split() for line in (HERE / "inputs.sha256").read_text().splitlines())}
    hashes["vachon.xlsx"] = "0fbb7f496d866284b99a27c052cfd535a8c3b37e035f9a6851c63679c4ff63c8"
    hashes["S19A/sw103a.csv"] = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
    hashes["S06/sw16_103aprh10.mat"] = "5a6a8e10032a2e332dacbd10a29df5ffca0023308f6287500fb1381a1717171d"
    with (root / name).open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != hashes[name]:
            raise ValueError(f"Check input {name}")
    return root / name


def catalogue(root):
    book = load_workbook(checked(root, "vachon.xlsx"), read_only=True, data_only=True)
    early, late = [], []
    counts = Counter()
    for r in book["FULL"].iter_rows(min_row=2, max_col=18, values_only=True):
        counts["rows"] += 1
        year = r[6]
        if year and 2005 <= year <= 2012:
            unit, target = r[2], early
        elif year in (2019, 2020):
            unit, target = r[5], late
        else:
            continue
        if unit in list(UNITS):
            counts["named"] += 1
            if r[12] >= 5 and all(v and v > 0 for v in r[14:18]):
                target.append((unit, r[6:9], r[14:18]))
    book.close()
    print("S28V", dict(counts), "eligible", len(early), len(late))
    return early, late


def similarities(ref, x):
    per_unit = defaultdict(list)
    for u, _, gaps in ref:
        per_unit[u].append(gaps)
    return {u: np.exp(-cdist(x, gaps, "sqeuclidean") / (2 * .025**2)).mean(axis=1)
            for u, gaps in per_unit.items()}


def dialect(sim, small="KP"):
    def score(member):
        return .001 + np.mean([v for u, v in sim.items() if (u in small) == member], axis=0)
    return np.log(score(False) / score(True))


def validate(early, late):
    for mode, sample in (("holdout", early), ("later", late)):
        means = {}
        for u in UNITS:
            cases = [(d, x) for v, d, x in sample if u == v]
            if not cases:
                continue
            days = {d for d, _ in cases}
            ref = ([(v, d, x) for v, d, x in early if v != u and d not in days]
                   if mode == "holdout" else early)
            sim = similarities(ref, [x for _, x in cases])
            z = dialect(sim)
            means[u] = z.mean()
            print(mode, u, "days", len(days), "n", len(z), "ref units", len(sim),
                  "mean", round(means[u], 5), "positive", sum(z > 0))
        print(mode, "unit means EC1 EC2",
              *(round(np.mean([m for u, m in means.items() if (u in "KP") == k]), 5)
                for k in (False, True)))
