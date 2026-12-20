"""T-13. Cross-date forecasts of ten-second body-axis changes. See turn-plan.md."""
import argparse
import csv
import hashlib
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from decimal import Decimal
from itertools import accumulate
from pathlib import Path

import numpy as np
from scipy.io import loadmat

# One tag per date. Replace four instruments for a separate sensitivity check.
PRIMARY = {
    "106a": "2014-04-16", "114b": "2014-04-24", "119a": "2014-04-29",
    "061b": "2015-03-02", "078a": "2015-03-19", "085a": "2015-03-26",
    "090a": "2015-03-31",
}
ALTERNATE = {"106a": "106b", "119a": "119b", "078a": "078c", "090a": "090b"}
RELEASE = {"061b": 26830, "078a": 35600, "085a": 34260, "090b": 32485,
           "106a": 30655, "106b": 32175, "114b": 23390, "119a": 33470, "119b": 31620}


def checked(root, name):
    path = root / name
    inventory = Path(__file__).with_name("inputs.sha256")
    hashes = {f: h for h, f in map(str.split, inventory.read_text().splitlines())}
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != hashes[name]:
            raise ValueError(f"Unexpected version of {name}")
    return path


def dialogues(root):
    calls = defaultdict(list)
    with checked(root, "S01/sperm-whale-dialogues.csv").open(newline="") as stream:
        for row, r in enumerate(csv.DictReader(stream), 2):
            tag = r["REC"][2:6]
            if tag not in PRIMARY and tag not in ALTERNATE.values():
                continue
            gaps = [Decimal(r[f"ICI{k}"]) for k in range(1, int(r["nClicks"]))]
            clicks = list(accumulate(gaps, initial=Decimal(r["TsTo"])))
            calls[tag].append((row, int(r["Whale"]), clicks))
    return calls


def sensors(root, tag, day):
    path = checked(root, f"S06/sw{day[2:4]}_{tag}prh10.mat")
    data = loadmat(path, variable_names=["fs", "p", "pitch", "head"], squeeze_me=True)
    stop = 10 * (RELEASE[tag] - 30) if tag in RELEASE else None
    depth, pitch, head = (data[k][:stop] for k in ("p", "pitch", "head"))
    if data["fs"] != 10 or depth.ndim != 1 or not np.isfinite([depth, pitch, head]).all():
        raise ValueError(f"Unexpected sensor format or missing values on {tag}")
    forward = np.column_stack((np.cos(pitch)*np.cos(head), np.cos(pitch)*np.sin(head),
                               np.sin(pitch)))

    def axis(i):
        v = forward[i-9:i+1].mean(axis=0)
        return v / np.linalg.norm(v)

    return depth, pitch, axis


def angle(a, b):
    return np.degrees(np.arccos(np.clip(a @ b, -1, 1)))


@dataclass
class Forecast:
    day: str
    row: int
    slow: bool
    history: tuple
    since_onset: float
    turn: float
    fifth: Decimal
    depth: float
    before_onset: float
    recent: float  # diagnostic, never used to fit or select

    @property
    def settled(self):
        return self.history[0] < 10 and self.since_onset < 5


def select(root, tag, day, calls):
    depth, pitch, axis = sensors(root, tag, day)
    marks = sorted(t for _, _, clicks in calls for t in clicks)
    audit = Counter(rows=len(calls), clicks=len(marks))
    candidates = []
    for row, role, clicks in calls:
        if role == 1:
            audit["wearer"] += 1
        elif len(clicks) < 5:
            audit["short"] += 1
        elif min(clicks[k+1] - clicks[k] for k in range(4)) < Decimal(".015"):
            audit["gap"] += 1
        else:
            candidates.append((clicks[4], clicks[0], row))

    events = []
    resume = Decimal(0)
    for fifth, start, row in sorted(candidates):
        i, onset = int(10*fifth), int(10*start)
        # Exactly the five prefix marks may occur in this closed window.
        if bisect_right(marks, fifth) - bisect_left(marks, start - Decimal(".1")) != 5:
            audit["competing"] += 1
        elif i < 210 or onset < 109:
            audit["history"] += 1
        elif i + 100 >= len(depth):
            audit["followup"] += 1
        elif fifth < resume:
            audit["locked"] += 1
        else:
            resume = fifth + 10
            activity = Counter(role == 1 for _, role, c in calls if start-20 <= c[0] < start)
            now, prior = axis(i), axis(i-100)
            history = (angle(prior, now), angle(axis(i-200), prior), angle(axis(i-20), now),
                       pitch[i], abs(pitch[i]), np.log1p(max(0, depth[i])),
                       (depth[i] - depth[i-100])/10, activity[True], activity[False])
            events.append(Forecast(day, row, fifth-start >= Decimal(".5"), history,
                                   angle(axis(onset), now), angle(now, axis(i+100)),
                                   fifth, depth[i], angle(axis(onset-100), axis(onset)),
                                   angle(axis(onset-30), axis(onset))))
    audit["scored"] = len(events)
    return events, audit


def predict(x, y, days):
    """Fit train-only scales and an unpenalized intercept in each fold."""
    out = np.empty(len(y))
    slopes = []
    for day in np.unique(days):
        train = days != day
        center, scale = x[train].mean(axis=0), x[train].std(axis=0)
        scale[scale == 0] = 1
        z = (x - center) / scale
        a = z[train]
        intercept = y[train].mean()
        beta = np.linalg.solve(a.T @ a + 10*np.eye(x.shape[1]), a.T @ (y[train] - intercept))
        out[~train] = np.clip(intercept + z[~train] @ beta, 0, 180)
        slopes.append(beta[-1]/scale[-1])
    return out, slopes


