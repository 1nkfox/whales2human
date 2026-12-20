"""T01. Does a non-wearer's fast five-click opening predict the wearer's departure?

W02 (experiments/dive.py) showed the caller's fast opening predicts the CALLER's
own departure. T01 asks whether the same acoustic feature predicts a DIFFERENT
whale's next move. This script uses the within-tag design: the tagged whale's own
pressure trace records its movement, while nearby non-wearer voices (Whale != 1)
are recorded on the same tag. No cross-tag clock alignment is needed.

Endpoint (pre-registered in t01-listener-plan.md): the wearer DEPARTS if, within
60 s of the non-wearer's fifth click, its depth exceeds 30 m. The recipient must
be near the surface (<= 10 m) at the cue. Rival: the recipient's own prior
descent speed.

Usage:
    python t01-listener.py --dialogues <sperm-whale-dialogues.csv> --tags <S06 dir>
"""
import argparse
import csv
import hashlib
from collections import Counter, defaultdict
from itertools import product
from math import comb, floor
from pathlib import Path
from statistics import mean

import numpy as np
from scipy.io import loadmat
from scipy.ndimage import median_filter

HERE = Path(__file__).resolve().parent

# Tag -> recording year, from the shared-date list (closing.py DATES / W02).
TAG_YEAR = {
    "sw106a": 14, "sw106b": 14, "sw114b": 14, "sw119a": 14, "sw119b": 14,
    "sw061b": 15, "sw078a": 15, "sw078b": 15, "sw078c": 15,
    "sw085a": 15, "sw090a": 15, "sw090b": 15,
}
# Tag -> recording date, for the whole-date sign-flip check.
TAG_DATE = {
    "sw106a": "2014-04-16", "sw106b": "2014-04-16",
    "sw114b": "2014-04-24",
    "sw119a": "2014-04-29", "sw119b": "2014-04-29",
    "sw061b": "2015-03-02",
    "sw078a": "2015-03-19", "sw078b": "2015-03-19", "sw078c": "2015-03-19",
    "sw085a": "2015-03-26",
    "sw090a": "2015-03-31", "sw090b": "2015-03-31",
}
# Suspected tag release times in file seconds (W02 flags dict). Stop 30 s before.
FLAGS = {"sw061b": 26830, "sw078a": 35600, "sw085a": 34260, "sw090b": 32485,
         "sw106a": 30655, "sw106b": 32175, "sw114b": 23390,
         "sw119a": 33470, "sw119b": 31620}

HORIZON_60S = 600        # samples (10 Hz) for the 60 s departure window
CROSS_30M = 30.0         # metres
NEAR_SURFACE = 10.0      # metres; recipient must be at or above this at the cue
AWAY_HORIZON = 12000      # samples (20 min) for the W02-style sensitivity check
AWAY_RUN = 50             # consecutive <=10 m samples that count as a surface visit


def grouped(items, key):
    groups = defaultdict(list)
    for row in items:
        groups[row[key]].append(row)
    return groups


