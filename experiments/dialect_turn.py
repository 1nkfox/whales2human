"""T-329. Does regional gap order predict more turning? See dialect-turn-plan.md."""

import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from decimal import Decimal as D
from hashlib import file_digest
from itertools import accumulate, product
from pathlib import Path
from statistics import mean, median

import numpy as np
from openpyxl import load_workbook
from scipy.io import loadmat

HERE = Path(__file__).parent
DOM, PAC = "S01/DominicaCodas.csv", "S02/pacific_coda_data.csv"
CAR, GAL = "rsos211737_si_002.xlsx", "S03/codasp.galapagos.20260423.csv"
DIALOG, RETAG = "S01/sperm-whale-dialogues.csv", "dswp-2014-2016-retagged-maor-2025.csv"
PINS = {k: h for h, k in (s.split() for s in (HERE / "inputs.sha256").read_text().splitlines())}
for line in (HERE / "lead-runs/motion.tsv").read_text().splitlines():
    name, digest, *_ = line.split()
    PINS["S06/" + name] = digest
PINS[RETAG] = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
PINS[CAR] = "0fbb7f496d866284b99a27c052cfd535a8c3b37e035f9a6851c63679c4ff63c8"
PINS["S06/sw16_115bprh10.mat"] = "e15234d27247d4f55229e7116210c88b654761db105df60cff16fb31ef0fe274"
DEV = {"106a": 30655, "114b": 23390, "119b": 31620, "061b": 26830,
       "078a": 35600, "085a": 34260, "090b": 32485}
EXTRA = "103a"
SPENT = ["091b", "097a", "100b", "115b", "133b", "134a"]
TOL = D(".002")
PAIRS = ["12", "13", "14", "23", "24", "34"]


def checked(root, name):
    path = root / name
    with path.open("rb") as f:
        if file_digest(f, "sha256").hexdigest() != PINS[name]:
            raise ValueError(f"Wrong version of {name}")
    return path


def rows(root, name):
    with checked(root, name).open(encoding="utf-8-sig", newline="") as f:
        yield from enumerate(csv.DictReader(f), 2)


def eligible(g):
    return len(g) == 4 and min(g) >= D(".015") and max(g) <= 1


def order(g):
    a, b, c, d = sorted(g)
    if c - b < TOL or 5 * (c + d) < 7 * (a + b):
        return "-"
    return "".join(str(i) for i, x in enumerate(g, 1) if x >= c)


def archive(root, name):
    """Date, length and first four gaps. Never use a tag date as a reference."""
    if name == CAR:
        book = load_workbook(checked(root, CAR), read_only=True, data_only=True)
        for r in book["FULL"].iter_rows(min_row=2, values_only=True):
            if r[6] in (2019, 2020):
                day = "%04d-%02d-%02d" % r[6:9]
                yield day, int(r[12]), tuple(D(str(v or 0)) for v in r[14:18])
        book.close()
        return
    for _, r in rows(root, name):
        if name == DOM:
            if not 1 <= int(r["codaNUM2018"]) <= 4930:
                continue
            day, n = r["Date"], int(r["nClicks"])
        elif name == PAC:
            if int(r["year"]) >= 2014:
                continue
            day, n = r["date"], int(r["nclicks"])
        else:
            day = r["date"]
            n = 1 + max(i for i in range(1, 26) if r[f"ICI{i}"])
        yield day, n, tuple(D(r[f"ICI{i}"] or 0) for i in range(1, 5))


def catalogue(sample, label, five=False):
    days = defaultdict(Counter)
    seen, totals = set(), Counter()
    for day, n, g in sample:
        if five and n != 5:
            continue
        totals["rows"] += 1
        totals["clicks"] += n
        if n < 5 or not eligible(g):
            totals["short" if n < 5 else "invalid"] += 1
        elif (day, g) in seen:
            totals["duplicate"] += 1
        else:
            seen.add((day, g))
            days[day][order(g)] += 1
    counts = sum(days.values(), Counter())
    print(label, "dates", len(days), "kept", len(seen), dict(totals), dict(counts))
    return days


def regional(root, details):
    ref = [catalogue(archive(root, name), name) for name in (DOM, PAC)]
    scores = {"-": 0.}
    for p in PAIRS:
        d, v = [mean(c[p] / c.total() for c in by_day.values()) for by_day in ref]
        scores[p] = d - v
        print(f"order {p} Dominica {d:.7f} Pacific {v:.7f} score {d-v:+.7f}")
    check = [list(archive(root, name)) for name in (CAR, GAL)]
    for five in (False, True):
        results = []
        for name, sample in zip(("Caribbean", "Galapagos"), check):
            days = catalogue(sample, name, five)
            values = []
            for date, c in sorted(days.items()):
                values.append(sum(scores[p] * n for p, n in c.items()) / c.total())
                if details:
                    print("check-date", name, "five" if five else "all", date,
                          c.total(), c["12"], f"{values[-1]:.8f}")
            results.append(np.array(values))
        a, b = results
        omit = np.r_[((a.sum() - a) / (len(a) - 1)) - b.mean(),
                     a.mean() - ((b.sum() - b) / (len(b) - 1))]
        print("five only" if five else "all lengths", "means, difference, delete one",
              np.round([a.mean(), b.mean(), a.mean()-b.mean(), omit.min(), omit.max()], 7))
    return scores


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    regional(args.root, args.details)
