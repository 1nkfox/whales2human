#!/usr/bin/env python3
"""Independent Decimal recount of decisive S02 campaign audit quantities."""
import csv
import hashlib
import sys
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

EXPECTED = "96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf"
P = Path(sys.argv[1])
assert hashlib.sha256(P.read_bytes()).hexdigest() == EXPECTED
with P.open(encoding="utf-8-sig", newline="") as f:
    raw = list(csv.DictReader(f))
assert len(raw) == 24237
missing = lambda r, c: not r[c].strip() or r[c].strip().upper() == "#N/A"
usable = [r for r in raw if not any(missing(r, c) for c in
          ("clan_name", "coda_type", "date", "loc", "year", "nclicks"))
          and 3 <= int(r["nclicks"]) <= 10]
assert len(usable) == 22829
exact_sum = 0
for r in usable:
    n = int(r["nclicks"])
    values = [Decimal(r[f"ICI{i}"]) for i in range(1, n)]
    assert Decimal(r["duration"]).is_finite() and all(x.is_finite() for x in values)
    exact_sum += Decimal(r["duration"]) == sum(values, Decimal(0))
assert exact_sum == len(usable)

dates = defaultdict(set)
for r in usable:
    dates[(r["clan_name"], r["coda_type"], r["nclicks"], r["loc"], r["year"])].add(r["date"])
cells = defaultdict(dict)
for (clan, typ, n, loc, year), ds in dates.items():
    if len(ds) >= 2:
        cells[(clan, typ, n)][(loc, year)] = ds
cells = {c: b for c, b in cells.items() if len(b) >= 2}
assert len(cells) == 177
assert len({b for blocks in cells.values() for b in blocks}) == 26
assert sum(len(blocks) for blocks in cells.values()) == 574

grid = [Decimal("0.001"), Decimal("0.0001"), Decimal("0.00001")]
# Independently gather daily means by metadata cell and location-year block.
daily = defaultdict(lambda: [[], [], [], [], [], []])
for r in usable:
    cell = (r["clan_name"], r["coda_type"], r["nclicks"])
    block = (r["loc"], r["year"])
    if cell not in cells or block not in cells[cell] or r["date"] not in cells[cell][block]:
        continue
    n = int(r["nclicks"])
    gaps = [Decimal(r[f"ICI{i}"]) for i in range(1, n)]
    residual = Decimal(r["duration"]) - sum(gaps, Decimal(0))
    daily[(cell, block, r["date"])][0].append(residual)
    daily[(cell, block, r["date"])][1].append(abs(residual))
    daily[(cell, block, r["date"])][2].append(Decimal(residual == 0))
    for j, step in enumerate(grid, 3):
        daily[(cell, block, r["date"])][j].append(
            Decimal(sum(x > 0 and x % step == 0 for x in gaps)) / Decimal(sum(x > 0 for x in gaps)))

def avg(v):
    return sum(v, Decimal(0)) / len(v)

names = ("signed_resid_s", "abs_resid_s", "exact_sum_rate", "grid_1ms", "grid_0.1ms", "grid_0.01ms")
block_dates = defaultdict(lambda: defaultdict(lambda: [[] for _ in names]))
for (cell, block, date), series in daily.items():
    for j, vals in enumerate(series):
        block_dates[cell][block][j].append(avg(vals))

for j, name in enumerate(names):
    between, within, cmp = [], [], [0, 0, 0]
    for cell, blocks in block_dates.items():
        bv, wv = [], []
        for block, series in blocks.items():
            ds = series[j]
            if ds:
                bv.append(avg(ds))
                wv.extend(abs(ds[a] - ds[b]) for a in range(len(ds)) for b in range(a + 1, len(ds)))
        if len(bv) < 2:
            continue
        b = avg([abs(bv[a] - bv[b]) for a in range(len(bv)) for b in range(a + 1, len(bv))])
        w = avg(wv) if wv else Decimal(0)
        between.append(b); within.append(w)
        cmp[0 if b > w else 1 if b == w else 2] += 1
    medb, medw = sorted(between)[len(between)//2], sorted(within)[len(within)//2]
    print(name, len(between), medb, medw, "NA" if medw == 0 else (medb/medw).quantize(Decimal("0.000001")), *cmp)

print("INDEPENDENT CHECK PASS", len(raw), len(usable), "exact_duration_sums", exact_sum,
      len(cells), len({b for x in cells.values() for b in x}), sum(len(x) for x in cells.values()))
