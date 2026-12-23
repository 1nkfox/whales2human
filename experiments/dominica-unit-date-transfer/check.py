#!/usr/bin/env python3
"""Independent recount of the paired S01 date/unit prediction summary."""
import argparse
import csv
import hashlib
import json
import math
import random
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

EXPECTED = "53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45"


def read_source(p):
    if hashlib.sha256(p.read_bytes()).hexdigest() != EXPECTED:
        raise SystemExit("source digest mismatch")
    accepted, exclusions, ids = [], Counter(), set()
    for row in csv.DictReader(p.open(encoding="utf-8-sig", newline="")):
        exclusions["raw"] += 1
        key = row["codaNUM2018"]
        if not key or key in ids:
            raise SystemExit("codaNUM2018 is not unique")
        ids.add(key)
        day = datetime.strptime(row["Date"].replace("/", "-"), "%d-%m-%Y").date()
        if not 2005 <= day.year <= 2012:
            exclusions["other_year"] += 1
            continue
        unit = row["Unit"]
        if unit in ("", "ZZZ"):
            exclusions["unknown_unit"] += 1
            continue
        try:
            is_five = int(row["nClicks"]) == 5
        except (TypeError, ValueError):
            is_five = False
        if not is_five:
            exclusions["not_five_clicks"] += 1
            continue
        label = row["CodaType"]
        if not label or "NOISE" in label.upper():
            exclusions["invalid_type"] += 1
            continue
        try:
            raw = tuple(float(row[f"ICI{i}"]) for i in range(1, 5))
        except (ValueError, KeyError):
            exclusions["invalid_gaps"] += 1
            continue
        if not all(math.isfinite(v) and v > 0 for v in raw):
            exclusions["invalid_gaps"] += 1
            continue
        accepted.append(("F+U" if unit in ("F", "U") else unit, day, label,
                         key, tuple(math.log(v * 1000) for v in raw)))
        exclusions["eligible"] += 1
    return accepted, exclusions


def hash_order(key):
    return hashlib.sha256(("w2h-dominica-unit-date-v1|" + key).encode()).hexdigest()


def centers(pool, type_counts):
    answer = {}
    for label in sorted(type_counts):
        n = type_counts[label]
        if n < 5:
            continue
        ordered = sorted(pool[label], key=lambda r: (hash_order(r[3]), r[3]))
        k = min(20, n)
        answer[label] = tuple(sum(row[4][j] for row in ordered[:k]) / k for j in range(4))
    return answer


def classify(x, model):
    best_label, best_distance = None, None
    for label in sorted(model):
        distance = sum((x[j] - model[label][j]) ** 2 for j in range(4))
        if best_distance is None or (distance, label) < (best_distance, best_label):
            best_label, best_distance = label, distance
    return best_label


