"""Recompute the S04 late-energy check from four original FLACs."""
import hashlib
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.ndimage import median_filter, uniform_filter1d
from scipy.signal import butter, find_peaks, sosfiltfilt
from scipy.stats import spearmanr

FS = 60000
HASHES = {
    "a15": "577804ca0c4f31110a7b09d96b04c82d2824ce3c8c4f02a8b3ed37d246fc6048",
    "b19": "9066371a27f38d9aceedba0a9815ae30a6c04ac57f4dcf89d163ae49fe1817c1",
    "a16": "fcffb271eef54456b40434d609c2083ffacc39e36a0ff8e7050b51f1b573ad52",
    "b21": "8ce8a330d56a47679daf59c1a81f8d82de29700bc5ab2c5b61084bb8bf7d4802",
}


def measure(folder, key):
    path = folder / f"sw140{key[0]}_Coda_{key[1:]}.flac"
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != HASHES[key]:
        raise ValueError(f"Unexpected audio for {key}")
    decoded = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-xerror", "-i", "pipe:0", "-f", "f32le", "-"],
        input=raw,
    )
    x = np.frombuffer(decoded, "<f4")
    y = sosfiltfilt(butter(3, [2000, 25000], fs=FS, btype="band", output="sos"), x)
    env = np.sqrt(np.maximum(0, uniform_filter1d(y*y, 3)))
    floor = median_filter(env[:len(env)//60*60].reshape(-1, 60).max(1), 1001)
    p = find_peaks(env, distance=2400)[0]
    p = p[(p > 1700) & (p < len(env)-800)]
    contrast = env[p] / np.maximum(1/32768, floor[p//60])
    keep = contrast > 5
    p = p[keep]
    y = sosfiltfilt(butter(3, [2000, 19500], fs=FS, btype="band", output="sos"), x)
    energy = y[p[:, None] + np.arange(-60, 780)] ** 2
    share = energy[:, 660:720].sum(1) / energy.sum(1)
    return p/FS, contrast[keep], share


def replay(folder, a, b, offset):
    ta, ca, ea = measure(folder, a)
    tb, cb, eb = measure(folder, b)
    print(a, b, "detections", len(ta), len(tb))
    for shift in (-1, 0, 1):
        i, j = np.where(abs(ta[:, None] - (tb + offset + shift)) < .012)
        valid = (np.minimum(ca[i], cb[j]) >= 30) & (np.maximum(ca[i], cb[j]) >= 300)
        i, j = i[valid], j[valid]
        print("shift", shift, "pairs", len(i))
        if shift:
            continue
        higher = ca[i] > cb[j]
        for name, mask in [("pooled", slice(None)), ("A>B", higher), ("A<=B", ~higher)]:
            x, y = ea[i[mask]], eb[j[mask]]
            rho = spearmanr(x, y).statistic if len(x) >= 2 else np.nan
            print(name, len(x), f"{rho:.6f}")


if __name__ == "__main__":
    replay(Path(sys.argv[1]), "a15", "b19", -1.1906833333333111)
    replay(Path(sys.argv[1]), "a16", "b21", 18.274566666666665)
