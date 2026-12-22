"""T-1553. Forecast a change in vertical speed on a second tag. See plan.md."""
import argparse
import csv
import hashlib
import io
import math
import zipfile
from bisect import bisect_left
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import pairwise
from pathlib import Path
from statistics import mean

import numpy as np


DIGEST = "2b11e1a81e552916a49a3a494ad588dddaa992a8d728b25bd2f1cdc9897b7be5"
# Seconds from midnight, including the next morning. See #119 and #236.
ORIGINS = {"sw05_199a": 39947, "sw05_199b": 45795, "sw05_199c": 53832,
           "sw17_182a": 60953, "sw17_182b": 62236,
           "sw17_186a": 61431, "sw17_186b": 83338}
WINDOWS = {"199": (53832, 94395), "182": (62236, 108052), "186": (83333, 128792)}


@dataclass(frozen=True)
class Bin:
    start: int
    depth: float
    rate: float
    fine: bool


@dataclass(frozen=True)
class Mark:
    key: str
    tag: str
    start: int
    end: int
    bins: tuple


def number(value):
    return math.nan if value in ("", "NA") else float(value)


def read(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Expected the original S101B Data Sheet 1 ZIP")

    def rows(table):
        with archive.open(f"IsojunnoMiller_2018_{table}.csv") as stream:
            for row in csv.DictReader(io.TextIOWrapper(stream, newline="")):
                tag = row["ind"]
                if tag in ORIGINS:
                    start = 1000 * ORIGINS[tag] + round(1000 * float(row["sfromtot"]))
                    yield tag, start, round(1000 * float(row["duration"])), row

    bins = defaultdict(dict)
    groups = defaultdict(list)
    with zipfile.ZipFile(path) as archive:
        for tag, start, width, row in rows("ltab"):
            if width == 500:
                if start in bins[tag]:
                    raise ValueError(f"Duplicate full bin on {tag} at {start}")
                bins[tag][start] = Bin(start, number(row["depth"]), number(row["clickrate"]),
                                       row["filtBool1"] == "TRUE")
        times = {tag: sorted(series) for tag, series in bins.items()}
        for tag, start, width, row in rows("btab"):
            index = bisect_left(times[tag], start)
            prefix = []
            for offset, time in enumerate(times[tag][index:index + 9]):
                if time + 500 > start + width or time >= start + 500 * (offset + 1):
                    break
                if offset and time != prefix[-1].start + 500:
                    break
                prefix.append(bins[tag][time])
            groups[tag[5:8]].append(Mark(row[""], tag, start, start + width, tuple(prefix)))
    for marks in groups.values():
        marks.sort(key=lambda mark: (mark.start, mark.key))
        for tag in {mark.tag for mark in marks}:
            if any(first.end > second.start for first, second in pairwise(
                    mark for mark in marks if mark.tag == tag)):
                raise ValueError(f"Overlapping marks on {tag}")
    return groups


def roughness(rates):
    center = mean(rates)
    spread = sum((rate - center)**2 for rate in rates)
    if not spread:
        return 0.0
    return sum((right - left)**2 for left, right in pairwise(rates)) / (2 * spread)


def usable(bins, count):
    return len(bins) >= count and all(
        math.isfinite(item.depth) and math.isfinite(item.rate) and item.rate >= 0
        for item in bins[:count])


@dataclass(frozen=True)
class Decision:
    sender: str
    recipient: str
    own: tuple
    context: tuple
    cue: float
    fine: bool
    lead: float


def decide(marks, recipient, history, window, shift):
    """Use B's onset and completed prefix. Shift only the other tags, in ms."""
    lower, upper = window
    if not lower <= recipient.start <= upper:
        return "outside"
    if not usable(history, 5) or history[4].start + 500 > upper:
        return "short_B"
    candidates = [mark for mark in marks if mark.tag != recipient.tag
                  and lower <= mark.start + shift
                  and 90000 <= recipient.start - mark.start - shift <= 600000]
    if not candidates:
        return "no_A"
    sender = candidates[-1]
    if len(candidates) > 1 and candidates[-2].start == sender.start:
        return "tie"
    if not usable(sender.bins, 8):
        return "short_A"

    earlier = sender.bins[:8]
    first_speed = history[2].depth - history[0].depth
    last_speed = history[4].depth - history[2].depth
    rates = [item.rate for item in history[:5]]
    own = (history[4].depth, first_speed, last_speed, abs(last_speed - first_speed),
           abs(first_speed + last_speed), *rates, roughness(rates))
    other_rates = [item.rate for item in earlier]
    context = ((recipient.start - sender.start - shift) / 1000, earlier[-1].depth,
               (earlier[-1].depth - earlier[0].depth) / 3.5,
               abs(earlier[-1].depth - history[4].depth), *sorted(other_rates))
    return Decision(sender.key, recipient.key, own, context, roughness(other_rates),
                    all(item.fine for item in earlier + history[:5]),
                    (recipient.start - earlier[-1].start - 500 - shift) / 1000)


def select(marks, group, shift, details):
    window = tuple(time * 1000 for time in WINDOWS[group])
    counts = Counter()
    cases = []
    for recipient in marks:
        history = recipient.bins[:5]
        decision = decide(marks, recipient, history, window, shift)
        if isinstance(decision, str):
            counts[decision] += 1
            if details:
                print("skip", recipient.key, decision)
            continue
        if decision != decide(marks, recipient, recipient.bins, window, shift):
            raise ValueError("Later B bins changed decision")
        side = "high" if decision.cue >= 1 else "low"
        counts["issued_" + side] += 1
        future = recipient.bins[5:9]
        if (len(future) != 4 or future[-1].start + 500 > window[1]
                or not all(math.isfinite(item.depth) for item in future)):
            counts["lost_" + side] += 1
            if details:
                print("lost", recipient.key, decision.sender, side)
            continue
        change = abs(future[-1].depth - 2 * history[-1].depth + history[0].depth) / 2
        cases.append((decision, change))
    print("selection", shift, group, "marks", len(marks), dict(counts), "scored", len(cases))
    return cases


def ridge(training, test, include_context):
    def features(cases):
        return np.array([case.own + (case.context if include_context else ())
                         for case, _ in cases])

    matrix = features(training)
    center, scale = matrix.mean(axis=0), matrix.std(axis=0)
    varying = np.ptp(matrix, axis=0) > 0

    def standardized(values):
        return (values - center)[:, varying] / scale[varying]

    design = standardized(matrix)
    targets = np.array([target for _, target in training])
    slopes = np.linalg.solve(design.T @ design + 20 * np.eye(design.shape[1]),
                             design.T @ (targets - targets.mean()))
    return np.maximum(0, targets.mean() + standardized(features(test)) @ slopes)


def forecasts(training, test, marks, details):
    own = ridge(training, test, False)
    context = ridge(training, test, True)
    center = mean(case.cue for case, _ in training)
    lookup = {mark.key: mark for mark in marks}
    # Across nonzero cyclic shifts each other distinct cue appears once.
    cues = defaultdict(dict)
    for case, _ in test:
        cues[lookup[case.sender].tag][case.sender] = case.cue
    results = []
    if details:
        print("B A target own context adjusted Q context_SE adjusted_SE lead_s fine")
    for (case, target), baseline, reference in zip(test, own, context, strict=True):
        sender = lookup[case.sender]
        direction = reference * (case.cue - center)
        adjusted = reference + 0.25 * direction
        alternatives = [cue for key, cue in cues[sender.tag].items() if key != sender.key]
        rotated = mean((reference * (1 + 0.25 * (cue - center)) - target)**2
                       for cue in (alternatives or [case.cue]))
        errors = [(value - target)**2 for value in (0, case.own[3], baseline, reference, adjusted)]
        # Gain for coefficient k is k * linear - k**2 * quadratic.
        linear = 2 * (target - reference) * direction
        results.append((case, [*errors, rotated, linear, direction**2]))
        if details:
            print(case.recipient, case.sender, *(f"{value:.12f}" for value in
                  (target, baseline, reference, adjusted, case.cue, *errors[3:], case.lead)),
                  int(case.fine))
    return results


def average(results):
    by_tag = defaultdict(list)
    for case, values in results:
        by_tag[case.recipient.rsplit("_", 1)[0]].append(values)
    return np.mean([np.mean(rows, axis=0) for rows in by_tag.values()], axis=0)


def report(label, values):
    linear, quadratic = values[-2:]
    best = np.clip(linear / (2 * quadratic), 0, 0.5) if quadratic else 0
    print(label, *(f"{value:.9f}" for value in values[:6]),
          "gain_pct", round(100 * (1 - values[4] / values[3]), 4),
          "best_k", round(best, 6), "max_gain_pct",
          round(100 * best * (linear - best * quadratic) / values[3], 4))


def audit(results, marks):
    distinct = {case.sender for case, _ in results}
    gains = []
    for key in distinct:
        losses = average([row for row in results if row[0].sender != key])
        gains.append(losses[3] - losses[4])
    print("unique_A", len(distinct), "drop_A_gain", min(gains), max(gains))
    for tag in sorted({mark.tag for mark in marks}):
        subset = [row for row in results if row[0].recipient.startswith(tag)]
        if subset:
            report(tag, average(subset))
            print("cases", len(subset), "wins", sum(row[1][4] < row[1][3] for row in subset),
                  "ties", sum(row[1][4] == row[1][3] for row in subset))
    first = {}
    for row in results:
        first.setdefault(row[0].sender, row)
    report("first_use", average(first.values()))
    for label, subset in [("fine", [row for row in results if row[0].fine]),
                          ("low", [row for row in results if row[0].cue < 1]),
                          ("high", [row for row in results if row[0].cue >= 1])]:
        if subset:
            print(label, len(subset), "mean_prior", mean(case.own[3] for case, _ in subset))
            report(label, average(subset))
    print("min_lead", min(case.lead for case, _ in results),
          "cross_tag_onsets_within_1s", sum(
              left.tag != right.tag and abs(left.start - right.start) <= 1000
              for index, left in enumerate(marks) for right in marks[:index]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--rows", action="store_true")
    options = parser.parse_args()
    groups = read(options.archive)
    nominal = {}
    for shift in (0, -15000, 15000):
        details = options.rows and not shift
        samples = {group: select(groups[group], group, shift, details) for group in WINDOWS}
        scores = {}
        print("group zero repeat own context adjusted rotated")
        for group, test in samples.items():
            training = [row for other, rows in samples.items() if group != other for row in rows]
            results = forecasts(training, test, groups[group], details)
            scores[group] = average(results)
            report(group, scores[group])
            keys = {(case.recipient, case.sender) for case, _ in test}
            if not shift:
                nominal[group] = keys
                audit(results, groups[group])
            else:
                print("removed_pairs", len(nominal[group] - keys), "added_pairs", len(keys - nominal[group]))
        report("all", np.mean(list(scores.values()), axis=0))
        for omitted in scores:
            report("omit_" + omitted, np.mean([score for group, score in scores.items()
                                               if group != omitted], axis=0))


if __name__ == "__main__":
    main()
