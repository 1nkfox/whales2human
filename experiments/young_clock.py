"""T-238. Compare tag file time with Tønnesen et al. (2018), Fig. 1a."""
import csv
import hashlib
import sys
from pathlib import Path

import numpy as np
import pymupdf
from scipy.io import loadmat


def pinned(path, digest):
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(path.name)
    return path


def main(root):
    pdf = pinned(root / "T18.pdf", "01387e071c0ba05f8888f8b0b9d69d581d850291fb56a184e8ef9ebfa49ea0cf")
    tag = pinned(root / "S06/sw16_133bprh13.mat",
                 "83efd20d38baf9c3dd0131ffb616bd80c40177200eba8d43f29887a542768cd3")
    calls = pinned(root / "dialogues.csv",
                   "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2")
    with pymupdf.open(pdf) as doc:
        paths = [d for d in doc[3].get_drawings()
                 if 55 <= d["rect"].y0 < 115 and d["rect"].x0 > 210 and d["color"]]
    # Manually located axes in PDF points. 0 and 4 hours, 0 and 400 m.
    def seconds(x):
        return (x - 217.895) * 14400 / (421.761 - 217.895)

    curve = max(paths, key=lambda d: len(d["items"]))["items"]
    if not all(v[0] in ("l", "c") for v in curve):
        raise ValueError("Check depth path")
    # Use the end of each straight or cubic segment, never the control points.
    times = seconds(np.array([v[-1].x for v in curve]))
    depth = (np.array([v[-1].y for v in curve]) - 61.794) * 400 / (115.588 - 61.794)
    bars = [(seconds(d["rect"].x0), seconds(d["rect"].x1)) for d in paths
            if np.allclose(d["color"], (.75, 0, .75), atol=.01)]
    data = loadmat(tag, variable_names=["p", "fs"], squeeze_me=True)
    p, fs = data["p"], data["fs"]
    deep = depth > 10
    offsets = np.arange(20000, 26001) / 10
    def error(offset):
        u = (times[deep] + offset) * fs
        i = np.floor(u).astype(int)
        estimate = p[i] + (u - i) * (p[i+1] - p[i])
        return np.mean(abs(estimate - depth[deep]))
    origin = min(offsets, key=error)
    print(len(curve), "vertices after start,", sum(deep), "deep,", len(bars), "bars")
    print(f"Origin {origin:.1f} s, end {times[-1]+origin:.1f} s, MAE {error(origin):.3f} m")
    with calls.open(encoding="utf-8", newline="") as f:
        starts = [(i, float(r["TsTo"])) for i, r in enumerate(csv.DictReader(f), 2)
                  if r["REC"].startswith("sw133b")]
    for shift in (0, -60, -30, 30, 60):
        missed = [i for i, t in starts if not any(a-1 <= t+shift-origin <= b+1 for a, b in bars)]
        print(f"shift {shift:+d} s, {len(starts)-len(missed)}/{len(starts)} in bars")
        if shift == 0:
            print("outside by S01 line", missed)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
