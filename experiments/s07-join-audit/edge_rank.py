"""S07J artefact check 3c (exploratory, threshold-free crop-edge test, added after
the Phase 1 outcome): is the envelope at the inferred crop edges (0.5 s and
end - 0.5 s, max within +-5 ms) higher than at 36 displaced positions (+-25..450 ms)?
A weak coda hidden by a loud click elsewhere would still rank high here.

usage: python -I edge_rank.py S07_DIR OUT.csv
"""
import csv
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s07j_common import PAD, envelopes

S07, OUT = sys.argv[1:3]


def one(c):
    x, fs = sf.read(f"{S07}/{c}.wav", always_2d=True)
    e = envelopes(x, fs, 0.5).max(axis=1)
    dur = len(e) / fs
    w = int(0.005 * fs)

    def v(t):
        i = int(round(t * fs))
        lo, hi = max(0, i - w), min(len(e), i + w + 1)
        return float(e[lo:hi].max()) if hi > lo else np.nan

    disp = [s * k * 0.025 for k in range(1, 19) for s in (-1, 1)]
    out = dict(clip=c, fs=fs, ch=x.shape[1])
    for name, t0 in (("start", PAD), ("end", dur - PAD)):
        ev = v(t0)
        dv = [v(t0 + o) for o in disp if 0.0 <= t0 + o <= dur]
        dv = [u for u in dv if u == u]
        out[name + "_rank"] = round((sum(u < ev for u in dv) + 0.5 * sum(u == ev for u in dv)) / len(dv), 4)
        out[name + "_db"] = round(10 * np.log10(ev), 2)
    return out


if __name__ == "__main__":
    clips = list(range(1, 1502))
    with ProcessPoolExecutor(max_workers=3) as ex:
        res = list(ex.map(one, clips, chunksize=16))
    with open(OUT, "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(res[0]))
        wr.writeheader()
        wr.writerows(res)
    print("clips", len(res))
