"""Recount plan.md from S08K. Only the direction tracker is shared with the scorer."""

from bisect import bisect_right
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from statistics import median
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from beat_pace import follow

SECOND = 100_000  # 10 µs ticks


def minutes(folder, day):
    pins = dict(line.split()[::-1] for line in (ROOT / "beat-pace.sha256").read_text().splitlines())
    path = folder / (day + ".npy")
    if sha256(path.read_bytes()).hexdigest() != pins[path.name]:
        raise ValueError(f"wrong digest for {day}")
    t, z = np.load(path, allow_pickle=False).astype(np.int64).T
    starts = []
    for line in (ROOT / "beat-clicks.md5").read_text().splitlines():
        _, name, date = line.split()
        if date == day:
            starts.append(datetime.strptime(Path(name).stem[5:20], "%Y%m%d_%H%M%S"))
    bad = set()
    for i in range(1, len(starts)):
        if (starts[i] - starts[i - 1]).total_seconds() != 60:
            bad.update([i - 1, i])
    for i, stamp in enumerate(starts):
        if i not in bad:
            zero = int((stamp - starts[0]).total_seconds()) * SECOND
            lo, hi = t.searchsorted([zero, zero + 60 * SECOND])
            yield t[lo:hi] - zero, z[lo:hi]


def pace(gaps):
    m = median(gaps)
    if 30_000 <= m <= 120_000 and all(4 * abs(g - m) <= m for g in gaps):
        return m


class Track:
    def __init__(self, time, delay):
        self.t, self.z = time.tolist(), delay.tolist()
        self.g = np.diff(time).tolist()
        self.m = [None] * 5 + [pace(self.g[i - 5:i]) for i in range(5, len(time))]
        n = (time < 30 * SECOND).sum()
        self.direction = median(self.z[:n])
        self.period = median(self.g[:n - 1])
        self.windows = np.lib.stride_tricks.sliding_window_view(np.array(self.g[:n - 1]), 12)


def rows(a, b, lo, hi):
    for j, t in enumerate(b.t):
        if not lo * SECOND <= t < hi * SECOND or not b.m[j]:
            continue
        i = bisect_right(a.t, t) - 1
        if i < 5 or not a.m[i] or abs(b.z[j] - a.z[i]) < 5000:
            continue
        age = t - a.t[i]
        if 3000 <= age and 4 * age <= 5 * a.m[i]:
            gap = b.g[j] if j < len(b.g) else 2 * SECOND
            y = max(-50, min(50, (gap - b.m[j]) / 100))
            yield (y, (a.g[i - 1] - a.m[i]) / 2000, (b.g[j - 1] - b.m[j]) / 2000,
                   age / a.m[i], (t - a.t[0]) / a.period)


def errors(train, test):
    # Solve both outcomes at once, with extra observations for the ridge penalties.
    n = len(train)
    y, a, b, phase, clock = np.array(train + test).T

    def residual(x, target, penalties):
        design = np.vstack([x[:n], np.diag(np.sqrt(penalties))])
        values = np.vstack([target[:n], np.zeros((len(penalties), 2))])
        return target - x @ np.linalg.lstsq(design, values, rcond=None)[0]

    outcomes = np.column_stack([y, y + 10 * np.cos(2 * np.pi * phase)])
    base = residual(np.column_stack([np.ones(len(a)), a, b]), outcomes, [0, 10, 10])

    def update(turns):
        z = np.column_stack([np.cos(2 * np.pi * turns), np.sin(2 * np.pi * turns)])
        return residual(z - z[:n].mean(axis=0), base, [50, 50])

    new = update(phase)
    return np.column_stack([base[:, 0], new[:, 0], update(clock)[:, 0], base[:, 1], new[:, 1]])[n:] ** 2


def recount(t, z):
    tracks = []
    for idx in sorted(follow(t / SECOND, z / 10_000), key=lambda x: x[0]):
        kept = idx[np.r_[True, np.diff(t[idx]) > 3000]]
        if sum(t[kept] < 30 * SECOND) >= 18:
            tracks.append(Track(t[kept], z[kept]))
    for b in tracks:
        best, train = None, []
        for a in tracks:
            if abs(a.direction - b.direction) < 5000:
                continue
            fit = list(rows(a, b, 0, 28))
            if len(fit) < 12 or len(fit) <= len(train):
                continue
            # Every possible starting index in both histories.
            matches = np.abs(a.windows[:, None, :] - b.windows) <= 150
            if matches.sum(axis=2).max() < 10:
                best, train = a, fit
        if best is not None:
            yield from errors(train, list(rows(best, b, 30, 58)))


if __name__ == "__main__":
    print("date minutes forecasts base phase clock planted_base planted_phase (MSE in ms^2)")
    for date in ("2017-07-16", "2017-09-18", "2017-10-28"):
        blocks = [list(recount(t, z)) for t, z in minutes(Path(sys.argv[1]) / "S08K", date)]
        nonempty = [block for block in blocks if block]
        squared = np.vstack(nonempty)
        print(date, len(nonempty), len(squared), *(f"{x:.10f}" for x in squared.mean(axis=0)))
