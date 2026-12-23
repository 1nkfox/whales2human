"""Independent positional-reader recount of coda-profile transfer."""
import csv
from collections import defaultdict
from datetime import date
from hashlib import sha256
from math import isfinite, log
from pathlib import Path
from random import Random
from statistics import mean, median
import json
import sys

EXPECTED = "96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf"
CLANS = ("FP", "PALI", "PO", "REG", "RI", "SH", "SI")


def analyze(filename):
    path = Path(filename)
    if sha256(path.read_bytes()).hexdigest() != EXPECTED:
        raise SystemExit("S02 checksum mismatch")
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        pos = {name: header.index(name) for name in ("clan_name", "loc", "year", "date", "coda_type", "nclicks")}
        ints = [header.index("ICI" + str(i)) for i in range(1, 31)]
        catalog, seen, counts = defaultdict(list), set(), defaultdict(int)
        for number, row in enumerate(reader, 2):
            counts["input"] += 1
            try:
                day = date.fromisoformat(row[pos["date"]])
                n = int(row[pos["nclicks"]])
                yr = int(row[pos["year"]])
            except (ValueError, IndexError):
                counts["bad_date_count"] += 1
                continue
            clan, loc, kind = (row[pos[k]].strip() for k in ("clan_name", "loc", "coda_type"))
            if day.year != yr or clan not in CLANS or loc in ("", "NA", "#N/A", "NaN") or kind in ("", "NA", "#N/A", "NaN"):
                counts["context"] += 1
                continue
            if n < 3 or n > 10:
                counts["count"] += 1
                continue
            try:
                gaps = [float(row[i]) for i in ints[:n-1]]
            except (ValueError, IndexError):
                counts["interval"] += 1
                continue
            if len(gaps) != n-1 or any(not isfinite(v) or v <= 0 for v in gaps):
                counts["interval"] += 1
                continue
            signature = (day.isoformat(), loc, clan, kind, n, tuple(gaps))
            if signature in seen:
                counts["repeat"] += 1
                continue
            seen.add(signature)
            count = len(gaps)
            xbar = (count + 1) / 2
            ybar = sum(log(v) for v in gaps) / count
            numerator = sum((j + 1 - xbar) * (log(v) - ybar) for j, v in enumerate(gaps))
            denominator = sum((j + 1 - xbar) ** 2 for j in range(count))
            catalog[(day.isoformat(), loc, clan, kind, n)].append(numerator / denominator)
            counts["kept"] += 1
    cells = {k: median(v) for k, v in catalog.items()}

    def forecast(key, typed):
        d, loc, clan, kind, n = key
        groups = defaultdict(lambda: defaultdict(list))
        donor_years, donor_clans = set(), set()
        for (od, oloc, oclan, okind, on), val in cells.items():
            if oclan == clan or od[:4] == d[:4] or on != n or (typed and okind != kind):
                continue
            groups[(od, oclan)][oloc].append(val)
            donor_years.add(od[:4]); donor_clans.add(oclan)
        if typed and (len(donor_clans) < 3 or len(donor_years) < 2):
            return None
        per_clan = defaultdict(list)
        for (od, oc), locations in groups.items():
            per_clan[oc].append(mean(median(vals) for vals in locations.values()))
        return mean(mean(v) for v in per_clan.values()) if per_clan else None

    rows = []
    for key, truth in cells.items():
        a, b = forecast(key, True), forecast(key, False)
        if a is not None and b is not None:
            rows.append((key, truth, a, b))
    by_date = defaultdict(list)
    for row in rows:
        by_date[row[0][0]].append(row[1:])
    losses = {"exact_form": [], "count_only": [], "zero": []}
    datevals = {}
    for d, values in by_date.items():
        trip = (mean(abs(y-a) for y,a,b in values), mean(abs(y-b) for y,a,b in values), mean(abs(y) for y,a,b in values))
        datevals[d] = trip
    for i, name in enumerate(losses):
        losses[name] = mean(v[i] for v in datevals.values()) if datevals else None
    yrs = sorted({d[:4] for d in datevals})
    rnd, samples = Random(52052), [[], []]
    per_year = {y: [mean(datevals[d][i] for d in datevals if d[:4] == y) for i in range(3)] for y in yrs}
    for _ in range(10000):
        drawn = [rnd.choice(yrs) for _ in yrs] if yrs else []
        if drawn:
            for j, idx in enumerate((1, 2)):
                samples[j].append(mean(per_year[y][idx] - per_year[y][0] for y in drawn))
    intervals = [[sorted(s)[249], sorted(s)[9749]] if s else [None, None] for s in samples]
    return {"counts": dict(counts), "score": {"eligible_cells": len(rows), "dates": len(by_date), "years": len(yrs), "clans": len({r[0][2] for r in rows}), "loss_mae": losses, "gain_ci95_year_bootstrap": {"count_only_minus_exact": intervals[0], "zero_minus_exact": intervals[1]}}}


if __name__ == "__main__":
    print(json.dumps(analyze(sys.argv[1]), indent=2, sort_keys=True))
