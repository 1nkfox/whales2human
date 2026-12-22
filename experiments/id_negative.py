"""Measure pre-coda background and incremental profile accuracy for #1412."""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path
import runpy
import sys

import numpy as np


def background(x):
    frames = x[2205:15435].reshape(30, 441) / 32768.
    frames -= frames.mean(axis=1, keepdims=True)
    rms = np.sqrt(np.mean(frames**2, axis=1))
    power = abs(np.fft.rfft(frames * np.hanning(441)))**2
    # 100 Hz per FFT bin, omit exactly 20 kHz.
    bands = power[:, 20:200].reshape(30, 6, 30).sum(axis=2)
    total = bands.sum(axis=1, keepdims=True)
    fractions = np.divide(bands, total, out=np.zeros_like(bands), where=total > 0)
    features = np.log(np.maximum(1e-12, np.c_[rms, fractions]))
    quiet = np.argsort(rms, kind="stable")[:15]
    return np.median(features[quiet], axis=0), np.median(features, axis=0), sum(rms == 0)


def compare(parent, features):
    g = parent["g"]
    rhythm, profile = g["rhythm"], parent["profile"]
    models = [features, rhythm, np.c_[rhythm, features], np.c_[rhythm, profile],
              np.c_[rhythm, features, profile]]
    scores = np.array([g["evaluate"](x) for x in models])
    print("errors: date n B R RB RP RBP")
    for day, row in zip(g["score_days"], scores.T):
        n = sum((g["days"] == day) & g["keep"])
        print(day, n, *np.rint(n*(1-row)).astype(int))
    print("means", *scores.mean(axis=1))
    print("omitted date, RB-R, RBP-RB, RP-R")
    for day in [None] + sorted(set(g["days"])):
        if day is None:
            r, rb, rp, rbp = scores.mean(axis=1)[1:]
        else:
            r, rb, rp, rbp = [parent["refit"](x, day) for x in models[1:]]
        print(day, rb-r, rbp-rb, rp-r)


if __name__ == "__main__":
    pulse = Path(sys.argv.pop(3))
    assert sha256(pulse.read_bytes()).hexdigest() == (
        "fc08fe9500aa6a4cb396340703cd7e09c65844794589035b309c1663a47b5e5e")
    with redirect_stdout(StringIO()):
        parent = runpy.run_path(str(pulse))
    g = parent["g"]
    assert g["support"] == (190, 4, 6) and len(g["labels"]) == 231
    assert len(set(g["days"])) == 9
    quiet, all_frames, silent = map(np.array, zip(*(background(g["audio"][i])
                                                   for i in g["idx"])))
    print("silent frames total and scored", silent.sum(), silent[g["keep"]].sum())
    for name, features in [("quiet", quiet), ("all", all_frames)]:
        print(name)
        compare(parent, features)
