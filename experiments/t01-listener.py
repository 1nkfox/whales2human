"""T01. Does a non-wearer's fast five-click opening predict the wearer's departure?

W02 (experiments/dive.py) showed the caller's fast opening predicts the CALLER's
own departure. T01 asks whether the same acoustic feature predicts a DIFFERENT
whale's next move. This script uses the within-tag design: the tagged whale's own
pressure trace records its movement, while nearby non-wearer voices (Whale != 1)
are recorded on the same tag. No cross-tag clock alignment is needed.

Endpoint (pre-registered in t01-listener-plan.md): the wearer DEPARTS if, within
60 s of the non-wearer's fifth click, its depth exceeds 30 m. The recipient must
be near the surface (<= 10 m) at the cue.

Revision after review of PR #172 (the pre-registered plan is preserved):
- Overlap screen: abstain when the cue's fifth click falls inside another call's
  [TsTo, TsTo + Duration] on the same REC — the plan's "the cue overlaps another
  call". The fifth-click time is used, per the maintainer's check.
- Prior motion is anchored at the fifth click (the cue), as the plan states. The
  onset anchor used by W02 is reported as a labelled sensitivity.
- Source rows are located by CSV line number (header = line 1), as in dive.py.
- The 60 s and 20-minute coverage counts are reported separately.
- Shared encounters (same tag, same nClicks, first clicks within 2 ms) are
  grouped, keeping the first view (the W01 rule).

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
DUP_TOL = 0.002           # seconds; the W01 same-encounter tolerance (2 ms)


def grouped(items, key):
    groups = defaultdict(list)
    for row in items:
        groups[row[key]].append(row)
    return groups


def load_depth(tag, tags_dir):
    """Return the W02 depth trace for one tag, or None if no file."""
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


def hypergeometric_null(events):
    """Within-tag shuffle of fast labels, exactly as W02 report(). Returns the
    expected correct count, per-date observed-minus-expected gains, and the share
    of assignments reaching the observed sound score."""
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
        by_date[group[0]["date"]] += (
            observed - sum(k * v for k, v in ways.items()) / ways.total())
    total = distribution.total()
    expected = sum(k * v for k, v in distribution.items()) / total
    sound = sum(e["fast"] == e["departed"] for e in events)
    reach = sum(v for k, v in distribution.items() if k >= sound) / total
    return expected, by_date, reach


def score(events, anchor):
    """Sound and motion correctness, and the disagreement breakdown."""
    sound = sum(e["fast"] == e["departed"] for e in events)
    motion = sum(e[f"desc_{anchor}"] == e["departed"] for e in events)
    diff = [e for e in events if e["fast"] != e[f"desc_{anchor}"]]
    sound_wins = sum(e["fast"] == e["departed"] for e in diff)
    return sound, motion, len(diff), sound_wins


def sign_flips(by_date, events):
    dates = grouped(events, "date")
    gain = [s / len(dates[d]) for d, s in by_date.items() if abs(s) > 1e-9]
    if not gain:
        return None
    flipped = [mean(s * g for s, g in zip(signs, gain))
               for signs in product([-1, 1], repeat=len(gain))]
    return sum(v >= mean(gain) - 1e-9 for v in flipped), len(flipped)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dialogues", type=Path, required=True)
    parser.add_argument("--tags", type=Path, required=True)
    args = parser.parse_args()

    if hashlib.sha256(args.dialogues.read_bytes()).hexdigest() != (
        "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
    ):
        raise ValueError("This reproduction uses row numbers from the release in SOURCES.md")

    # dialogue_row is the CSV line number (header = line 1), as in dive.py.
    with args.dialogues.open(encoding="utf-8-sig", newline="") as stream:
        calls = [dict(row, dialogue_row=n)
                 for n, row in enumerate(csv.DictReader(stream), start=2)]

    by_rec = defaultdict(list)
    for row in calls:
        by_rec[row["REC"]].append(row)

    depths = {tag: load_depth(tag, args.tags) for tag in TAG_YEAR}

    events = []
    for row in calls:
        tag = row["REC"][:6]
        if tag not in TAG_YEAR:
            continue                      # no movement record for this tag
        if row["Whale"] == "1":
            continue                      # the wearer's own voice
        if int(row["nClicks"]) < 5:
            continue                      # need five clicks to define the opening
        depth = depths[tag]
        if depth is None:
            continue
        t = float(row["TsTo"])
        span = sum(float(row[f"ICI{k}"]) for k in range(1, 5))
        fifth_s = t + span
        fifth = floor(10 * fifth_s)
        fast = int(span < 0.5)

        # Eligibility: 60 s coverage and recipient near the surface at the cue.
        if fifth < 5 or fifth + HORIZON_60S >= len(depth):
            continue
        if not (depth[fifth] <= NEAR_SURFACE):
            continue

        departed = int(bool(np.nanmax(depth[fifth:fifth + HORIZON_60S]) > CROSS_30M))

        # Overlap screen: the cue's fifth click must not fall inside another call's
        # [TsTo, TsTo + Duration] on the same REC (the plan's abstain rule).
        overlap = 0
        for other in by_rec[row["REC"]]:
            if other["dialogue_row"] == row["dialogue_row"]:
                continue
            lo = float(other["TsTo"])
            hi = lo + float(other["Duration"])
            if lo <= fifth_s <= hi:
                overlap = 1
                break

        # Prior motion over the 5 s ending at the fifth click (pre-registered cue).
        lo = max(0, round((fifth_s - 6) * 10))
        hi = round((fifth_s - 1) * 10)
        speed_fifth = (depth[hi] - depth[lo]) / 5 if hi > lo else 0.0
        # Prior motion over the 5 s ending before the first click (W02 convention).
        lo2 = max(0, round((t - 6) * 10))
        hi2 = round((t - 1) * 10)
        speed_onset = (depth[hi2] - depth[lo2]) / 5 if hi2 > lo2 else 0.0

        # W02-style 20-minute sensitivity endpoint (labelled; different horizon).
        away = None
        if fifth + AWAY_HORIZON + AWAY_RUN <= len(depth):
            near = depth[fifth:fifth + AWAY_HORIZON] <= NEAR_SURFACE
            visits = sum(1 for i in range(AWAY_HORIZON - AWAY_RUN + 1)
                         if near[i:i + AWAY_RUN].all())
            away = int(visits == 0)

        events.append({
            "date": TAG_DATE[tag], "tag": tag,
            "dialogue_row": row["dialogue_row"], "rec": row["REC"],
            "whale": row["Whale"], "nClicks": int(row["nClicks"]), "t": t,
            "fast": fast, "overlap": overlap, "departed": departed,
            "desc_fifth": int(speed_fifth >= 0.9),
            "desc_onset": int(speed_onset >= 0.9),
            "away": away, "speed": round(speed_fifth, 3),
        })

    # Group shared encounters: same tag, same nClicks, first clicks within 2 ms.
    # Keep the first view (the W01 rule). Reported so the grouping is visible.
    kept, dropped = [], 0
    for tag, rows in grouped(events, "tag").items():
        kept_tag = []
        for e in sorted(rows, key=lambda e: e["t"]):
            if any(k["nClicks"] == e["nClicks"]
                   and abs(k["t"] - e["t"]) < DUP_TOL for k in kept_tag):
                dropped += 1
            else:
                kept_tag.append(e)
        kept.extend(kept_tag)

    # Write the event table for review (per-call, per AGENTS.md unit rule).
    out = HERE / "t01-listener-events.csv"
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "tag", "dialogue_row", "rec", "whale", "fast",
                         "overlap", "departed", "descending", "away", "speed"])
        for e in kept:
            writer.writerow([e["date"], e["tag"], e["dialogue_row"], e["rec"],
                             e["whale"], e["fast"], e["overlap"], e["departed"],
                             e["desc_fifth"], "" if e["away"] is None else e["away"],
                             e["speed"]])

    # ---- Report ----
    overlap_events = [e for e in kept if e["overlap"] == 1]
    primary = [e for e in kept if e["overlap"] == 0]

    print("T01 within-tag listener test (overlap-screened)")
    print(f"Eligible non-wearer calls before the overlap screen: {len(kept)} on "
          f"{len(grouped(kept, 'date'))} dates from {len(grouped(kept, 'tag'))} tags")
    print(f"Overlap screen (fifth click inside another same-REC call): "
          f"{len(overlap_events)} excluded "
          f"({sum(e['fast'] for e in overlap_events)} fast, "
          f"{sum(e['departed'] for e in overlap_events)} departures)")
    print(f"Shared encounters grouped (same tag/nClicks/<2 ms): {dropped} dropped")
    print(f"Eligible after screen: {len(primary)}")

    cov20 = sum(1 for e in primary if e["away"] is not None)
    print(f"Coverage: 60 s horizon {len(primary)}/{len(primary)}, "
          f"20-minute horizon {cov20}/{len(primary)}")

    for flag, label in ((1, "fast"), (0, "slower")):
        subset = [e for e in primary if e["fast"] == flag]
        dep = sum(e["departed"] for e in subset)
        print(f"  {label}: {dep}/{len(subset)} recipient departs within 60 s crossing 30 m")

    expected, by_date, reach = hypergeometric_null(primary)
    sound, motion, ndiff, swins = score(primary, "fifth")
    print(f"Correct: sound {sound}, prior motion (fifth-click anchor) {motion}, "
          f"within-tag expectation {expected:.2f}")
    print(f"Disagreements: {ndiff}, sound wins {swins}, motion wins {ndiff - swins}")
    print(f"Share of the within-tag null reaching {sound}: {reach:.6f}")
    flips = sign_flips(by_date, primary)
    if flips:
        print(f"Whole-date sign flips as favorable: {flips[0]}/{flips[1]}")

    sound2, motion2, ndiff2, swins2 = score(primary, "onset")
    print(f"[sensitivity, onset motion anchor (W02 convention)] "
          f"sound {sound2}, prior motion {motion2}, disagreements {ndiff2}, "
          f"motion wins {ndiff2 - swins2}")

    away_events = [e for e in primary if e["away"] is not None]
    if away_events:
        print(f"[sensitivity, 20-min away endpoint] n={len(away_events)}")
        for flag, label in ((1, "fast"), (0, "slower")):
            subset = [e for e in away_events if e["fast"] == flag]
            if subset:
                dep = sum(e["away"] for e in subset)
                print(f"  {label}: {dep}/{len(subset)} away at least 20 min")

    # Reproduction of the original pre-screen result, kept visible.
    print("[reproduction, no overlap screen - the originally reported score]")
    for flag, label in ((1, "fast"), (0, "slower")):
        subset = [e for e in kept if e["fast"] == flag]
        dep = sum(e["departed"] for e in subset)
        print(f"  {label}: {dep}/{len(subset)} recipient departs within 60 s crossing 30 m")
    expected0, _, _ = hypergeometric_null(kept)
    sound0, motion0, ndiff0, swins0 = score(kept, "onset")
    print(f"  sound {sound0}, prior motion {motion0}, within-tag expectation "
          f"{expected0:.2f}, disagreements {ndiff0}, motion wins {ndiff0 - swins0}")


if __name__ == "__main__":
    main()