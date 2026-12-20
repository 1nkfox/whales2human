"""Forecast ten seconds of pitch motion from another voice's opening.

See pitch-cycles-plan.md for the decision rule. No downloads. One primary
recorder per date. Additional annotations only flag possible source problems.
"""
import argparse
import csv
import hashlib
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from decimal import Decimal
from itertools import accumulate, product
from math import ceil, log2
from pathlib import Path

import numpy as np
from scipy.io import loadmat

HERE = Path(__file__).resolve().parent
TRAIN = ("106a", "114b", "119a", "061b", "078a", "085a", "090a")
TEST = "103a"
# W02 flags in file seconds, with a 30 s safety margin before suspected release.
RELEASE = {"106a": 30655, "114b": 23390, "119a": 33470, "061b": 26830,
           "078a": 35600, "085a": 34260}
HASHES = dict(line.split()[::-1] for line in (HERE / "inputs.sha256").read_text().splitlines())


def checked(folder, name):
    path = folder / name
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != HASHES[name]:
            raise ValueError(f"{name} differs from the release in inputs.sha256")
    return path


def rows(folder, name, tags):
    data = defaultdict(list)
    with checked(folder, name).open(encoding="utf-8-sig", newline="") as stream:
        for i, row in enumerate(csv.DictReader(stream), 2):
            tag = row["REC"][2:6]
            if tag[:3] not in {t[:3] for t in tags}:
                continue
            gaps = tuple(Decimal(row[f"ICI{k}"]) for k in range(1, min(int(row["nClicks"]), 41))
                         if f"ICI{k}" in row)
            data[tag].append((i, row, Decimal(row["TsTo"]), gaps))
    return data


def tag_data(folder, tag):
    year = "14" if tag in TRAIN[:3] else "16" if tag == TEST else "15"
    path = checked(folder, f"S06/sw{year}_{tag}prh10.mat")
    keys = ("p", "pitch", "roll", "head")
    mat = loadmat(path, variable_names=(*keys, "fs"), squeeze_me=True)
    if mat["fs"] != 10 or any(mat[k].ndim != 1 for k in keys):
        raise ValueError(f"Unexpected sampling on {tag}")
    values = np.column_stack([mat[k] for k in keys])
    values[:, 1:] = np.degrees(values[:, 1:])
    stop = len(values) - 600
    if tag in RELEASE:
        stop = min(stop, 10 * (RELEASE[tag] - 30))
    return values[:stop]


