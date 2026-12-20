"""T02 #81. Search S07 without Y1 and repeat the order test on S04."""

import argparse
import sys
from collections import Counter
from itertools import accumulate, product
from pathlib import Path

import numpy as np
from scipy import ndimage, signal

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sensor_shape as may  # noqa: E402
import two_tag_order as order  # noqa: E402
from recipient import clips  # noqa: E402


def filtered(data, rate):
    bands = (2000, min(18000, 0.45 * rate))
    sos = signal.butter(3, bands, "bandpass", fs=rate, output="sos")
    return np.abs(signal.sosfiltfilt(sos, data, axis=0))


def peaks(amplitude, radius):
    high = ndimage.maximum_filter1d(amplitude, 2 * radius + 1, axis=0)
    return (amplitude == high) & (amplitude > 6 * np.median(amplitude, axis=0))


def anchors(x, y=None):
    times = list(accumulate(x["gaps"], initial=0.0))
    if y:
        # Only Y2 onward. Y1 contributes no peak to the score.
        times.extend(t - x["t"] for t in accumulate(y["gaps"], initial=y["t"]) if t > y["t"])
    return np.array(times)


def scan(points, rate, pattern, nx):
    """One row per candidate X1, nearest qualifying peak within 1 ms per mark."""
    if not len(points):
        return np.empty((0, 2), dtype=int)
    targets = points[:, None] + pattern * rate
    i = np.searchsorted(points, targets)
    padded = np.r_[-np.inf, points, np.inf]
    hit = np.minimum(targets - padded[i], padded[i + 1] - targets) <= rate / 1000
    return np.column_stack((hit[:, :nx].sum(axis=1), hit[:, nx:].sum(axis=1)))


def april(root, unpack):
    wav = root / "S07/wav"
    if unpack:
        clips.extract([root / f"S07/parts/{i}.parquet" for i in (0, 1)], wav)
    clips.check(wav)
    rows = {r["row"]: r for group in order.load(root / "S01/sperm-whale-dialogues.csv").values()
            for r in group}
    trials = {}
    for tag, row in (("a", 2720), ("b", 2790)):
        pattern = anchors(rows[row], rows[row + 1])
        trials[tag] = pattern
        shifted = pattern.copy()
        shifted[5:] += .030
        trials[tag + "+30"] = shifted
    best, totals = {}, Counter()
    channels = 0
    for clip in range(1, 1502):
        rate, pcm = clips.pcm(wav, clip)
        mask = peaks(filtered(pcm, rate), round(rate / 1000))
        for channel, track in enumerate(mask.T, 1):
            channels += 1
            points = np.flatnonzero(track)
            if clip in (1258, 1260):
                control = anchors(rows[{1258: 56, 1260: 58}[clip]])
                scores = scan(points, rate, control, len(control))
                print("known", clip, channel, len(control), "clicks, full anchors (s)",
                      (points[scores[:, 0] == len(control)] / rate).round(6))
            if not len(points):
                continue
            for name, pattern in trials.items():
                scores = scan(points, rate, pattern, 5)
                # Rank by total marks, breaking ties in favour of a full X.
                i = (scores @ [11, 10]).argmax()
                x, y = map(int, scores[i])
                rank = (x + y, x)
                if name not in best or best[name][0] < rank:
                    best[name] = (rank, clip, channel, round(points[i] / rate, 6), x, y)
                hits = np.flatnonzero((scores[:, 0] == 5) & (scores[:, 1] >= 3))
                totals[name] += len(hits)
                for k in hits:
                    print("candidate", name, clip, channel, points[k] / rate, scores[k])
    print("S07", channels, "channels")
    for name in trials:
        print(name, "hits", totals[name], "best clip, channel, time, X, Y", *best[name][1:])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--unpack", action="store_true")
    args = parser.parse_args()
    april(args.root, args.unpack)
