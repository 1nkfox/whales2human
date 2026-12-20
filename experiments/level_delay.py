"""T02. Within-window contrasts of relative click level and arrival time on two tags."""

import argparse
import sys
from collections import Counter
from dataclasses import dataclass
from itertools import product
from math import log10
from pathlib import Path
from statistics import median

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sensor_shape as prior  # noqa: E402

MODES = ("primary", "strict", "1ms", "repeak", "rms", "shift")
MS = 60  # samples at 60 kHz


@dataclass(frozen=True)
class Pulse:
    peak: float
    rms: float
    offset: int
    snr: float
    clipped: bool
    isolated: bool


def pulse(samples, t, isolated):
    # Same local mean, background and saturation flag as sensor_shape.measure.
    x = prior.cut(samples, t, 60000)
    if len(x) != 1500:
        raise ValueError("Incomplete window")
    y = x[1080:1321]
    centered = y - y.mean()
    k = int(np.argmax(np.abs(centered)))
    amp = float(abs(centered[k]))
    rms = float(np.sqrt(np.mean(centered**2)))
    noise = float(np.std(x[:900]))
    clipped = max(abs(x[1080 + k - 105 : 1080 + k + 105])) >= 0.999
    return Pulse(amp, rms, k - 120, amp / noise if noise else 0, clipped, isolated)


def measure(group, calls, audio):
    out = {}
    for a, b, _ in group:
        for c in (a, b):
            for i, t in enumerate(c.marks[:3]):
                isolated = all(u.row == c.row or min(abs(u.marks - t)) > 300 for u in calls[c.file])
                for shift in (0, 1800):
                    out[c.key, i, shift] = pulse(audio[c.file], int(t) + shift, isolated)
    return out


def gap_contrast(x, y, levels, mode, rotated):
    """Return one result for X then Y. Rotate level/quality only, never arrival marks."""
    strict = mode == "strict"
    moved = 1800 if mode == "shift" else 0
    dl, dt, elapsed = [], [], []
    clips = 0
    for i in range(3):
        views = [levels[rotated[c.key], i, moved] for c in (x[0], x[1], y[0], y[1])]
        if any(not p.isolated or p.snr < (5 if strict else 3) for p in views):
            continue
        clipped = any(p.clipped for p in views)
        if strict and (clipped or max(x[2], y[2]) > MS):
            continue
        clips += int(clipped)
        xa, xb, ya, yb = [p.rms if mode == "rms" else p.peak for p in views]
        dl.append(20 * log10(ya * xb / (yb * xa)))
        gaps = [int(v.marks[i] - u.marks[i]) for u, v in zip(x[:2], y[:2])]
        if mode == "repeak":
            for j in range(2):
                gaps[j] += views[j + 2].offset - views[j].offset
        dt.append((gaps[1] - gaps[0]) / MS)
        elapsed.extend(abs(g) / 60000 for g in gaps)
    if len(dl) < 2:
        return Counter(pairs=1, supported=0), f"no score ({len(dl)} indices)"
    level, delay = median(dl), median(dt)
    bound = (4 if mode == "1ms" else 1) + 0.2 * max(elapsed)
    agree = level * delay > 0
    clear = abs(level) > 3 and abs(delay) > bound
    positive = level > 0 and delay > 0
    result = Counter(
        pairs=1,
        supported=1,
        same=int(agree),
        zero=int(level * delay == 0),
        votes=int(clear),
        right=int(clear and agree),
        wrong=int(clear and not agree),
        net=(1 if agree else -1) if clear else 0,
        positive=int(positive),
        positive_clear=int(clear and positive),
    )
    return result, (
        f"{len(dl)} {clips} {level:+.4f} {delay:+.4f} {bound:.4f} {'pass' if clear else 'abstain'}"
    )


def pair_list(group, blind):
    for x, y in prior.pairings(group, blind):
        if (blind and x[0].marks[0] > y[0].marks[0]) or (not blind and x[0].role == 1):
            x, y = y, x
        yield x, y


def score(group, readings, mode, blind, rotation=0, details=False):
    pairs = sorted(group, key=lambda z: (z[0].marks[0], z[0].row))
    rotated = {
        q.key: pairs[(rank + rotation) % len(pairs)][tag].key
        for rank, z in enumerate(pairs)
        for tag, q in enumerate(z[:2])
    }
    total = Counter()
    for x, y in pair_list(group, blind):
        outcome, detail = gap_contrast(x, y, readings, mode, rotated)
        total.update(outcome)
        if details:
            print(
                "pair",
                mode,
                "blind" if blind else "credit",
                x[0].file,
                x[1].file,
                *(c.row for c in (x[0], x[1], y[0], y[1])),
                detail,
            )
    return total


def run(root, details):
    calls, audio = prior.may_inputs(root)
    totals = {}
    rotations = []
    for files, group in prior.links(calls, False):
        readings = measure(group, calls, audio)
        for blind in (True, False):
            panel = "blind" if blind else "credit"
            for mode in MODES:
                counts = score(group, readings, mode, blind, details=details)
                totals.setdefault((panel, mode), Counter()).update(counts)
                print("window", *files, panel, mode, dict(counts))
        rotations.append([score(group, readings, "primary", True, k) for k in range(1, len(group))])
    for key, counts in totals.items():
        print("total", *key, dict(counts))
    observed = totals["blind", "primary"]["net"]
    nets, abstentions = [], []
    for run in product(*rotations):
        nets.append(sum(r["net"] for r in run))
        abstentions.append(sum(r["pairs"] - r["votes"] for r in run))
    print(
        "rotation net",
        sorted(Counter(nets).items()),
        "median",
        median(nets),
        "at least observed",
        sum(t >= observed for t in nets),
        "/",
        len(nets),
        "abstentions",
        sorted(Counter(abstentions).items()),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    run(args.root, args.details)
