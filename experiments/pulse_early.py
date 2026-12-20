"""T-85. Forecast an inverted arrival before observing any repeat in S09."""
import argparse
from pathlib import Path
import sys

import numpy as np
from scipy.ndimage import uniform_filter1d
from scipy.signal import sosfilt

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pulse_path import BAND, inputs, locate, predict, slide, snippet

DEPTH = {"A": 10.2, "B": 19.1, "C": 19.4}
MANIFEST = Path(__file__).with_suffix(".sha256")
GAPS = np.arange(150, 701)
CUTS = (.65, .50, .75, None)


def triggers(top):
    # A centered RMS uses samples -15 to +14. Freeze noise before 2 s.
    energy = abs(uniform_filter1d(top*top, 30))
    hits = np.flatnonzero(energy >= 64*np.median(energy[:199980]))
    next_ok = 200000
    for i in hits[np.diff(hits, prepend=-200) > 150]:
        if i >= next_ok and i+900 < len(top):
            yield i+np.argmax(energy[i:i+30])
            next_ok = i+1500


def agreement(waves, starts, extra):
    """Weakest channel at every Top lag, in four fixed geometries/signs."""
    # Compute dot products for offsets 100..750 on each channel.
    c = np.array([slide(y, t+425, -snippet(y, t), 325)[0] for y, t in zip(waves, starts)])
    i = GAPS-100
    def weakest(d, sign):
        return np.minimum(sign*c[0, i], (sign*c[1:, i+d]).min(axis=0))
    return np.array([weakest(extra, 1), weakest(0, 1), weakest(-extra, 1),
                     weakest(extra, -1)])


def measure(data, depth, details):
    waves = [sosfilt(BAND, row) for row in data]
    extra = np.rint(predict(GAPS, depth)).astype(int)
    n = matched = 0
    centers, scores, curves = [], [], []
    for t in triggers(waves[0]):
        n += 1
        first = locate(waves, t)
        if first is None:
            continue
        matched += 1
        e = round(-2*first.mean()/predict(1, depth))
        if not 200 <= e <= 650:
            continue
        # Forecast fixed using samples through t+65. No target before t+79.
        centers.append(e)
        signals = agreement(waves, t+np.r_[0, first], extra)
        win = abs(GAPS-e) <= 50
        best = signals[:, win].max(axis=1)
        scores.append(best)
        curves.append(signals[0])
        if details:
            at = np.argmax(signals[0, win])
            print("early", t, *first, e, GAPS[win][at], extra[win][at],
                  *[f"{v:.7f}" for v in best], int(best[0] >= .65))
    k = len(scores)
    print("trigger matched issued", n, matched, k)
    if not k:
        return 0, None
    scores, curves = np.array(scores), np.array(curves)
    # Each other window visits this event once in the nonzero rotations.
    # Repeated window centers retain their multiplicity.
    unique, counts = np.unique(centers, return_counts=True)
    other = np.array([curves[:, abs(GAPS-e) <= 50].max(axis=1) for e in unique])
    print("hits, echo zero opposite same", (scores >= .65).sum(axis=0))
    out = []
    for cut in CUTS:
        own, all_windows = (scores, other) if cut is None else (scores >= cut, other >= cut)
        rotated = ((counts @ all_windows.sum(axis=1)-own[:, 0].sum())/(k*(k-1))
                   if k > 1 else np.nan)
        out.append(np.r_[own.mean(axis=0), rotated])
    print("echo zero opposite same rotated, .65 .50 .75 mean", np.array(out).round(6))
    return k, np.array(out)


def run(args):
    days = {}
    for day, buoy, data in inputs(args.root, False, args.download, MANIFEST, DEPTH):
        print(day, buoy, flush=True)
        count, row = measure(data, DEPTH[buoy], args.details)
        if count >= 10:
            days.setdefault(day, []).append(row)
    if not days:
        return
    scores = np.array([np.mean(rows, axis=0) for rows in days.values()])
    print("Dates", list(days))
    print("Daily", scores[:, 0].round(6))
    print("Date means", scores.mean(axis=0).round(6))
    gains = scores[:, 0, :1]-scores[:, 0, 1:]
    if len(days) > 1:
        print("Omit one date, gains", ((gains.sum(axis=0)-gains)/(len(days)-1)).round(6))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--download", action="store_true", help="retrieve missing S09 slices")
    parser.add_argument("--details", action="store_true", help="sample index, offsets, E, best gap, extra, scores and hit")
    run(parser.parse_args())
