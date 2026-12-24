#!/usr/bin/env python3
"""Is it a sperm whale's call? Four checks on the sound saved around each listed call.

beat   share of the loud clicks that have another click one fixed time later, for the best time between 1.2
       and 12 s. Machines keep a beat, whales do not.
clean  share of the sound inside the call that lies in its clicks.
low    energy of the clicks at 0.3 to 1.5 kHz over that at 1.8 to 4.8 kHz, dB. High when the mooring knocks or strums.
high   how far the clicks stand out of the noise at 3 to 4.8 kHz, dB, and mid, the same at 1.3 to 2.8 kHz.
       Humpbacks and others make pulses that fade above 3 kHz, sperm whales do not.

    python3 beat.py SCAN_DIRECTORY DIRECTORY_WITH_SAVED_SOUND beat.csv
"""
import csv, glob, json, os, sys
from multiprocessing import Pool
import numpy as np, soundfile as sf
import scan as m

LOUD, FIRST, LAST, WITHIN = 14.0, 1.2, 12.0, .0025     # dB, s, s, s
DEEP, MID, HIGH = (m.butter(4, b, btype="band", fs=m.FS, output="sos") for b in ([300, 1500], [1300, 2800], [3000, 4800]))
FIELDS = ["file", "at_s", "loud", "beat", "beat_s", "clean", "low_db", "mid_db", "high_db"]


def beat(T):
    """Best share and its time. T: times of the loud clicks."""
    if len(T) < 2: return 0.0, 0.0
    D = np.sort((T[None] - T[:, None])[np.triu_indices(len(T), 1)]); D = D[(D >= FIRST) & (D <= LAST)]
    if not len(D): return 0.0, 0.0
    i = int(np.argmax(np.searchsorted(D, D + 2 * WITHIN) - np.arange(len(D)))); lag = D[i] + WITHIN; U = T[T <= T[-1] - lag]
    j = np.searchsorted(T, U + lag - WITHIN); return float((T[j] <= U + lag + WITHIN).mean()), float(lag)


def clean(y, T):
    """Share of the energy above 1.5 times the median that lies 4 ms before to 16 ms after the clicks T."""
    s = lambda u: max(0, int(round(u * m.FS))); e = m.smooth_energy(y, 6).astype("f8"); e = np.maximum(e - 1.5 * np.median(e[s(T[0] - 1):s(T[-1] + 1)]), 0)
    own = np.zeros(len(e), bool)
    for u in T: own[s(u - .004):s(u + .016)] = True
    a, b = s(T[0] - .03), s(T[-1] + .03); return float(e[a:b][own[a:b]].sum() / max(e[a:b].sum(), 1e-20))


def low(x, y, T):
    """Energy from 10 ms before to 20 ms after the clicks, less the noise, low band over click band, dB."""
    s = lambda u: max(0, int(round(u * m.FS))); out = []
    for p in (m.sosfilt(DEEP, x) ** 2, y.astype("f8") ** 2):
        noise = np.median(p[s(T[0] - 1):s(T[-1] + 1)]) / .455; out.append(sum(max(p[s(u - .01):s(u + .02)].sum() - 300 * noise, 0) for u in T))
    return float(10 * np.log10(out[0] / max(out[1], 1e-20) + 1e-3))


def above(x, T, band):
    """Energy from 4 ms before to 16 ms after a click over that of the noise alone, less one, mean of the clicks, dB."""
    s = lambda u: max(0, int(round(u * m.FS))); p = m.sosfilt(band, x) ** 2; noise = np.median(p[s(T[0] - 1):s(T[-1] + 1)]) / .455
    return float(10 * np.log10(max(np.mean([p[s(u - .004):s(u + .016)].sum() for u in T]) / (200 * noise) - 1, 1e-3)))


def one(job):
    path, gaps = job; x, _ = sf.read(path, dtype="float32"); y = m.sosfilt(m.BAND, x).astype("f4"); t, s = m.clicks(y); share, lag = beat(t[s >= LOUD])
    file, at = os.path.basename(path)[:-5].rsplit("_", 1); a = float(at); T = min(m.REACH, a % (m.BLOCK / m.FS)) + np.r_[0, np.cumsum(gaps)] / 1e3; T += t[np.argmin(abs(t - T[0]))] - T[0]
    return dict(file=file, at_s=at, loud=int((s >= LOUD).sum()), beat=round(share, 3), beat_s=round(lag, 3), clean=round(clean(y, T), 3), low_db=round(low(x, y, T), 1),
                mid_db=round(above(x, T, MID), 1), high_db=round(above(x, T, HIGH), 1))


def main(scan, sound, table):
    G = {(os.path.basename(J["file"]).split(".")[0], f"{c['at']:.2f}"): c["gaps"] for f in glob.glob(os.path.join(scan, "*", "*.json")) for J in [json.load(open(f))] for c in J["calls"]}
    done = {(r["file"], r["at_s"]): r for r in csv.DictReader(open(table))} if os.path.exists(table) else {}
    F = [(os.path.join(sound, f), G[k]) for f in sorted(os.listdir(sound)) if f.endswith(".flac") for k in [tuple(f[:-5].rsplit("_", 1))] if k in G and k not in done]
    with Pool(int(os.environ.get("PROCESSES", 3))) as p: R = list(done.values()) + p.map(one, F)
    with open(table, "w", newline="") as f:
        w = csv.DictWriter(f, FIELDS, lineterminator="\n"); w.writeheader(); w.writerows(sorted(R, key=lambda r: (r["file"], float(r["at_s"]))))
    print(len(R), "calls,", sum(float(r["beat"]) >= .15 for r in R), "on a beat,", sum(float(r["clean"]) < .6 for r in R), "not clean,", sum(float(r["low_db"]) >= 12 for r in R), "knocks,",
          sum(float(r["high_db"]) < 4 or float(r["mid_db"]) - float(r["high_db"]) > 7 for r in R), "faint above 3 kHz")


if __name__ == "__main__":
    m.warm(); main(*sys.argv[1:4])
