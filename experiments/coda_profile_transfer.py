"""Frozen within-coda log-gap slope transfer test for S02 v2."""
import csv
from collections import Counter, defaultdict
from datetime import date
from hashlib import sha256
import json
from math import isfinite, log
from pathlib import Path
from random import Random
from statistics import mean, median
import sys

SHA = "96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf"
CLANS = {"FP", "PALI", "PO", "REG", "RI", "SH", "SI"}
MISSING = {"", "NA", "#N/A", "NaN"}


def slope(gaps):
    x = [log(v) for v in gaps]
    xm = (len(x) + 1) / 2
    ym = mean(x)
    return sum((j - xm) * (v - ym) for j, v in enumerate(x, 1)) / sum((j - xm) ** 2 for j in range(1, len(x) + 1))


def load(path):
    raw = Path(path).read_bytes()
    if sha256(raw).hexdigest() != SHA:
        raise SystemExit("Unexpected S02 digest")
    cells, seen, counts = defaultdict(list), set(), Counter()
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        for line, r in enumerate(csv.DictReader(f), 2):
            counts["rows"] += 1
            try:
                d = date.fromisoformat(r["date"])
                n = int(r["nclicks"])
            except (ValueError, TypeError):
                counts["bad_date_or_count"] += 1
                continue
            clan, loc, form = (r[k].strip() for k in ("clan_name", "loc", "coda_type"))
            if d.year != int(r["year"]) or clan not in CLANS or loc in MISSING or form in MISSING:
                counts["missing_context"] += 1
                continue
            if not 3 <= n <= 10:
                counts["out_of_range_count"] += 1
                continue
            try:
                gaps = tuple(float(r[f"ICI{i}" ]) for i in range(1, n))
            except (ValueError, KeyError):
                counts["bad_intervals"] += 1
                continue
            if len(gaps) != n - 1 or any(not isfinite(x) or x <= 0 for x in gaps):
                counts["bad_intervals"] += 1
                continue
            key = (d.isoformat(), loc, clan, form, n)
            duplicate = (key, gaps)
            if duplicate in seen:
                counts["collapsed_repeat"] += 1
                continue
            seen.add(duplicate)
            cells[key].append(slope(gaps))
            counts["valid_vectors"] += 1
    targets = {k: median(v) for k, v in cells.items()}
    counts["target_cells"] = len(targets)
    return targets, counts


def predict(target, targets, exact):
    day, loc, clan, form, n = target
    year = day[:4]
    by_context = defaultdict(list)
    donor_clans, donor_years = set(), set()
    for (d, place, c, f, count), value in targets.items():
        if c == clan or d[:4] == year or count != n or (exact and f != form):
            continue
        by_context[(d, c)].append((place, value))
        donor_clans.add(c)
        donor_years.add(d[:4])
    if exact and (len(donor_clans) < 3 or len(donor_years) < 2):
        return None
    clan_dates = defaultdict(list)
    for (d, c), rows in by_context.items():
        places = defaultdict(list)
        for place, value in rows:
            places[place].append(value)
        clan_dates[c].append(mean(median(v) for v in places.values()))
    if not clan_dates:
        return None
    return mean(mean(v) for v in clan_dates.values())


def score(targets):
    rows = []
    for k, y in targets.items():
        p_form = predict(k, targets, True)
        p_count = predict(k, targets, False)
        if p_form is not None and p_count is not None:
            rows.append((k, y, p_form, p_count))
    dates = defaultdict(list)
    for row in rows:
        dates[row[0][0]].append(row)
    yearly, clans, cells = defaultdict(list), defaultdict(list), []
    for d, vals in dates.items():
        losses = [mean(abs(y - p) for _, y, p, _ in vals), mean(abs(y - pc) for _, y, _, pc in vals), mean(abs(y) for _, y, _, _ in vals)]
        yearly[d[:4]].append(losses)
        clans[vals[0][0][2]].append(losses)
        cells.extend(vals)
    date_loss = {d: [mean(abs(y - p) for _, y, p, _ in vals), mean(abs(y - pc) for _, y, _, pc in vals), mean(abs(y) for _, y, _, _ in vals)] for d, vals in dates.items()}
    overall = [mean(v[i] for v in date_loss.values()) for i in range(3)] if date_loss else [None] * 3
    gains = [overall[i] - overall[0] for i in (1, 2)] if date_loss else [None, None]
    rng, boots = Random(52052), [[], []]
    years = sorted({d[:4] for d in dates})
    if years:
        year_losses = {y: [mean(date_loss[d][i] for d in date_loss if d[:4] == y) for i in range(3)] for y in years}
        for _ in range(10000):
            sample = [rng.choice(years) for _ in years]
            for b, i in enumerate((1, 2)):
                boots[b].append(mean(year_losses[y][i] - year_losses[y][0] for y in sample))
    ci = [[sorted(x)[249], sorted(x)[9749]] if x else [None, None] for x in boots]
    sign = lambda v: (v > 0) - (v < 0)
    sign_match = [mean(sign(y) == sign(p) for _, y, p, pc in cells), mean(sign(y) == sign(pc) for _, y, p, pc in cells)] if cells else [None, None]
    omissions = {}
    for name, groups in (("year", sorted({k[0][:4] for k, *_ in cells})), ("clan", sorted({k[2] for k, *_ in cells})), ("date", sorted(dates))):
        result = []
        for g in groups:
            remain = [r for r in cells if (r[0][0][:4] if name == "year" else r[0][2] if name == "clan" else r[0][0]) != g]
            kept = defaultdict(list)
            for k, y, pf, pc in remain:
                kept[k[0]].append((y, pf, pc))
            ds = {d: [mean(abs(y-pf) for y,pf,pc in v), mean(abs(y-pc) for y,pf,pc in v), mean(abs(y) for y,pf,pc in v)] for d,v in kept.items()}
            if ds:
                result.append([mean(v[i] for v in ds.values()) for i in range(3)])
        omissions[name] = {"n": len(result), "min_exact_minus_count_gain": min((r[1]-r[0] for r in result), default=None), "min_exact_minus_zero_gain": min((r[2]-r[0] for r in result), default=None)}
    return {"eligible_cells": len(cells), "dates": len(dates), "years": len(years), "target_clans": len({k[2] for k, *_ in cells}), "loss_mae": {"exact_form": overall[0], "count_only": overall[1], "zero": overall[2]}, "gain_over_exact_form": {"count_only_minus_exact": gains[0], "zero_minus_exact": gains[1]}, "gain_ci95_year_bootstrap": {"count_only_minus_exact": ci[0], "zero_minus_exact": ci[1]}, "sign_agreement": {"exact_form": sign_match[0], "count_only": sign_match[1]}, "omission": omissions, "meets_floor": len(cells) >= 50 and len(dates) >= 10 and len(years) >= 5 and len({k[2] for k, *_ in cells}) >= 4}


def main():
    targets, counts = load(sys.argv[1])
    result = {"counts": dict(counts), "score": score(targets)}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
