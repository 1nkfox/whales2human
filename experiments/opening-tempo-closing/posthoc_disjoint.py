"""Post-hoc sensitivity check after PR #1291 review.

Addresses two review findings without altering the frozen score.py result:
1. Part-whole coupling: replaces y = log(ICI_last / median(ICI_1..k-2)) with a
   strictly disjoint closing ratio y_disjoint = log(ICI_last / median(ICI_4..k-2)),
   sharing ZERO gaps with x_open = log(median(ICI_1..3)) for nClicks >= 6.
2. Prediction-time conditioning: drops final nClicks (unknown at click 4) and
   evaluates a prefix-only click-4 forecast (y_disjoint ~ 1 vs 1 + x_open),
   plus the raw final-gap target log(ICI_last) ~ 1 vs 1 + x_open.

Usage:
    python3 -I experiments/opening-tempo-closing/posthoc_disjoint.py "$D/S01/sperm-whale-dialogues.csv" "$D/S02/pacific_coda_data.csv"
"""
from __future__ import annotations

import csv
import hashlib
import math
import random
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

S01_SHA = "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
S02_SHA = "96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf"

S01_DEV = {
    "sw106a": "2014-04-16", "sw106b": "2014-04-16",
    "sw114a": "2014-04-24", "sw114b": "2014-04-24",
    "sw119a": "2014-04-29", "sw119b": "2014-04-29",
    "sw061b": "2015-03-02",
    "sw078a": "2015-03-19", "sw078b": "2015-03-19", "sw078c": "2015-03-19",
    "sw085a": "2015-03-26",
    "sw090a": "2015-03-31", "sw090b": "2015-03-31",
}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SHUFFLES = 499
SEED = 2026


def fit_1d(xs: list[float], ys: list[float]) -> tuple[float, float]:
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    slope = sxy / (sxx + 1e-12)
    return my - slope * mx, slope


def eq_mae(rows: list[dict], key: str, preds: list[float]) -> float:
    by_d: dict[str, list[float]] = defaultdict(list)
    for r, p in zip(rows, preds):
        by_d[r["date"]].append(abs(r[key] - p))
    return sum(sum(v) / len(v) for v in by_d.values()) / len(by_d)


