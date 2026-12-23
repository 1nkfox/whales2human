#!/usr/bin/env python3
"""Sensitivity of T-1709 Pacific era transfer to the year-only 1992 block."""
import csv
import hashlib
import itertools
import math
import pathlib
import sys
from collections import defaultdict

EXPECTED = "96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf"
LENGTHS = tuple(range(4, 11))
CLAN_MISSING = {"", "NA", "#N/A"}


def load(path, include_1992=False):
    raw = pathlib.Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != EXPECTED:
        raise SystemExit("unexpected S02 v2 SHA-256")
    calls = []
    blocks = defaultdict(lambda: defaultdict(list))
    with pathlib.Path(path).open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            date = row["date"]
            year_only = date == "1992"
            if len(date) != 10 and not (include_1992 and year_only):
                continue
            clan = row["clan_name"]
            if clan in CLAN_MISSING:
                continue
            try:
                n = int(float(row["nclicks"]))
            except (ValueError, TypeError):
                continue
            if n not in LENGTHS:
                continue
            try:
                gaps = [float(row[f"ICI{i}"]) for i in range(1, n)]
            except (ValueError, TypeError):
                continue
            if not all(math.isfinite(g) and g > 0 for g in gaps):
                continue
            speed = math.log(sum(gaps) / len(gaps))
            year = 1992 if year_only else int(date[:4])
            day = row["loc"] + date
            calls.append((clan, day, year, n, speed))
            blocks[(clan, day)][n].append(speed)
    return calls, blocks


def cells(calls):
    sums = defaultdict(lambda: [0.0, 0])
    for clan, day, year, n, speed in calls:
        a = sums[(clan, day, year, n)]
        a[0] += speed
        a[1] += 1
    return [(clan, day, year, n, total / count, count)
            for (clan, day, year, n), (total, count) in sums.items() if count >= 3]


def era_table(cell_rows, era, clans):
    out = {g: {} for g in clans}
    for g in clans:
        for n in LENGTHS:
            vals = [v for c, _d, y, nn, v, _k in cell_rows
                    if c == g and nn == n and ((y <= 1995) if era == "early" else (y >= 1999))]
            if vals:
                out[g][n] = sum(vals) / len(vals)
    for n in LENGTHS:
        vals = [out[g][n] for g in clans if n in out[g]]
        mean = sum(vals) / len(vals) if vals else 0.0
        for g in clans:
            if n in out[g]:
                out[g][n] -= mean
    return out


def corr_for(early, late, clans, order):
    xs, ys = [], []
    for i, g in enumerate(clans):
        h = clans[order[i]]
        for n in LENGTHS:
            for m in LENGTHS:
                if n == m:
                    continue
                if n in early[g] and m in late[h]:
                    xs.append(early[g][n])
                    ys.append(late[h][m])
                else:
                    xs.append(0.0)
                    ys.append(0.0)
    den = math.sqrt(sum(x * x for x in xs) * sum(y * y for y in ys))
    return sum(x * y for x, y in zip(xs, ys)) / den if den else float("nan")


def evaluate(cell_rows, omit_day=None, omit_clan=None):
    if omit_day is not None:
        cell_rows = [q for q in cell_rows if not (q[0] == "SH" and q[1] == omit_day)]
    early_groups = {g for g, _d, y, _n, _v, _k in cell_rows if y <= 1995}
    late_groups = {g for g, _d, y, _n, _v, _k in cell_rows if y >= 1999}
    clans = sorted(early_groups & late_groups)
    if omit_clan is not None:
        clans = [g for g in clans if g != omit_clan]
    early, late = era_table(cell_rows, "early", clans), era_table(cell_rows, "late", clans)
    real = corr_for(early, late, clans, tuple(range(len(clans))))
    null = [corr_for(early, late, clans, o) for o in itertools.permutations(range(len(clans)))]
    null_sorted = sorted(null)
    at = (len(null_sorted) - 1) * 0.95
    lo = math.floor(at)
    q95 = null_sorted[lo] + (at - lo) * (null_sorted[min(lo + 1, len(null_sorted) - 1)] - null_sorted[lo])
    p = sum(v >= real - 1e-12 for v in null) / len(null)
    return clans, early, late, real, sum(null) / len(null), q95, p


def main(path):
    base_calls, _ = load(path)
    inc_calls, _ = load(path, include_1992=True)
    base_cells, inc_cells = cells(base_calls), cells(inc_calls)
    base = evaluate(base_cells)
    inc = evaluate(inc_cells)
    print("baseline clans", ",".join(base[0]), "cells", len(base_cells))
    print("baseline speed r/null_mean/null95/p", *(f"{x:.8f}" for x in base[3:]))
    print("include_1992 speed r/null_mean/null95/p", *(f"{x:.8f}" for x in inc[3:]))
    print("delta_r", f"{inc[3] - base[3]:+.8f}")
    by_length = defaultdict(list)
    for clan, day, year, n, speed in inc_calls:
        if day.endswith("1992") and year == 1992 and clan == "SH":
            by_length[n].append(speed)
    print("1992_qualified_lengths", ",".join(str(n) for n in LENGTHS if len(by_length[n]) >= 3))
    print("1992_eligible_calls_in_qualified_cells", sum(len(by_length[n]) for n in LENGTHS if len(by_length[n]) >= 3))
    print("included_leave_one_clan_out_delta_r")
    for clan in inc[0]:
        deleted = evaluate(inc_cells, omit_clan=clan)[3]
        print(clan, f"{deleted:.8f}", f"delta_from_full={deleted - inc[3]:+.8f}")
    controls = []
    for day in sorted({d for clan, d, y, _n, _v, _k in base_cells if clan == "SH" and y <= 1995}):
        call_count = sum(1 for g, d, y, n, _v in base_calls if g == "SH" and d == day and y <= 1995)
        day_cells = [q for q in base_cells if q[0] == "SH" and q[1] == day]
        if 8 <= call_count <= 18 and day_cells:
            controls.append((day, call_count))
    deltas = []
    for index, (day, count) in enumerate(controls, 1):
        r = evaluate(base_cells, omit_day=day)[3]
        deltas.append(r - base[3])
        print("matched_day_omission", index, "valid_calls", count, "delta_r", f"{r - base[3]:+.8f}")
    max_abs = max((abs(x) for x in deltas), default=0.0)
    print("control_count", len(controls), "max_abs_day_delta", f"{max_abs:.8f}",
          "year_only_abs_delta_exceeds_control", abs(inc[3] - base[3]) > max_abs,
          "sign_reversed", (base[3] > 0) != (inc[3] > 0))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python -I experiments/accent/date-resolution.py S02_V2.csv")
    main(sys.argv[1])