def load_depth(tag, tags_dir):
    """Return the W02 depth trace for one tag, or None if no file."""
    import numpy as np
    from scipy.io import loadmat
    from scipy.ndimage import median_filter

    year = TAG_YEAR[tag]
    path = tags_dir / f"sw{year}_{tag[2:]}prh10.mat"
    if not path.exists():
        return None
    data = loadmat(path, squeeze_me=True, variable_names=["p", "fs"])
    if data["fs"] != 10:
        raise ValueError(f"{tag}: expected 10 Hz pressure")
    raw = np.asarray(data["p"], dtype=float)
    if tag in FLAGS:
        raw = raw[:10 * (FLAGS[tag] - 30)]
    if raw.ndim != 1 or not np.isfinite(raw).all():
        raise ValueError(f"{tag}: invalid pressure data")
    raw[0] = raw[1]
    depth = np.roll(median_filter(raw, 5, mode="nearest"), 2)
    depth[:4] = np.nan
    return depth


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dialogues", type=Path, required=True)
    parser.add_argument("--tags", type=Path, required=True)
    args = parser.parse_args()

    if hashlib.sha256(args.dialogues.read_bytes()).hexdigest() != (
        "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
    ):
        raise ValueError("This reproduction uses row numbers from the release in SOURCES.md")

    with args.dialogues.open(encoding="utf-8-sig", newline="") as stream:
        calls = list(csv.DictReader(stream))

    # Group non-wearer calls by tag. A non-wearer call is any call whose Whale
    # field is not "1" (the tagged whale itself) and has at least five clicks.
    by_tag = defaultdict(list)
    for row in calls:
        tag = row["REC"][:6]
        if tag not in TAG_YEAR:
            continue                      # no movement record for this tag
        if row["Whale"] == "1":
            continue                      # the wearer's own voice
        if int(row["nClicks"]) < 5:
            continue                      # need five clicks to define the opening
        by_tag[tag].append(row)

    depths = {tag: load_depth(tag, args.tags) for tag in by_tag}

    events = []
    for tag, rows in by_tag.items():
        depth = depths[tag]
        if depth is None:
            continue
        for row in rows:
            t = float(row["TsTo"])
            span = sum(float(row[f"ICI{k}"]) for k in range(1, 5))
            fifth = floor(10 * (t + span))
            fast = span < 0.5

            # Recipient must be near the surface at the cue and not already
            # departing (already below 30 m). Abstain otherwise.
            if fifth < 5 or fifth + HORIZON_60S >= len(depth):
                continue                              # insufficient coverage
            if not (depth[fifth] <= NEAR_SURFACE):
                continue                              # recipient not at surface

            # Departure: depth exceeds 30 m anywhere within the 60 s window.
            departed = bool(np.nanmax(depth[fifth:fifth + HORIZON_60S]) > CROSS_30M)

            # Rival: recipient's own prior descent speed over the 5 s before the cue.
            lo = max(0, round((t - 6) * 10))
            hi = round((t - 1) * 10)
            speed = (depth[hi] - depth[lo]) / 5 if hi > lo else 0.0
            descending = speed >= 0.9

            # W02-style sensitivity endpoint: no 50-consecutive <=10 m visit in
            # the following 20 min (only computed when coverage allows).
            away = None
            if fifth + AWAY_HORIZON + AWAY_RUN <= len(depth):
                near = depth[fifth:fifth + AWAY_HORIZON] <= NEAR_SURFACE
                visits = sum(1 for i in range(AWAY_HORIZON - AWAY_RUN + 1)
                             if near[i:i + AWAY_RUN].all())
                away = visits == 0

            events.append({
                "tag": tag, "date": TAG_DATE[tag], "row": row["REC"],
                "whale": row["Whale"], "fast": int(fast),
                "departed": int(departed), "descending": int(descending),
                "away": away, "speed": round(speed, 3),
            })

    # Write the event table for review (per-call, per AGENTS.md unit rule).
    out = HERE / "t01-listener-events.csv"
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "tag", "date", "row", "whale", "fast", "departed",
            "descending", "away", "speed"])
        writer.writeheader()
        writer.writerows(events)

    # ---- Report ----
    n = len(events)
    print(f"T01 within-tag listener test")
    print(f"Eligible non-wearer calls: {n} on "
          f"{len(grouped(events, 'date'))} dates from {len(grouped(events, 'tag'))} tags")

    for flag, label in ((1, "fast"), (0, "slower")):
        subset = [e for e in events if e["fast"] == flag]
        dep = sum(e["departed"] for e in subset)
        print(f"  {label}: {dep}/{len(subset)} recipient departs within 60 s crossing 30 m")

    # Within-tag hypergeometric null (same as W02 report).
    distribution = Counter({0: 1})
    by_date = defaultdict(float)
    for group in grouped(events, "tag").values():
        gn = len(group)
        fast = sum(e["fast"] for e in group)
        dep = sum(e["departed"] for e in group)
        ways = Counter()
        for both in range(max(0, dep + fast - gn), min(fast, dep) + 1):
            score = gn - fast - dep + 2 * both
            ways[score] = comb(dep, both) * comb(gn - dep, fast - both)
        updated = Counter()
        for a, x in distribution.items():
            for b, y in ways.items():
                updated[a + b] += x * y
        distribution = updated
        observed = sum(e["fast"] == e["departed"] for e in group)
        by_date[group[0]["date"]] += observed - sum(k * v for k, v in ways.items()) / ways.total()

    total = distribution.total()
    expected = sum(k * v for k, v in distribution.items()) / total
    sound = sum(e["fast"] == e["departed"] for e in events)
    movement = sum(e["descending"] == e["departed"] for e in events)
    different = [e for e in events if e["fast"] != e["descending"]]
    better = sum(e["fast"] == e["departed"] for e in different)
    print(f"Correct: sound {sound}, prior motion {movement}, "
          f"within-tag expectation {expected:.2f}")
    print(f"Disagreements: {len(different)}, sound wins {better}, "
          f"motion wins {len(different) - better}")
    print(f"Assignments reaching {sound}: "
          f"{sum(v for k, v in distribution.items() if k >= sound)}/{total}")

    dates = grouped(events, "date")
    gain = [s / len(dates[d]) for d, s in by_date.items() if abs(s) > 1e-9]
    if gain:
        flipped = [mean(s * g for s, g in zip(signs, gain))
                   for signs in product([-1, 1], repeat=len(gain))]
        print(f"Whole-date sign flips as favorable: "
              f"{sum(v >= mean(gain) - 1e-9 for v in flipped)}/{len(flipped)}")

    # W02-style 20-minute sensitivity endpoint (labelled; different horizon).
    away_events = [e for e in events if e["away"] is not None]
    if away_events:
        print(f"[sensitivity, 20-min away endpoint] n={len(away_events)}")
        for flag, label in ((1, "fast"), (0, "slower")):
            subset = [e for e in away_events if e["fast"] == flag]
            if subset:
                dep = sum(e["away"] for e in subset)
                print(f"  {label}: {dep}/{len(subset)} away at least 20 min")


if __name__ == "__main__":
    main()