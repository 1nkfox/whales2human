"""Does the posture of a calling sperm whale go with the type of its call? See plan.md.

Usage: python3 -I score.py S19A.csv S06_DIR S06_NEW_DIR --count | --planted | --real      (NumPy, SciPy)
"""
import csv
import glob
import re
import sys

import numpy as np
import scipy.io
import scipy.signal as sg

rng = np.random.default_rng(1)
FAULTY = ("106b", "114b", "119b")  # acceleration or compass mirrored, T-1613


def load():
    """bouts of one caller: (tag, start, end, type, posture) with posture = where up is in the frame of the body, 1 s around the middle of the call"""
    calls = {}
    with open(sys.argv[1]) as f:
        r = csv.reader(f)
        next(r)
        for x in r:
            if x[4] == "1.0":
                calls.setdefault(x[0][2:], []).append((float(x[1]), float(x[2]), x[3]))
    bouts = []
    for path in sorted(glob.glob(sys.argv[2] + "/sw*prh*.mat") + glob.glob(sys.argv[3] + "/sw*prh*.mat")):
        t = re.search(r"sw\d\d_(\d+[a-z])", path)[1].lstrip("0")
        if t not in calls or t in FAULTY:
            continue
        m = scipy.io.loadmat(path, variable_names=["Aw", "fs"])
        fs = float(m["fs"].squeeze())
        a = sg.sosfiltfilt(sg.butter(2, .5, fs=fs, output="sos"), np.nan_to_num(m["Aw"].astype(float)), axis=0)
        a /= np.maximum(np.linalg.norm(a, axis=1, keepdims=True), 1e-9)
        c, now = sorted(calls[t]), []
        for x in c + [(1e12, 0, "")]:
            if now and x[0] - now[-1][0] > 120:
                if len(now) >= 6 and len({k for _, _, k in now}) >= 2:
                    i = [min(len(a) - 1, int((s + d / 2) * fs)) for s, d, _ in now]
                    bouts.append((t, np.array([s for s, _, _ in now]), np.array([k for _, _, k in now]), a[i]))
                now = []
            now.append(x)
    return bouts


def tie(types, v):
    """share of the scatter of posture in a bout that goes with the type, slow drift (a line in the order of the calls) taken out"""
    n = len(v)
    X = np.column_stack([np.ones(n), np.arange(n)])
    v = v - X @ np.linalg.lstsq(X, v, rcond=None)[0]
    b = sum((types == k).sum() * (v[types == k].mean(0) ** 2).sum() for k in np.unique(types))
    return b, (v ** 2).sum()


def total(bouts, shift=False):
    b = w = 0
    for _, _, k, v in bouts:
        if shift:
            k = np.roll(k, rng.integers(1, len(k)))
        x, y = tie(k, v)
        b, w = b + x, w + y
    return b / w


if __name__ == "__main__":
    B = load()
    n = sum(len(k) for _, _, k, _ in B)
    print(f"{len(B)} bouts of {len({t for t, *_ in B})} tags, {n} calls, {len({k for *_, q, _ in B for k in q})} types; median turn of the body from call to call {np.median(np.concatenate([np.degrees(np.arccos(np.clip((v[1:] * v[:-1]).sum(1), -1, 1))) for *_, v in B])):.0f} degrees")
    if "--planted" in sys.argv:
        limit = np.quantile([total(B, True) for _ in range(1000)], .975)
        for deg in (0, 5, 10, 15, 20, 30):
            hit = 0
            for _ in range(200):
                C = []
                for t, s, k, v in B:
                    k = np.roll(k, rng.integers(1, len(k)))
                    top = max(np.unique(k), key=lambda q: (k == q).sum())
                    e = np.radians(deg) / 2 * np.where(k == top, 1, -1)
                    c, d = np.cos(e), np.sin(e)
                    C.append((t, s, k, np.column_stack([v[:, 0], c * v[:, 1] - d * v[:, 2], d * v[:, 1] + c * v[:, 2]])))
                hit += total(C) > limit
            print(f"the commonest type {deg} degrees further round than the others: found in {hit / 2:.0f}% of 200 sets")
    if "--real" in sys.argv:
        x, z = total(B), np.array([total(B, True) for _ in range(5000)])
        print(f"THE VOTE: {100 * x:.2f}% of the scatter of posture goes with the type, types moved round {100 * z.mean():.2f}% (97.5% below {100 * np.quantile(z, .975):.2f}), one-sided p {(1 + (z >= x).sum()) / 5001:.4f}")