def compare(events, label=None, details=False, shifts=False):
    days = np.array([e.day for e in events])
    x = np.array([e.history for e in events])
    slow = np.array([e.slow for e in events])
    y = np.array([e.turn for e in events])
    groups = [np.flatnonzero(days == d) for d in np.unique(days)]
    base, _ = predict(x, y, days)
    cue, slopes = predict(np.column_stack((x, slow)), y, days)
    errors = np.abs(np.column_stack((base, cue)) - y[:, None])
    mae = np.array([errors[g].mean(axis=0) for g in groups])
    saving = mae[:, 0].mean() - mae[:, 1].mean()
    if label:
        print(f"\n{label}: {len(y)} forecasts, {sum(slow)} slow, {sum(~slow)} fast")
        print("date         n slow  history    +cue   saving  slow_coef")
        for g, (a, b), slope in zip(groups, mae, slopes):
            print(f"{days[g[0]]} {len(g):3} {sum(slow[g]):4} {a:8.4f} {b:8.4f} {a-b:8.4f} {slope:9.4f}")
        print("Date means: %.6f %.6f saving %+.6f" % (*mae.mean(axis=0), saving))
        print("Better/worse/tied:", sum(errors[:, 0] > errors[:, 1]),
              sum(errors[:, 0] < errors[:, 1]), sum(errors[:, 0] == errors[:, 1]))
        for mask, tempo in [(~slow, "fast"), (slow, "slow")]:
            print(f"{tempo} mean before/after: {x[mask, 0].mean():.4f} {y[mask].mean():.4f}")
    if details:
        print("set date row slow previous since_onset turn history cue err_history err_cue pre3")
        for i, e in enumerate(events):
            print(label, e.day, e.row, int(e.slow), *(f"{v:.6f}" for v in
                  (x[i, 0], e.since_onset, y[i], base[i], cue[i], *errors[i], e.recent)))
    if shifts:
        rng = np.random.default_rng(0)
        null = []
        for _ in range(999):
            shifted = slow.copy()
            for g in groups:
                shifted[g] = np.roll(slow[g], rng.integers(len(g)))
            pred, _ = predict(np.column_stack((x, shifted)), y, days)
            null.append(mae[:, 0].mean() - np.mean([np.abs(pred[g] - y[g]).mean() for g in groups]))
        tail = (1 + sum(s >= saving - 1e-10 for s in null)) / 1000
        print(f"Shift mean {np.mean(null):+.6f}, upper tail {tail:.3f}")
    return saving


def support(events, details):
    """Post-score diagnostics only. The forecast does not use these pairs."""
    fast = [e for e in events if not e.slow]
    slow = [e for e in events if e.slow]
    mixed = {e.day for e in fast} & {e.day for e in slow}
    compare([e for e in events if e.day in mixed], "mixed", details)

    near = [(abs(f.fifth - s.fifth), f, s) for f in fast for s in slow
            if f.day == s.day and abs(f.fifth - s.fifth) <= 120]
    similar = [(dt, f, s) for dt, f, s in near if abs(f.depth - s.depth) <= 10
               and abs(np.degrees(f.history[3] - s.history[3])) <= 15
               and abs(f.history[0] - s.history[0]) <= 10]
    print("Fast rows with nearby / also similar slow rows:",
          len({f.row for _, f, _ in near}), len({f.row for _, f, _ in similar}))
    print("date fast_row slow_row seconds_apart slow-fast_before slow-fast_after")
    used = set()
    pairs = Counter()
    larger_before = larger_after = 0
    for dt, f, s in sorted(similar, key=lambda v: (v[0], v[1].row, v[2].row)):
        if f.row in used or s.row in used:
            continue
        used.update((f.row, s.row))
        pairs[f.day] += 1
        larger_before += int(s.before_onset > f.before_onset)
        larger_after += int(s.turn > f.turn)
        print(f.day, f.row, s.row, f"{dt:.3f}", f"{s.before_onset-f.before_onset:+.4f}",
              f"{s.turn-f.turn:+.4f}")
    print("Pairs by date:", dict(pairs))
    print(f"Slow larger in {pairs.total()} pairs: before {larger_before}, after {larger_after}")


def main(root, details):
    calls = dialogues(root)
    primary = []
    alternate = []
    counts = Counter()
    for tag, day in PRIMARY.items():
        events, audit = select(root, tag, day, calls[tag])
        print(tag, dict(audit))
        primary.extend(events)
        counts.update(audit)
        if tag in ALTERNATE:
            alt = ALTERNATE[tag]
            events, audit = select(root, alt, day, calls[alt])
            print(alt, dict(audit))
        alternate.extend(events)
    print("Primary:", dict(counts))
    compare(primary, "primary", details, shifts=True)
    omitted = []
    for day in PRIMARY.values():
        gain = compare([e for e in primary if e.day != day])
        omitted.append(gain)
        print(f"Without {day}: {gain:+.6f}")
    print("Date jackknife SE: %.6f" % (np.std(omitted) * np.sqrt(len(omitted)-1)))
    compare([e for e in primary if e.settled], "settled", details)
    compare(alternate, "alternate", details)
    support(primary, details)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    main(args.inputs, args.details)
