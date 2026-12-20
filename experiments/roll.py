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

TAGS = {
    "2014-04-16": ("106a", "106b"),
    "2014-04-24": ("114b",),
    "2014-04-29": ("119a", "119b"),
    "2015-03-02": ("061b",),
    "2015-03-19": ("078a", "078c"),
    "2015-03-26": ("085a",),
    "2015-03-31": ("090a", "090b"),
}
RELEASE = {"061b": 26830, "078a": 35600, "085a": 34260, "090b": 32485,
           "106a": 30655, "106b": 32175, "114b": 23390, "119a": 33470, "119b": 31620}


@dataclass
class Window:
    date: str
    tag: str
    row: int
    time: Decimal
    slow: bool
    history: list
    change: float
    level: bool


def inputs(root):
    paths = {}
    manifest = Path(__file__).with_name("inputs.sha256")
    for line in manifest.read_text().splitlines():
        digest, name = line.split()
        if name != "S01/sperm-whale-dialogues.csv" and not name.startswith("S06/"):
            continue
        if "078b" in name:
            continue
        path = root / name
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Wrong version of {name}")
        paths[path.name] = path

    calls = defaultdict(list)
    with paths["sperm-whale-dialogues.csv"].open(encoding="utf-8-sig", newline="") as stream:
        for row, r in enumerate(csv.DictReader(stream), 2):
            tag = r["REC"][2:6]
            if not any(tag in group for group in TAGS.values()):
                continue
            gaps = [Decimal(r[f"ICI{k}"]) for k in range(1, int(r["nClicks"]))]
            if any(g <= 0 for g in gaps):
                raise ValueError(f"Nonpositive gap on row {row}")
            times = list(accumulate(gaps, initial=Decimal(r["TsTo"])))
            calls[tag].append((row, int(r["Whale"]), times))

    sensors = {}
    for date, tags in TAGS.items():
        for tag in tags:
            data = loadmat(paths[f"sw{date[2:4]}_{tag}prh10.mat"], squeeze_me=True,
                           variable_names=["fs", "p", "pitch", "roll"])
            if data["fs"] != 10:
                raise ValueError(f"Expected 10 Hz for {tag}")
            trace = np.column_stack([data["p"], data["pitch"], data["roll"]])
            if tag in RELEASE:
                trace = trace[:10 * (RELEASE[tag] - 30)]
            sensors[tag] = trace
    return calls, sensors


def distance(a, b):
    return abs((a - b + 180) % 360 - 180)


def measure(trace, start, end):
    section = trace[max(0, start - 110):end + 51]
    if start < 110 or end + 50 >= len(trace) or not np.isfinite(section).all():
        return "coverage"
    pitch = np.convolve(np.degrees(trace[end - 54:end + 51, 1]), np.ones(5) / 5, "valid")
    if np.max(abs(pitch[:51])) >= 45:
        return "steep"

    def roll(i):
        angles = trace[i - 4:i + 1, 2]
        return np.angle(np.exp(1j * angles).mean(), deg=True)

    depth = trace[end - 4:end + 1, 0].mean()
    prior = trace[end - 54:end - 49, 0].mean()
    r, past = roll(end), roll(end - 50)
    history = [depth, pitch[50], np.sin(np.radians(r)), np.cos(np.radians(r)),
               depth - prior, pitch[50] - pitch[0], distance(r, past),
               distance(past, roll(end - 100)), distance(r, roll(start))]
    return history, distance(r, roll(end + 50)), np.max(abs(pitch[51:])) < 45


def select(calls, sensors, alternate=False, offset=0, separation=10):
    counts = Counter()
    windows = []
    for date, tags in TAGS.items():
        tag = tags[-1] if alternate else tags[0]
        rows = calls[tag]
        counts.update(rows=len(rows), marks=sum(len(times) for _, _, times in rows))
        marks = sorted((t, row) for row, _, times in rows for t in times)
        clock = [t for t, _ in marks]
        starts = sorted((times[0], role) for _, role, times in rows)
        openings = []
        for row, role, times in rows:
            if role != 2:
                counts["other_role"] += 1
            elif len(times) < 5:
                counts["short"] += 1
            else:
                openings.append((times[4], row, times[:5]))
        last = -10
        margin = Decimal(separation) / 1000
        for t, row, clicks in sorted(openings):
            if any(other != row for c in clicks
                   for _, other in marks[bisect_left(clock, c - margin):
                                         bisect_right(clock, min(c + margin, t))]):
                counts["conflict"] += 1
                continue
            first = clicks[0]
            m = measure(sensors[tag], int(first * 10) + offset, int(t * 10) + offset)
            if isinstance(m, str):
                counts[m] += 1
                continue
            if t - last <= 5:
                counts["overlap"] += 1
                continue
            last = t
            history, change, level = m
            recent = starts[bisect_left(starts, (first - 10,)):bisect_left(starts, (first,))]
            wearer = sum(role == 1 for _, role in recent)
            history.extend([wearer, len(recent) - wearer])
            windows.append(Window(date, tag, row, t, t - first >= Decimal(".5"),
                                  history, change, level))
    return windows, counts


