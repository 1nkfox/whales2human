#!/usr/bin/env python3
"""Descriptive S02 location-year duration and interval-grid audit."""
from __future__ import annotations

import argparse
import csv
import hashlib
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

EXPECTED = "96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf"
META = ("clan_name", "coda_type", "date", "loc", "year", "nclicks")
GRIDS = (Decimal("0.001"), Decimal("0.0001"), Decimal("0.00001"))


def dec(token: str) -> Decimal | None:
    try:
        value = Decimal(token)
    except (InvalidOperation, ValueError):
        return None
    return value if value.is_finite() else None


def mean(values: list[Decimal]) -> Decimal:
    return sum(values, Decimal(0)) / Decimal(len(values))


def read_rows(path: Path) -> tuple[list[dict[str, str]], str]:
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != EXPECTED:
        raise SystemExit(f"input SHA-256 mismatch: {digest}")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream)), digest


def audit(path: Path) -> None:
    rows, digest = read_rows(path)
    meta_missing = sum(any(not row[k].strip() or row[k].strip().upper() == "#N/A" for k in META) for row in rows)
    candidates: list[dict[str, object]] = []
    invalid_reconstruction = 0
    for row in rows:
        if any(not row[k].strip() or row[k].strip().upper() == "#N/A" for k in META):
            continue
        n = int(row["nclicks"])
        if not 3 <= n <= 10:
            continue
        gaps = [dec(row[f"ICI{i}"]) for i in range(1, n)]
        duration = dec(row["duration"])
        resid = None
        if duration is None or duration <= 0 or any(x is None for x in gaps):
            invalid_reconstruction += 1
        else:
            resid = duration - sum((x for x in gaps if x is not None), Decimal(0))
        valid_gaps = [x for x in gaps if x is not None and x > 0]
        grid_shares = [
            Decimal(sum(x % grid == 0 for x in valid_gaps)) / Decimal(len(valid_gaps))
            if valid_gaps else None
            for grid in GRIDS
        ]
        cell = (row["clan_name"], row["coda_type"], row["nclicks"])
        block = (row["loc"], row["year"])
        metrics: list[Decimal | None] = [
            resid,
            abs(resid) if resid is not None else None,
            Decimal(resid == 0) if resid is not None else None,
            *grid_shares,
        ]
        candidates.append({"cell": cell, "block": block, "date": row["date"], "metrics": metrics})

    # Match structure using metadata alone, then retain cells with >=2 dates
    # in each of at least two location-year blocks.
    dates_by_cell_block: dict[tuple[tuple[str, ...], tuple[str, str]], set[str]] = defaultdict(set)
    for item in candidates:
        dates_by_cell_block[(item["cell"], item["block"])].add(item["date"])
    block_dates_by_cell: dict[tuple[str, ...], dict[tuple[str, str], set[str]]] = defaultdict(dict)
    for (cell, block), dates in dates_by_cell_block.items():
        if len(dates) >= 2:
            block_dates_by_cell[cell][block] = dates
    matched = {cell for cell, blocks in block_dates_by_cell.items() if len(blocks) >= 2}

    daily: dict[tuple[tuple[str, ...], tuple[str, str], str], list[list[Decimal]]] = defaultdict(lambda: [[] for _ in range(6)])
    for item in candidates:
        if item["cell"] not in matched or item["date"] not in block_dates_by_cell[item["cell"]].get(item["block"], set()):
            continue
        for j, value in enumerate(item["metrics"]):
            if value is not None:
                daily[(item["cell"], item["block"], item["date"])][j].append(value)

    by_cell_metric: dict[tuple[str, ...], list[dict[tuple[str, str], list[Decimal]]]] = defaultdict(list)
    for (cell, block, date), values in daily.items():
        for j, vals in enumerate(values):
            if vals:
                while len(by_cell_metric[cell]) <= j:
                    by_cell_metric[cell].append(defaultdict(list))
                by_cell_metric[cell][j][block].append(mean(vals))

    labels = ("signed_resid_s", "abs_resid_s", "exact_sum_rate", "grid_1ms", "grid_0.1ms", "grid_0.01ms")
    print(f"SHA256 {digest}")
    print(f"rows {len(rows)} metadata_excluded {meta_missing} eligible {len(candidates)}")
    print(f"matched_cells {len(matched)} matched_blocks {len({b for c in matched for b in block_dates_by_cell[c]})} cell_blocks {sum(len(block_dates_by_cell[c]) for c in matched)}")
    print(f"invalid_reconstruction_rows {invalid_reconstruction}")
    block_metrics: dict[tuple[str, str], list[list[Decimal]]] = defaultdict(lambda: [[] for _ in range(4)])
    for item in candidates:
        if item["cell"] not in matched or item["date"] not in block_dates_by_cell[item["cell"]].get(item["block"], set()):
            continue
        for j, value in enumerate((item["metrics"][2], *item["metrics"][3:])):
            if value is not None:
                block_metrics[item["block"]][j].append(value)
    print("block loc year rows dates exact_sum grid_1ms grid_0.1ms grid_0.01ms")
    for block in sorted(block_metrics):
        n_dates = len({x["date"] for x in candidates if x["block"] == block and x["cell"] in matched})
        vals = [mean(v) if v else Decimal(0) for v in block_metrics[block]]
        n_rows = sum(x["block"] == block and x["cell"] in matched for x in candidates)
        print("BLOCK", *block, n_rows, n_dates, *(str(v.quantize(Decimal("0.000001"))) for v in vals))
    for j, label in enumerate(labels):
        between_cells: list[Decimal] = []
        within_cells: list[Decimal] = []
        larger = equal = smaller = 0
        for cell in matched:
            if len(by_cell_metric[cell]) <= j:
                continue
            blocks = by_cell_metric[cell][j]
            block_values = {b: mean(ds) for b, ds in blocks.items() if ds}
            if len(block_values) < 2:
                continue
            between = [abs(a - b) for idx, a in enumerate(block_values.values()) for b in list(block_values.values())[idx + 1:]]
            within = [abs(a - b) for ds in blocks.values() for idx, a in enumerate(ds) for b in ds[idx + 1:]]
            bval = mean(between)
            wval = mean(within) if within else Decimal(0)
            between_cells.append(bval)
            within_cells.append(wval)
            larger += bval > wval
            equal += bval == wval
            smaller += bval < wval
        if between_cells:
            bmed, wmed = sorted(between_cells)[len(between_cells) // 2], sorted(within_cells)[len(within_cells) // 2]
            ratio = "NA" if wmed == 0 else str((bmed / wmed).quantize(Decimal("0.000001")))
            print(f"{label} cells={len(between_cells)} median_between={bmed} median_within={wmed} ratio={ratio} larger/equal/smaller={larger}/{equal}/{smaller}")
            locs = sorted({b[0] for cell in matched for b in by_cell_metric[cell][j]})
            loo_ratios: list[Decimal] = []
            for loc in locs:
                lb, lw = [], []
                for cell in matched:
                    blocks = by_cell_metric[cell][j]
                    vals = {b: mean(ds) for b, ds in blocks.items() if b[0] != loc and ds}
                    if len(vals) < 2:
                        continue
                    lb.append(mean([abs(a - b) for idx, a in enumerate(vals.values()) for b in list(vals.values())[idx + 1:]]))
                    w = [abs(a - b) for b, ds in blocks.items() if b[0] != loc for idx, a in enumerate(ds) for b in ds[idx + 1:]]
                    lw.append(mean(w) if w else Decimal(0))
                if lb and sorted(lw)[len(lw)//2] != 0:
                    loo_ratios.append(sorted(lb)[len(lb)//2] / sorted(lw)[len(lw)//2])
            print("LOO_LOCATION_RATIO_RANGE", label, min(loo_ratios) if loo_ratios else "NA", max(loo_ratios) if loo_ratios else "NA", len(loo_ratios))
        else:
            print(f"{label} cells=0")
    print("DATE JACKKNIFE: date-weighted pooled metric min/max after deleting one date, by metric")
    for j, label in enumerate(labels):
        date_values: dict[str, list[Decimal]] = defaultdict(list)
        for (cell, block, date), vals in daily.items():
            if len(vals) > j and vals[j]:
                date_values[date].append(mean(vals[j]))
        pooled = {d: mean(v) for d, v in date_values.items()}
        leave = [mean([x for d, x in pooled.items() if d != omitted]) for omitted in pooled if len(pooled) > 1]
        print("JACKKNIFE", label, min(leave), max(leave))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    audit(args.input)


if __name__ == "__main__":
    main()