def eval_prefix_only(rows: list[dict], target_key: str, s01_mean: float, s01_mod: tuple[float, float]) -> dict:
    years = sorted({r["year"] for r in rows})
    pb = [0.0] * len(rows)
    pa = [0.0] * len(rows)
    fold_mods = {}
    slopes = []
    for yr in years:
        tr = [r for r in rows if r["year"] != yr]
        mu = sum(r[target_key] for r in tr) / len(tr)
        a, b = fit_1d([r["x_open"] for r in tr], [r[target_key] for r in tr])
        fold_mods[yr] = (a, b)
        slopes.append(b)
        for i, r in enumerate(rows):
            if r["year"] == yr:
                pb[i] = mu
                pa[i] = a + b * r["x_open"]
    mb = eq_mae(rows, target_key, pb)
    ma = eq_mae(rows, target_key, pa)
    gain = mb - ma

    # Within-date shuffle null (prefix-only, no nClicks)
    by_d: dict[str, list[int]] = defaultdict(list)
    for i, r in enumerate(rows):
        by_d[r["date"]].append(i)
    movable = [idxs for idxs in by_d.values() if len(idxs) >= 2]
    rng = random.Random(SEED)
    nulls = []
    for _ in range(SHUFFLES):
        shuf = [r["x_open"] for r in rows]
        for idxs in movable:
            vals = [rows[i]["x_open"] for i in idxs]
            rng.shuffle(vals)
            for orig, val in zip(idxs, vals):
                shuf[orig] = val
        ps = [fold_mods[r["year"]][0] + fold_mods[r["year"]][1] * shuf[i] for i, r in enumerate(rows)]
        nulls.append(mb - eq_mae(rows, target_key, ps))
    nulls.sort()
    p95 = nulls[int(math.ceil(0.95 * len(nulls))) - 1]

    tr_b = [s01_mean] * len(rows)
    tr_a = [s01_mod[0] + s01_mod[1] * r["x_open"] for r in rows]
    tr_g = eq_mae(rows, target_key, tr_b) - eq_mae(rows, target_key, tr_a)
    return {
        "slope": sum(slopes) / len(slopes),
        "mb": mb, "ma": ma, "gain": gain, "p95": p95, "tr_g": tr_g,
    }


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 -I experiments/opening-tempo-closing/posthoc_disjoint.py <S01.csv> <S02.csv>")
    p1, p2 = Path(sys.argv[1]), Path(sys.argv[2])
    assert hashlib.sha256(p1.read_bytes()).hexdigest() == S01_SHA
    assert hashlib.sha256(p2.read_bytes()).hexdigest() == S02_SHA

    s01 = []
    seen1: dict[tuple[str, int], list[list[float]]] = defaultdict(list)
    with p1.open(newline="", encoding="utf-8-sig") as fh:
        for r in csv.DictReader(fh):
            tag = (r.get("REC") or "")[:6]
            if tag not in S01_DEV:
                continue
            k = int(float(r["nClicks"]))
            if k < 6:
                continue
            gaps = [float(r[f"ICI{i}"]) for i in range(1, k)]
            if min(gaps) <= 0.015:
                continue
            d = S01_DEV[tag]
            if any(all(abs(a - b) <= 0.002 for a, b in zip(gaps, prev)) for prev in seen1[(d, k)]):
                continue
            seen1[(d, k)].append(gaps)
            s01.append({
                "date": d, "year": d[:4],
                "x_open": math.log(statistics.median(gaps[:3])),
                "y_disj": math.log(gaps[-1] / statistics.median(gaps[3:-1])),
                "y_last": math.log(gaps[-1]),
            })

    by_clan: dict[str, list[dict]] = defaultdict(list)
    seen2: dict[tuple[str, str, int], list[list[float]]] = defaultdict(list)
    with p2.open(newline="", encoding="utf-8-sig") as fh:
        for r in csv.DictReader(fh):
            clan = (r.get("clan_name") or "").strip()
            d = (r.get("date") or "").strip()
            if not clan or clan == "#N/A" or not DATE_RE.match(d):
                continue
            k = int(float(r["nclicks"]))
            if k < 6:
                continue
            gaps = [float(r[f"ICI{i}"]) for i in range(1, k)]
            if min(gaps) <= 0.015:
                continue
            if any(all(abs(a - b) <= 0.002 for a, b in zip(gaps, prev)) for prev in seen2[(clan, d, k)]):
                continue
            seen2[(clan, d, k)].append(gaps)
            by_clan[clan].append({
                "date": d, "year": d[:4],
                "x_open": math.log(statistics.median(gaps[:3])),
                "y_disj": math.log(gaps[-1] / statistics.median(gaps[3:-1])),
                "y_last": math.log(gaps[-1]),
            })

    for label, key in [
        ("POST-HOC 1: Strictly disjoint ratio log(ICI_last / median(ICI_4..k-2)), prefix-only (no nClicks)", "y_disj"),
        ("POST-HOC 2: Raw final gap log(ICI_last), prefix-only (no nClicks)", "y_last"),
    ]:
        s01_mean = sum(r[key] for r in s01) / len(s01)
        s01_mod = fit_1d([r["x_open"] for r in s01], [r[key] for r in s01])
        print(f"\n=== {label} ===")
        print(f"S01 DEV (n={len(s01)}): slope={s01_mod[1]:+.4f}")
        print(f"{'Clan':<6} {'n':>5} {'Slope':>8} {'BaseMAE':>8} {'AugMAE':>8} {'Gain':>8} {'ShufP95':>8} {'S01->Cl':>8}")
        for clan, rows in sorted(by_clan.items()):
            res = eval_prefix_only(rows, key, s01_mean, s01_mod)
            print(
                f"{clan:<6} {len(rows):>5} {res['slope']:>+8.4f} {res['mb']:>8.5f} "
                f"{res['ma']:>8.5f} {res['gain']:>+8.5f} {res['p95']:>+8.5f} {res['tr_g']:>+8.5f}"
            )


if __name__ == "__main__":
    main()
