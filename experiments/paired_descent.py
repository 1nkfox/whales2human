"""T01. Pair two records of one opening, then test for a new descent.

Read paired-descent-plan.md first. All times are seconds on each tag's own
clock. Use --details for source locators, vetoes and every forecast error.
"""
import argparse
import csv
import hashlib
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import accumulate, combinations, product
from math import floor
from pathlib import Path
from statistics import mean

import numpy as np
from scipy.io import loadmat
from scipy.ndimage import median_filter

DATES = ("106ab", "114ab", "119ab", "061b", "078abc", "085a", "090ab")
STOP = {"119a": 33470, "119b": 31620, "078a": 35600, "090b": 32485}
HASHES = {name: sha for sha, name in (line.split() for line in
          Path(__file__).with_name("inputs.sha256").read_text().splitlines())}


def checked(root, name):
    path = root / name
    if hashlib.sha256(path.read_bytes()).hexdigest() != HASHES[name]:
        raise ValueError(f"Unexpected version of {name}")
    return path


@dataclass(frozen=True)
class Opening:
    row: int
    tag: str
    wearer: bool
    gaps: tuple
    times: tuple

    @property
    def fast(self):
        return sum(self.gaps) < .5


def read_calls(root):
    calls, clicks = defaultdict(list), defaultdict(list)
    tags = {d[:3] + s for d in DATES for s in d[3:]}
    with checked(root, "S01/sperm-whale-dialogues.csv").open(newline="") as stream:
        for i, r in enumerate(csv.DictReader(stream), 2):
            tag = r["REC"][2:6]
            if tag not in tags:
                continue
            gaps = tuple(float(r[f"ICI{k}"]) for k in range(1, int(r["nClicks"])))
            ts = tuple(accumulate(gaps, initial=float(r["TsTo"])))
            clicks[tag].extend((t, i) for t in ts)
            if len(gaps) >= 4 and min(gaps[:4]) > 0:
                calls[tag].append(Opening(i, tag, r["Whale"] == "1", gaps[:4], ts[:5]))
    print("Development tags, clicks, openings:", len(clicks), sum(map(len, clicks.values())),
          sum(map(len, calls.values())))
    ambiguous = {c.row for tag in calls for c in calls[tag]
                 if any(i != c.row and abs(u-t) < .002 for t in c.times for u, i in clicks[tag])}
    return calls, ambiguous


def link(calls, ambiguous, tol):
    linked, extras, counts = [], [], Counter()
    for day in DATES:
        for l, r in combinations(day[3:], 2):
            a, b = day[:3]+l, day[:3]+r
            offsets = defaultdict(list)
            for x, y in product(calls[a], calls[b]):
                if max(abs(i-j) for i, j in zip(x.gaps, y.gaps)) < tol:
                    offsets[round(y.times[0]-x.times[0])].append((x, y))
            modes = sorted(offsets, key=lambda k: -len(offsets[k]))
            if not modes or len(offsets[modes[0]]) < 5 or (
                    len(modes) > 1 and len(offsets[modes[0]]) == len(offsets[modes[1]])):
                print(a, b, "no anchor, candidates", sum(map(len, offsets.values())))
                continue
            k = modes[0]
            print(a, b, "offset", k, "links", len(offsets[k]),
                  "off bin", sum(map(len, offsets.values())) - len(offsets[k]),
                  "20 decoys", sum(len(offsets[k+j]) for j in range(-10, 11) if j))
            linked.extend(offsets[k])
    multiplicity = Counter(c.row for pair in linked for c in pair)
    for x, y in linked:
        if max(multiplicity[x.row], multiplicity[y.row]) > 1:
            counts["multiple"] += 1
        elif x.wearer == y.wearer:
            counts["both" if x.wearer else "neither"] += 1
        elif x.fast != y.fast:
            counts["tempo conflict"] += 1
        elif x.row in ambiguous or y.row in ambiguous:
            counts["competing mark"] += 1
        else:
            counts["directed"] += 1
            extras.append((x, y) if x.wearer else (y, x))
    print("Link dispositions", dict(counts))
    return sorted(extras, key=lambda p: (p[1].tag, p[1].times[0], p[1].row))


def movement(root, tag):
    year = "14" if tag.startswith("1") else "15"
    path = checked(root, f"S06/sw{year}_{tag}prh10.mat")
    m = loadmat(path, squeeze_me=True, variable_names=["fs", "p", "pitch"])
    end = (STOP[tag]-30)*10 if tag in STOP else len(m["p"])
    p, pitch = m["p"][:end].copy(), np.degrees(m["pitch"][:end])
    if m["fs"] != 10 or p.shape != pitch.shape or p.ndim != 1:
        raise ValueError(f"Check sample rate and shape on {tag}")
    p[0] = p[1]
    depth = np.roll(median_filter(p, 5), 2)
    depth[:4] = np.nan
    speed = np.full_like(depth, np.nan)
    speed[50:] = (depth[50:] - depth[:-50]) / 5
    return np.array([depth, speed, pitch])


