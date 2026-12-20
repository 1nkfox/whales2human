"""Check T-119's peak counts against the released bins, then replay its forecast."""

import argparse
import csv
import io
import math
import sys
import zipfile
from bisect import bisect_left
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from itertools import groupby, pairwise
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))  # Sibling in isolated mode.
import buzz_peaks as parent

EPS = 1e-6  # Seconds at a shared edge, e.g. btab rows 1253 and 1254.


@dataclass(frozen=True)
class Bin:
    row: int
    start: float
    width: float
    rate: float
    good: bool


@dataclass(frozen=True)
class Reading:
    peaks: int          # A rise and fall, complete half-seconds only.
    maximum: float      # Largest rate in a complete half-second.
    one_click: bool     # The published maximum comes from one click in 10 ms.


def rows(archive, table):
    with archive.open(f"IsojunnoMiller_2018_{table}.csv") as f:
        yield from enumerate(csv.DictReader(io.TextIOWrapper(f, newline="")), 2)


def near(a, b):
    return abs(a - b) <= EPS


def exclude(row, bins, uses):
    if not bins:
        return "absent"
    if any(uses[b.row] > 1 for b in bins):
        return "ambiguous"
    start = float(row["sfromtot"])
    end = start + float(row["duration"]) + .01
    if (not near(bins[0].start, start) or not near(bins[-1].start + bins[-1].width, end)
            or any(not near(a.start + a.width, b.start) for a, b in pairwise(bins))):
        return "incomplete"
    if not 0 < bins[0].width <= .5 + EPS or any(not near(b.width, .5) for b in bins[1:]):
        return "width"
    if sum(near(b.width, .5) for b in bins) < 3:
        return "short"
    if (row["rMax"] == "NA" or row["repChange"] == "NA"
            or any(not math.isfinite(b.rate) or b.rate < 0 for b in bins)):
        return "missing"
    return None


def triples(x):
    return zip(x, x[1:], x[2:])


def peaks(x):
    """A plateau counts once, only if lower values bracket the entire run."""
    levels = [a for a, _ in groupby(x)]
    return sum(a < b > c for a, b, c in triples(levels))


def falls(x):
    """First decline after a rise OR tie. A step down can count even without a rise."""
    return sum(a <= b > c for a, b, c in triples(x))


def measure(row, bins, stats):
    z = [b.rate for b in bins]
    x = [b.rate for b in bins if near(b.width, .5)]
    count, rate = int(row["repChange"]), float(row["rMax"])
    top, interior = max(x), peaks(x)
    # Any extra fall either starts on the first level or follows a level
    # reached by a decline. Only the latter has a higher full bin on its left.
    runs = [(level, len(list(group))) for level, group in groupby(x)]
    step = sum(a > b > c and length > 1 for (a, _), (b, length), (c, _) in triples(runs))
    edge = (len(runs) > 1 and runs[0][0] > runs[1][0]
            and (runs[0][1] > 1 or (len(z) > len(x) and z[0] <= x[0])))
    if falls(z) != interior + edge + step:
        raise ValueError(f"Unaccounted peak at {row['']}")
    one = rate > top and near(bins[0].width, .01) and near(z[0], rate) and near(rate*.01, 1)
    clean = all(b.good for b in bins)
    stats.update(
        reported=count, peaks=interior, edge=edge, steps=step, with_steps=step > 0,
        all_good=clean, good_steps=clean and step > 0, good_agree=clean and count == interior,
        agree=count == interior, higher=count > interior, bound=count > (len(z)+1)//2,
        strict=count == sum(a < b > c for a, b, c in triples(x)),
        endpoints=count == peaks([-1, *x, -1]), partial=count == peaks(z),
        falls=count == falls(z), full_falls=count == falls(x),
        rises=count == falls(z[::-1]), full_rises=count == falls(x[::-1]),
        no_rise=count > 0 and all(a >= b for a, b in pairwise(z)),
        same_max=near(rate, top), above=rate > top, below=rate < top,
        from_partial=rate > top and near(rate, z[0]), one_click=one,
        fine_one=one and row["filtBool1"] == "TRUE",
        good_above=any(b.good and b.rate > rate + 1e-6 for b in bins),
        all_bad_lower=rate < top and not any(b.good for b in bins),
        bins_used=len(bins), clicks=sum(round(b.width*b.rate) for b in bins))
    return Reading(interior, top, one)


