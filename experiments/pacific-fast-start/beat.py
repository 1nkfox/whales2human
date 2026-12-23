#!/usr/bin/env python3
"""Machines keep a beat, whales do not. For the sound saved around each call: the share of clicks that
have another click one fixed time later, for the best time between 1.2 and 12 s.

    python3 beat.py DIRECTORY_WITH_SAVED_SOUND beat.csv
"""
import csv, os, sys
from multiprocessing import Pool
import numpy as np, soundfile as sf
import scan as m

LOUD, FIRST, LAST, WITHIN = 14.0, 1.2, 12.0, .0025     # dB, s, s, s


def beat(T):
    """Best share and its time. T: times of the loud clicks."""
    if len(T) < 2: return 0.0, 0.0
    D = np.sort((T[None] - T[:, None])[np.triu_indices(len(T), 1)]); D = D[(D >= FIRST) & (D <= LAST)]
    if not len(D): return 0.0, 0.0
    i = int(np.argmax(np.searchsorted(D, D + 2 * WITHIN) - np.arange(len(D)))); lag = D[i] + WITHIN; U = T[T <= T[-1] - lag]
    j = np.searchsorted(T, U + lag - WITHIN); return float((T[j] <= U + lag + WITHIN).mean()), float(lag)


def one(path):
    x, _ = sf.read(path, dtype="float32"); t, s = m.clicks(m.sosfilt(m.BAND, x).astype("f4")); T = t[s >= LOUD]
    share, lag = beat(T); file, at = os.path.basename(path)[:-5].rsplit("_", 1); return dict(file=file, at_s=at, loud=len(T), beat=round(share, 3), beat_s=round(lag, 3))


if __name__ == "__main__":
    m.warm(); F = sorted(os.path.join(sys.argv[1], f) for f in os.listdir(sys.argv[1]) if f.endswith(".flac"))
    done = {(r["file"], r["at_s"]): r for r in csv.DictReader(open(sys.argv[2]))} if os.path.exists(sys.argv[2]) else {}
    new = [f for f in F if tuple(os.path.basename(f)[:-5].rsplit("_", 1)) not in done]
    with Pool(int(os.environ.get("PROCESSES", 3))) as p: R = list(done.values()) + p.map(one, new)
    with open(sys.argv[2], "w", newline="") as f:
        w = csv.DictWriter(f, ["file", "at_s", "loud", "beat", "beat_s"], lineterminator="\n"); w.writeheader(); w.writerows(sorted(R, key=lambda r: (r["file"], float(r["at_s"]))))
    print(len(R), "calls,", sum(float(r["beat"]) >= .15 for r in R), "on a beat")