def motion(pitch, halves=False):
    """log(1 + RMS degrees), using only samples inside each window."""
    if halves:
        return min(motion(pitch[:50]), motion(pitch[50:]))
    n = len(pitch)
    x = np.arange(n) - (n - 1) / 2
    residual = pitch - pitch.mean() - x * (x @ pitch / (x @ x))
    spectrum = np.fft.rfft(residual)
    bins = spectrum[n // 50:n // 25 + 1]  # 2..4 for 100 ticks, 1..2 for 50
    return np.log1p(np.sqrt(2 * np.sum(abs(bins)**2)) / n)


def features(sensor, starts, tick, row, halves=False):
    p, pitch, roll, head = sensor[:tick + 1].T
    depth, two, ten = [np.median(p[-5-k:len(p)-k]) for k in (0, 20, 100)]
    shallow = np.cumprod(p[-200:][::-1] <= 10).sum() / 10
    turn = [abs((a[-1] - a[-21] + 180) % 360 - 180) for a in (roll, head)]
    recent = Counter(focal for t, i, focal in starts if tick - 200 < t <= tick and i != row)
    return (motion(pitch[-100:], halves), motion(pitch[-200:-100], halves),
            depth, (depth - two) / 2, (depth - ten) / 10, pitch[-1],
            pitch[-1] - pitch[-21], *turn, shallow, recent[True], recent[False])


@dataclass
class Trial:
    tag: str
    row: int
    tick: int
    cue: float
    agreement: str
    similar: bool
    x: tuple
    y: tuple

    @property
    def group(self):
        # Both deployment IDs have wearer 5151.
        return "078a" if self.tag == "085a" else self.tag


def similar_gaps(a, b, ms):
    return len(b) >= 2 and max(abs(a[k] - b[k]) for k in (0, 1)) * 1000 <= ms


def select(folder, tags):
    calls = rows(folder, "retagged/dswp-2014-2016-retagged-maor-2025.csv", tags)
    original = rows(folder, "S01/sperm-whale-dialogues.csv", TRAIN)
    trials = []
    print("tag   starts other_excluded prefix competing coverage spacing scored recordings")
    for tag in tags:
        sensor = tag_data(folder, tag)
        marks = sorted((t, i) for i, _, start, gaps in calls[tag]
                       for t in accumulate(gaps, initial=start))
        starts = [(t * 10, i, r["Focal"] == "1.0") for i, r, t, _ in calls[tag]]
        other = [g for alt in calls if alt != tag and alt[:3] == tag[:3]
                 for _, _, _, g in calls[alt]]
        dropped = Counter()
        recordings = set()
        last = -100
        for i, r, t, g in sorted(calls[tag], key=lambda v: (v[2], v[0])):
            if not (r["Focal"] == "0.0" and r["IDN"] == "0" and int(r["Whale"]) > 1):
                dropped["role"] += 1
                continue
            if len(g) < 2 or any(not 20 <= a * 1000 <= 600 for a in g[:2]) or sum(g[:2]) > 1:
                dropped["prefix"] += 1
                continue
            tick = ceil(t * 10) + 10
            lo = bisect_left(marks, (t - Decimal(".1"),))
            hi = bisect_right(marks, (Decimal(tick) / 10, float("inf")))
            if any(j != i for _, j in marks[lo:hi]):
                dropped["competing"] += 1
                continue
            first = tick - 320
            if first < 0 or tick + 100 >= len(sensor) or not np.isfinite(sensor[first:tick+101]).all():
                dropped["coverage"] += 1
                continue
            if tick - last < 100:
                dropped["spacing"] += 1
                continue
            last = tick
            recordings.add(r["REC"])
            roles = [s["Whale"] for _, s, u, h in original[tag]
                     if s["REC"] == r["REC"] and abs(t-u)*1000 <= 1 and similar_gaps(g, h, 1)]
            agreement = "same" if roles == [r["Whale"]] else "conflict" if roles else "missing"
            similar = any(similar_gaps(g, h, 2) for h in other)
            # Placebo target ends at ceil(10*t)-1, strictly before onset.
            windows = ((tick, False), (tick - 111, False), (tick, True))
            x = tuple(features(sensor, starts, k, i, half) for k, half in windows)
            y = tuple(motion(sensor[k+1:k+101, 1], half) for k, half in windows)
            trials.append(Trial(tag, i, tick, -log2(float(sum(g[:2]))),
                                agreement if tag != TEST else "NA", similar, x, y))
        print(tag, len(starts), *(dropped[k] for k in ("role", "prefix", "competing",
                                                       "coverage", "spacing")),
              len(starts) - dropped.total(), len(recordings))
    return trials


def ridge(train, test, y):
    center = train.mean(axis=0)
    scale = train.std(axis=0)
    scale[scale == 0] = 1
    z = (train - center) / scale
    b = np.linalg.solve(z.T @ z + 10 * np.eye(z.shape[1]), z.T @ (y - y.mean()))
    return y.mean() + (test - center) @ (b / scale), b[-1] / scale[-1]


def evaluate(trials, transfer, variant=0, draws=0, events=False):
    """Fit on other wearer groups, or all development rows for a transfer."""
    tag = np.array([s.tag for s in trials])
    group = np.array([s.group for s in trials])
    cue = np.array([s.cue for s in trials])
    x = np.array([s.x[variant] for s in trials])
    y = np.array([s.y[variant] for s in trials])
    scored = (tag == TEST) if transfer else (tag != TEST)
    folds = [(~test, test) for u in np.unique(group[scored]) for test in [group == u]]
    by_date = {d: tag == d for d in dict.fromkeys(tag[scored])}

    def predict(matrix):
        estimates = np.full(len(y), np.nan)
        for train, test in folds:
            estimates[test], _ = ridge(matrix[train], matrix[test], y[train])
        return estimates

    def mean_error(predictions):
        return np.mean([np.mean((predictions[m] - y[m])**2) for m in by_date.values()])

    full = np.column_stack((x, cue))
    _, slope = ridge(full[tag != TEST], full[:0], y[tag != TEST])
    base, sound = predict(x), predict(full)
    errors = (np.column_stack((x[:, 0], base, sound)) - y[:, None])**2
    persistence, baseline, added = np.mean([errors[m].mean(axis=0) for m in by_date.values()], axis=0)
    gain = 1 - added / baseline
    print(f"n={scored.sum()} persistence={persistence:.8f} history={baseline:.8f} "
          f"+tempo={added:.8f} gain={gain:+.3%} slope={slope:+.6f}")
    if not draws:
        return
    print("tag   n cue_sd   persistence   history      +tempo       helped hurt tied")
    for d, m in by_date.items():
        delta = errors[m, 1] - errors[m, 2]
        print(d, m.sum(), f"{cue[m].std():.4f}", *(f"{v:.8f}" for v in errors[m].mean(axis=0)),
              (delta > 0).sum(), (delta < 0).sum(), (delta == 0).sum())
    if not transfer:
        # Keep equal weight per date even when a wearer supplied two dates.
        contributions = []
        supported = 0
        for u in np.unique(group):
            m = group == u
            supported += int(m.sum() >= 5 and cue[m].std() >= .25)
            contributions.append(sum((errors[q, 1] - errors[q, 2]).mean()
                                     for q in by_date.values() if (q & m).any()))
        flips = [np.dot(sign, contributions) for sign in product((-1, 1), repeat=len(contributions))]
        tail = sum(v >= sum(contributions) - 1e-12 for v in flips)
        print(f"Supported wearer groups {supported}/{len(contributions)}, sign flips {tail}/{len(flips)}")
    blocks = []
    for j, s in enumerate(trials):
        if j == 0 or s.tag != trials[j-1].tag or s.tick - trials[j-1].tick > 1200:
            blocks.append([])
        blocks[-1].append(j)
    runs = [np.array(g) for g in blocks if len(g) > 1]
    rng = np.random.default_rng(20261220)
    rotated = []
    for _ in range(draws):
        broken = full.copy()
        for g in runs:
            broken[g, -1] = np.roll(cue[g], rng.integers(len(g)))
        rotated.append(mean_error(predict(broken)))
    tail = sum(v <= added + 1e-12 for v in rotated)
    print(f"Local rotations: {sum(scored[g].sum() for g in runs)} scored in multi-case stretches, "
          f"mean MSE {np.mean(rotated):.8f}, as good {tail}/{draws}, "
          f"corrected tail {(1+tail)/(1+draws):.3f}")
    if events:
        print("tag,row,tick,tempo_log2,s01,other_tag,observed,persistence,history,with_tempo,"
              "history_sq_error,tempo_sq_error")
        for j in np.flatnonzero(scored):
            s = trials[j]
            print(s.tag, s.row, s.tick, f"{s.cue:.8f}", s.agreement, int(s.similar),
                  *(f"{v:.8f}" for v in (y[j], x[j, 0], base[j], sound[j], *errors[j, 1:])), sep=",")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--events", action="store_true", help="print all primary predictions and errors")
    parser.add_argument("--transfer", action="store_true", help="score only the reserved 2016 tag")
    args = parser.parse_args()
    trials = select(args.folder, TRAIN + ((TEST,) if args.transfer else ()))
    dev = [s for s in trials if s.tag != TEST]
    print("Development S01 agreement", dict(Counter(s.agreement for s in dev)),
          "other-tag flags", sum(s.similar for s in dev))
    if args.transfer and len(dev) == len(trials):
        print("No transfer opportunities")
        return
    print("Transfer" if args.transfer else "Held-out development forecasts")
    evaluate(trials, args.transfer, draws=999, events=args.events)
    print("Pre-click control")
    evaluate(trials, args.transfer, variant=1)
    print("Weaker half of the ten seconds")
    evaluate(trials, args.transfer, variant=2)
    largest = Counter(s.tag for s in dev).most_common(1)[0][0]
    print("Refit without", largest)
    evaluate([s for s in trials if s.tag != largest], args.transfer)
    print("Refit excluding development cases with different/missing S01 roles or similar openings")
    evaluate([s for s in trials if s.tag == TEST or (s.agreement == "same" and not s.similar)],
             args.transfer)


if __name__ == "__main__":
    main()
