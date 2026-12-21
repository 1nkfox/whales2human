"""Choose recorded order versus reversal from four interior gaps."""
import argparse
import csv
import hashlib
import random
from collections import Counter, defaultdict
from datetime import date, datetime
from fractions import Fraction as F
from pathlib import Path
from statistics import mean
from typing import NamedTuple

FILES = {
    "S01": ("DominicaCodas.csv",
            "53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45"),
    "S02": ("pacific_coda_data.csv",
            "96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf"),
    "S03": ("codasp.galapagos.20260423.csv",
            "7836c5e6c051927f2f4ead31414ad3250603664ceaadcb43edde3c5aa34c638d"),
}


class Call(NamedTuple):
    day: str
    line: int
    region: str
    interior: tuple


def load(folder, source):
    name, pin = FILES[source]
    path = folder / source / name
    if hashlib.sha256(path.read_bytes()).hexdigest() != pin:
        raise ValueError(f"Check version of {name}")
    keys, seen, counts = set(), set(), Counter()
    kept = {7: [], 9: []}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for i, r in enumerate(csv.DictReader(stream), 2):
            counts["rows"] += 1
            if source == "S01":
                day = datetime.strptime(r["Date"].replace("/", "-"), "%d-%m-%Y").date()
                if not 2005 <= day.year <= 2012:
                    counts["other years"] += 1
                    continue
                key = r["codaNUM2018"]
                n = int(r["nClicks"])
            elif source == "S02":
                if len(r["date"]) != 10 or r["date"][:4] != r["year"]:
                    counts["bad date"] += 1
                    continue
                day = date.fromisoformat(r["date"])
                key = day, r["grpvar"], r["coda_number"]
                n = int(r["nclicks"])
            else:
                day = datetime.strptime(r["date"], "%Y%m%d").date()
                key = day, r["codanum"]
                n = 1 + max(int(k[3:]) for k, v in r.items()
                            if k.startswith("ICI") and F(v or 0))
            if key in keys:
                raise ValueError(f"Repeated key at line {i}")
            keys.add(key)
            if n not in kept:
                counts["other lengths"] += 1
                continue
            g = tuple(F(r[f"ICI{j}"] or 0) for j in range(1, n))
            if (day, g) in seen:
                counts[f"{n} repeated"] += 1
                continue
            seen.add((day, g))
            k = (n - 5) // 2
            interior = g[k:k + 4]
            if min(interior) < F(15, 1000):
                counts[f"{n} short gap"] += 1
                continue
            kept[n].append(Call(day.isoformat(), i, r.get("loc", source), interior))
    print(source, dict(counts), "kept", {n: len(v) for n, v in kept.items()})
    return kept


def sign(x):
    return (x > 0) - (x < 0)


def votes(g):
    """Both signs flip under reversal. The first removes geometric drift."""
    a, b, c, d = g
    return sign(a * c**3 - d * b**3), sign(d - a)


def scores(rows, signs, details=False):
    by_day, totals = defaultdict(list), (Counter(), Counter())
    for row in rows:
        points = tuple(1 + s * v for s, v in zip(signs, votes(row.interior)))
        for counter, x in zip(totals, points):
            counter[x] += 1
        by_day[row.day].append(points)
        if details:
            print("row", row.day, row.line, *[("miss", "tie", "hit")[x] for x in points])
    days = {}
    for day, pairs in sorted(by_day.items()):
        days[day] = tuple(F(sum(col), 2 * len(pairs)) for col in zip(*pairs))
    return days, totals


def averages(days):
    return tuple(map(mean, zip(*days.values())))


def train(rows):
    days, _ = scores(rows, (1, 1))
    return tuple(1 if x >= F(1, 2) else -1 for x in averages(days))


def show(label, rows, signs, primary=False, details=False):
    print(label, "rows", len(rows))
    if not rows:
        return
    days, totals = scores(rows, signs, details)
    a, b = averages(days)
    sizes = Counter(r.day for r in rows)
    print("hit/tie/miss", *[(c[2], c[1], c[0]) for c in totals])
    print("dates", len(days), "shape trend gain", *[f"{float(x):.6f}" for x in (a, b, a-b)])
    if not primary:
        return
    # Extra summaries after scoring. Reuse the two original votes.
    wins = Counter(sign(x - y) for x, y in days.values())
    print("shape vs trend dates (win/tie/loss)", wins[1], wins[0], wins[-1])
    print("row-weighted means", *[(c[2] + c[1] / 2) / len(rows) for c in totals])
    for day, (x, y) in days.items():
        print("date", day, sizes[day], f"{float(x):.6f}", f"{float(y):.6f}")
    largest = max(days, key=sizes.get)
    print("largest", largest, sizes[largest], "excluding it",
          *map(float, averages({k: v for k, v in days.items() if k != largest})))
    if label != "S02 seven":
        return
    years = sorted({d[:4] for d in days})
    drop = [averages({k: v for k, v in days.items() if k[:4] != y}) for y in years]
    print("leave one year", len(years), "range", float(min(drop)[0]), float(max(drop)[0]))
    bootstrap(days)


def bootstrap(days):
    """One draw resamples date scores together for both rules."""
    rng = random.Random(73)
    pairs = [(float(a), float(b)) for a, b in days.values()]
    out = []
    for _ in range(10000):
        x, y = zip(*rng.choices(pairs, k=len(pairs)))
        out.append((sum(x) / len(pairs), (sum(x) - sum(y)) / len(pairs), sum(y) / len(pairs)))
    for name, col in zip(("shape", "gain", "trend"), zip(*out)):
        ordered = sorted(col)
        print(name, "95% date bootstrap", f"{ordered[249]:.6f}", f"{ordered[9749]:.6f}")


def level(g):
    return 20 * max(g[0], g[3]) <= 21 * min(g[0], g[3])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--rows", action="store_true", help="include CSV lines and both decisions")
    args = parser.parse_args()
    training = load(args.folder, "S01")
    signs = train(training[7])
    print("Dominica signs (shape, trend)", signs)
    for source in FILES:
        data = training if source == "S01" else load(args.folder, source)
        rows = data[7]
        show(source + " seven", rows, signs, True, args.rows)
        show(source + " near-level", [r for r in rows if level(r.interior)], signs)
        if source == "S02":
            show("S02 outside GAL", [r for r in rows if r.region != "GAL"], signs)
        show(source + " nine", data[9], signs, details=args.rows)


if __name__ == "__main__":
    main()