def audit(path, details):
    # parent.read checked the release digest. Read only the two CSVs.
    streams, events = defaultdict(list), defaultdict(list)
    skipped = 0
    with zipfile.ZipFile(path) as archive:
        for i, r in rows(archive, "ltab"):
            rate = math.nan if r["clickrate"] == "NA" else float(r["clickrate"])
            streams[r["ind"]].append(Bin(i, float(r["sfromtot"]), float(r["duration"]),
                                         rate, r["filtBool1"] == "TRUE"))
        for i, r in rows(archive, "btab"):
            if r["ind"] == "NA":
                if any(value != "NA" for key, value in r.items() if key):
                    raise ValueError(f"Unidentified buzz at {i}")
                skipped += 1
            else:
                events[r["ind"]].append((i, r))
    print("btab empty rows", skipped)
    if streams.keys() != events.keys():
        raise ValueError("Different tag inventories")
    readings = {}
    totals = defaultdict(Counter)
    for tag in sorted(events):
        paired = tag in parent.CORRECTION
        bins = sorted(streams[tag], key=lambda b: b.start)
        times = [b.start for b in bins]
        links, uses = [], Counter()
        for i, row in sorted(events[tag], key=lambda pair: float(pair[1]["sfromtot"])):
            start = float(row["sfromtot"])
            # Assign by start in [start,end). The extra 10 ms is for coverage only.
            end = start + float(row["duration"])
            series = bins[bisect_left(times, start-EPS):bisect_left(times, end-EPS)]
            links.append((i, row, series))
            uses.update(b.row for b in series)
        stats = Counter(tags=1, buzzes=len(links), bins=len(bins),
                        unused=len(bins)-len(uses), reused=sum(n > 1 for n in uses.values()))
        shifted = []
        for i, row, series in links:
            key = row[""]
            reason = exclude(row, series, uses)
            if reason:
                stats[reason] += 1
                if details:
                    print("omit", i, key, reason, *[b.row for b in series if uses[b.row] > 1])
                continue
            z = [b.rate for b in series]
            reported = int(row["repChange"])
            stats["checked"] += 1
            if falls(z) != reported:
                print("formula exception", i, key, reported, falls(z))
            if not paired:
                stats["falls"] += falls(z) == reported
                continue
            if any(not near(b.width*b.rate, round(b.width*b.rate)) for b in series):
                raise ValueError(f"Nonintegral detection count at {i}")
            m = readings[key] = measure(row, series, stats)
            shifted.append((reported, falls(z), float(row["rMax"]), m.maximum))
            if details:
                print("check", i, key, series[0].row, series[-1].row, reported, m.peaks,
                      falls(z), f"{float(row['rMax']):.4f}", m.maximum, int(m.one_click))
        for a, b in zip(shifted, shifted[1:] + shifted[:1]):
            stats["decoy_count"] += a[0] == b[1]
            stats["decoy_max"] += near(a[2], b[3])
        if paired:
            print(tag, dict(stats))
        totals["paired" if paired else "other"].update(stats)
    for label, stats in totals.items():
        print(label, dict(stats))
    return readings


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--details", action="store_true", help="List checks, exclusions and case errors")
    parser.add_argument("--audit-only", action="store_true", help="Stop before forecasting")
    args = parser.parse_args()
    records = parent.read(args.archive, test=True)
    readings = audit(args.archive, args.details)