def fit(x, y, dates, test):
    train = ~test
    a, b = x[train], y[train]
    _, idx, n = np.unique(dates[train], return_inverse=True, return_counts=True)
    weights = len(b) / (len(n) * n[idx])
    center = np.average(a, axis=0, weights=weights)
    scale = np.sqrt(np.average((a - center)**2, axis=0, weights=weights))
    z = (x - center) / np.where(scale > 1e-12, scale, 1)
    mean = np.average(b, weights=weights)
    weighted = z[train].T * weights
    coef = np.linalg.solve(weighted @ z[train] + 10 * np.eye(x.shape[1]), weighted @ (b - mean))
    return np.clip(mean + z[test] @ coef, 0, 1), coef[-1]


def score(x, y, dates, slow):
    predictions = np.empty((len(x), 2))
    slopes = []
    losses = []
    for day in np.unique(dates):
        test = dates == day
        predictions[test, 0], _ = fit(x, y, dates, test)
        predictions[test, 1], slope = fit(np.column_stack((x, slow)), y, dates, test)
        slopes.append(slope)
        losses.append(np.mean((predictions[test] - y[test, None])**2, axis=0))
    losses = np.array(losses)
    return (losses[:, 0] - losses[:, 1]).mean(), losses, slopes, predictions


def controls(windows, x, y, dates, slow, gain):
    deletions = []
    for day in np.unique(dates):
        keep = dates != day
        value = score(x[keep], y[keep], dates[keep], slow[keep])[0]
        print(f"Omit {day} gain {value:+.8f}")
        deletions.append(value)
    print(f"Date jackknife SE {np.std(deletions) * np.sqrt(len(deletions) - 1):.8f}")

    blocks = defaultdict(list)
    for i, w in enumerate(windows):
        blocks[w.tag, int(w.time // 300)].append(i)
    movable = [ix for ix in blocks.values() if len(set(slow[ix])) == 2]
    rng = np.random.default_rng(0)
    null = []
    for _ in range(999):
        shuffled = slow.copy()
        for ix in movable:
            shuffled[ix] = np.roll(slow[ix], rng.integers(len(ix)))
        null.append(score(x, y, dates, shuffled)[0])
    tail = sum(v >= gain - 1e-12 for v in null)
    print(f"Mixed blocks {len(movable)}/{len(blocks)} windows {sum(map(len, movable))}/{len(y)}")
    print(f"Rotations mean {np.mean(null):+.8f} tail {tail}/999 corrected {(tail + 1)/1000:.3f}")


def report(name, windows, counts, details):
    dates = np.array([w.date for w in windows])
    x = np.array([w.history for w in windows])
    slow = np.array([w.slow for w in windows])
    y = np.array([int(w.change >= 10) for w in windows])
    gain, losses, slopes, predictions = score(x, y, dates, slow)
    errors = (predictions - y[:, None])**2
    misses = (predictions >= .5) != y[:, None]
    print(name, dict(counts))
    print("Date tag fast-events/n slow-events/n baseline augmented gain standardized-slope")
    mixed = 0
    for day, loss, slope in zip(np.unique(dates), losses, slopes):
        subset = dates == day
        mixed += int(len(set(slow[subset])) == 2)
        print(day, windows[np.flatnonzero(subset)[0]].tag, end=" ")
        for group in (~slow, slow):
            print(f"{y[subset & group].sum()}/{(subset & group).sum()}", end=" ")
        print(f"{loss[0]:.8f} {loss[1]:.8f} {loss[0]-loss[1]:+.8f} {slope:+.8f}")
    for label, group in (("fast", ~slow), ("slow", slow)):
        print(f"{label} events {y[group].sum()}/{group.sum()}")
    print(f"{name} mixed {mixed} events {y.sum()}/{len(y)} prior5>=10 {(x[:,6] >= 10).sum()}",
          f"both {y[x[:,6] >= 10].sum()} misses {misses.sum(axis=0).tolist()}")
    print(f"{name} Brier {losses[:,0].mean():.8f} {losses[:,1].mean():.8f} gain {gain:+.8f}")
    if details:
        print("Set date tag row slow prior5 sinceFirst next5 event baseline augmented err0 err1 miss0 miss1")
        for w, event, p, e, m in zip(windows, y, predictions, errors, misses):
            print(name, w.date, w.tag, w.row, int(w.slow),
                  f"{w.history[6]:.6f} {w.history[8]:.6f} {w.change:.6f}", event,
                  f"{p[0]:.8f} {p[1]:.8f} {e[0]:.8f} {e[1]:.8f}", int(m[0]), int(m[1]))
    if name == "primary":
        controls(windows, x, y, dates, slow, gain)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    calls, sensors = inputs(args.root)
    primary, counts = select(calls, sensors)
    report("primary", primary, counts, args.details)
    settled = [w for w in primary if max(w.history[6], w.history[8]) < 5]
    level = [w for w in primary if w.level]
    for name, subset in [("settled", settled), ("level", level)]:
        report(name, subset, {"removed": len(primary) - len(subset)}, args.details)
    for name, options in [("alternate", {"alternate": True}), ("early", {"offset": -5}),
                          ("late", {"offset": 5}), ("strict", {"separation": 50})]:
        report(name, *select(calls, sensors, **options), args.details)