def recount(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[(row[0], row[1])].append(row)
    scored = []
    excluded = Counter()
    candidate_hist = Counter()
    for (unit, day), test in sorted(groups.items(), key=lambda z: (z[0][1], z[0][0])):
        pool_date = [r for r in rows if r[1] != day]
        pool_unit = [r for r in rows if r[1] != day and r[0] != unit]
        by_date, by_unit = defaultdict(list), defaultdict(list)
        for r in pool_date: by_date[r[2]].append(r)
        for r in pool_unit: by_unit[r[2]].append(r)
        common = sorted(t for t in by_date.keys() & by_unit.keys()
                        if len(by_date[t]) >= 5 and len(by_unit[t]) >= 5)
        candidate_hist[len(common)] += 1
        def centroid(items):
            rows_sorted = sorted(items, key=lambda z: (hash_order(z[3]), z[3]))[:20]
            return tuple(sum(z[4][j] for z in rows_sorted) / len(rows_sorted) for j in range(4))
        # Build class prototypes from every common training type, including types unseen in test.
        dmodel, umodel = {}, {}
        for t in common:
            k = min(20, len(by_date[t]), len(by_unit[t]))
            dmodel[t] = centroid(by_date[t][:] if k == 20 else sorted(by_date[t], key=lambda z: (hash_order(z[3]), z[3]))[:k])
            umodel[t] = centroid(by_unit[t][:] if k == 20 else sorted(by_unit[t], key=lambda z: (hash_order(z[3]), z[3]))[:k])
        seen_test = defaultdict(list)
        for r in test:
            if r[2] in dmodel:
                seen_test[r[2]].append(r)
            else:
                excluded[r[2]] += 1
        if not seen_test:
            continue
        per_type = []
        for t in sorted(seen_test):
            calls = seen_test[t]
            per_type.append((sum(classify(z[4], dmodel) == t for z in calls) / len(calls),
                             sum(classify(z[4], umodel) == t for z in calls) / len(calls), len(calls)))
        scored.append((unit, day, sum(x[0] for x in per_type) / len(per_type),
                       sum(x[1] for x in per_type) / len(per_type), sum(x[2] for x in per_type)))
    daily = defaultdict(list)
    for x in scored: daily[x[1]].append(x)
    totals = {}
    for day, cells in daily.items():
        totals[day.isoformat()] = (
            len(cells), sum(x[4] for x in cells),
            sum(x[2] for x in cells) / len(cells),
            sum(x[3] for x in cells) / len(cells),
            sum(x[2] - x[3] for x in cells) / len(cells))
    return scored, totals, candidate_hist, excluded


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input", type=Path)
    ap.add_argument("--out", type=Path, default=Path("experiments/dominica-unit-date-transfer"))
    a = ap.parse_args()
    rows, counts = read_source(a.input)
    cell, daily, candidate_hist, excluded = recount(rows)
    summary = json.loads((a.out / "summary.json").read_text(encoding="utf-8"))
    listed = {}
    with (a.out / "date_scores.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f): listed[r["date"]] = r
    if len(daily) != len(listed): raise SystemExit("date count differs")
    for day, expected in daily.items():
        got = listed.get(day)
        if got is None: raise SystemExit(f"missing date {day}")
        numerical = (int(got["cells"]), int(got["n_scored"]), float(got["date_balanced_macro_accuracy"]),
                     float(got["unit_balanced_macro_accuracy"]), float(got["difference"]))
        if numerical[:2] != expected[:2] or any(abs(x-y) > 2e-11 for x,y in zip(numerical[2:],expected[2:])):
            raise SystemExit(f"date mismatch {day}: {numerical} != {expected}")
    diff = [v[4] for v in daily.values()]
    observed = sum(diff) / len(diff)
    date_acc = sum(v[2] for v in daily.values()) / len(daily)
    unit_acc = sum(v[3] for v in daily.values()) / len(daily)
    if abs(observed - summary["difference"]) > 2e-11:
        raise SystemExit("overall paired difference differs")
    if abs(date_acc - summary["date_balanced_macro_accuracy"]) > 2e-11 or abs(unit_acc - summary["unit_balanced_macro_accuracy"]) > 2e-11:
        raise SystemExit("overall accuracies differ")
    rng = random.Random(16)
    differences = [v[4] for _, v in sorted(daily.items())]
    replicates = sorted(sum(differences[rng.randrange(len(differences))]
                            for _ in differences) / len(differences) for _ in range(10_000))
    interval = (replicates[int(0.025 * 9_999)], replicates[int(0.975 * 9_999)])
    if any(abs(x-y) > 2e-11 for x, y in zip(interval, summary["bootstrap_95"])):
        raise SystemExit("date bootstrap interval differs")
    by_unit = defaultdict(list)
    for unit, day, da, ua, n in cell:
        by_unit[unit].append((da, ua, n))
    unit_file = {}
    with (a.out / "unit_scores.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f): unit_file[r["unit"]] = r
    if set(unit_file) != set(by_unit): raise SystemExit("per-unit rows differ")
    for unit, cells in by_unit.items():
        got = unit_file[unit]
        means = (sum(z[0] for z in cells) / len(cells),
                 sum(z[1] for z in cells) / len(cells),
                 sum(z[0] - z[1] for z in cells) / len(cells))
        if int(got["cells"]) != len(cells) or int(got["n_scored"]) != sum(z[2] for z in cells):
            raise SystemExit(f"per-unit counts differ for {unit}")
        if any(abs(float(got[k]) - v) > 2e-11 for k, v in zip(("date_balanced_macro_accuracy", "unit_balanced_macro_accuracy", "difference"), means)):
            raise SystemExit(f"per-unit metrics differ for {unit}")
    if dict(sorted(candidate_hist.items())) != {int(k): v for k, v in summary["candidate_count_histogram"].items()}:
        raise SystemExit("training-defined class counts differ")
    if dict(sorted(excluded.items())) != summary["unsupported_test_labels_by_type"]:
        raise SystemExit("unsupported test label exclusions differ")
    if counts["eligible"] != 3197 or len(cell) != 82 or len(daily) != 78:
        raise SystemExit("eligibility or fold count differs from structural recount")
    support = summary["preflight_support"]
    if (support["dates"], support["units"], support["types"], support["supported_test_codas"]) != (78, 10, 5, 3197):
        raise SystemExit("frozen support gate differs from structural recount")
    if sorted({r[0] for r in rows}) != ["A", "D", "F+U", "J", "K", "N", "P", "R", "T", "V"]:
        raise SystemExit("social-unit grouping differs")
    print(f"independent check passed: {counts['eligible']} rows, {len(cell)} paired cells, {len(daily)} dates")
    print(f"date-held {sum(v[2] for v in daily.values())/len(daily):.12g}; unit-held {sum(v[3] for v in daily.values())/len(daily):.12g}; difference {observed:.12g}")
    print(f"training-defined candidate classes/cell: {dict(sorted(candidate_hist.items()))}; unsupported test labels: {dict(sorted(excluded.items()))}")

if __name__ == "__main__": main()