def screen(c, data, listener):
    first, fifth = (floor(c.times[k]*10) for k in (0, 4))
    end = fifth + (350 if listener else 0)
    if first < 104 or end >= data.shape[1] or not np.isfinite(data[:, first-100:end+1]).all():
        return None
    depth, speed, pitch = data
    prior = tuple(data[:, first])
    if not listener:
        return prior
    shallow = depth[first:fifth+1].max() <= 10
    veto = (speed[first-50:fifth+1] >= .9) | (pitch[first-50:fifth+1] <= -10)
    moving = "prior" if veto[:51].any() else "during" if veto.any() else "clear"
    # Starts at samples 1 through 300, each requiring 50 successive samples.
    success = np.convolve((speed[fifth+1:fifth+350] >= .9).astype(int),
                          np.ones(50, dtype=int), "valid").max() == 50
    return prior, shallow, moving, bool(success)


@dataclass(frozen=True)
class Trial:
    caller: Opening
    listener: Opening
    features: tuple
    start: bool

    @property
    def ids(self):
        return self.caller.row, self.listener.row


def select(links, traces, details):
    selected, broad = [], []
    last = defaultdict(lambda: -float("inf"))
    ledger = Counter()
    for x, y in links:
        prior = screen(x, traces[x.tag], False)
        result = screen(y, traces[y.tag], True)
        if prior is None or result is None:
            ledger["coverage", y.fast] += 1
            continue
        history, shallow, motion, start = result
        trial = Trial(x, y, prior+history, start)
        broad.append(trial)
        status = "deep" if not shallow else motion
        if status == "clear":
            if y.times[4]-last[y.tag] <= 35:
                status = "overlap"
            else:
                last[y.tag] = y.times[4]
                selected.append(trial)
        ledger[status, y.fast] += 1
        if details:
            print(x.tag, y.tag, *trial.ids, "fast" if y.fast else "slow", status,
                  motion, "start" if start else "no-start",
                  *(f"{v:.2f}" for v in trial.features))
    print("Selection (status, fast)", dict(ledger))
    for label, rows in [("All covered", broad), ("Forecast", selected)]:
        for day in sorted({p.listener.tag[:3] for p in broad}) + ["total"]:
            scores = []
            for fast in [True, False]:
                group = [p for p in rows if p.listener.fast == fast and
                         (day == "total" or p.listener.tag[:3] == day)]
                scores.append(f"{sum(p.start for p in group)}/{len(group)}")
            print(label, day, "fast, slow", *scores)
    return selected


def match(trials):
    possible, used, dates = [], set(), defaultdict(list)
    for f, s in product(trials, repeat=2):
        if not f.listener.fast or s.listener.fast:
            continue
        if (f.caller.tag, f.listener.tag) != (s.caller.tag, s.listener.tag):
            continue
        if abs(f.listener.times[4] - s.listener.times[4]) > 900:
            continue
        d = [abs(a-b)/lim for a, b, lim in zip(f.features, s.features, (10,.4,10,3,.4,10))]
        if max(d) <= 1:
            possible.append((sum(d), f.ids, s.ids, f, s))
    for _, _, _, f, s in sorted(possible):
        if f.ids in used or s.ids in used:
            continue
        used.update((f.ids, s.ids))
        dates[f.listener.tag[:3]].append(int(f.start)-int(s.start))
        print("Matched", f.ids, s.ids, f.start, s.start)
    print("Matched pairs", len(used)//2, "dates", len(dates))
    if dates:
        effects = {k: mean(v) for k, v in dates.items()}
        flips = [mean(s*x for s, x in zip(signs, effects.values()))
                 for signs in product([-1, 1], repeat=len(dates))]
        gain = mean(effects.values())
        print("By date", effects, "gain", gain, "sign tail", mean(x >= gain for x in flips))
        if len(dates) > 1:
            largest = max(dates, key=lambda k: len(dates[k]))
            print("Without", largest, mean(v for k, v in effects.items() if k != largest))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    calls, ambiguous = read_calls(args.inputs)
    traces = {}
    for tol in (.002, .001):
        print("Gap tolerance", tol)
        links = link(calls, ambiguous, tol)
        for tag in sorted({c.tag for pair in links for c in pair}):
            if tag not in traces:
                traces[tag] = movement(args.inputs, tag)
        match(select(links, traces, args.details))
