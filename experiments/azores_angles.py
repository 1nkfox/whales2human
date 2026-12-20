"""Azores 2010. Check wearer clocks before forecasting a break in diving."""
from collections import Counter
import hashlib
from pathlib import Path
import sys
from typing import NamedTuple

import numpy as np
from pypdf import PdfReader


class Panel(NamedTuple):
    tag: str
    x: int
    top: int
    bottom: int
    scale: int
    zero: int
    end: int
    minutes: int


PANELS = [
    Panel("211b", 88, 33, 193, 222, 12, 791, 884),
    Panel("222a", 797, 33, 198, 483, 99, 474, 374),
    Panel("222b", 88, 262, 422, 200, 186, 790, 908),
    Panel("226a", 797, 262, 426, 168, 273, 1055, 1023),
    Panel("228a", 88, 490, 650, 150, 360, 1265, 1193),
]
SHA = "0c24f8835adbbc5a5c73762085f49cc46cf619824b666e0412337443b8b694e4"
STEP = 60 / 52.8


def load(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Check SDU version")
    images = [np.asarray(k.image.convert("RGB"), int) for k in PdfReader(path).pages[5].images]
    a, d = sorted(images, key=len, reverse=True)
    assert a.shape == (733, 1403, 3) and d.shape == (677, 1403, 3)
    return a, d


def groups(columns, gap):
    if len(columns):
        yield from np.split(columns, np.flatnonzero(np.diff(columns) > gap+1)+1)


def centers(mask, count, x0, step):
    cols = np.flatnonzero(mask.sum(axis=0) >= count)
    return np.array([((g[0]+g[-1])/2-x0)*step for g in groups(cols, 2)])


def orange(image):
    r, g, b = image.transpose(2, 0, 1)
    return (r-b > 100) & (r-g > 45)


def wearer(a, d, p):
    s = orange(a[p.top:p.bottom+1])
    s[:, :p.x] = False
    s[:, p.x+601:] = False
    y = orange(d[p.zero-5:p.zero+81])
    y[:, :104] = False
    y[:, p.end:] = False
    return centers(s, 3, p.x, 60/p.scale), centers(y, 3, 104, STEP)


def match(u, v):
    # Earliest compatible partner, consuming each cluster at most once.
    i = j = 0
    delta = []
    while i < len(u) and j < len(v):
        if u[i] < v[j]-10:
            i += 1
        elif v[j] < u[i]-10:
            j += 1
        else:
            delta.append(round(float(u[i]-v[j]), 2))
            i += 1
            j += 1
    return delta


def clock(a, d):
    total = np.zeros(5, int)
    keep = []
    for p in PANELS:
        u, v = wearer(a, d, p)
        trials = [match(times, v) for times in (u, u*5-30, u*5+30, u*5)]
        counts = [len(u), *map(len, trials)]
        total += counts
        print(p.tag, "orange figures 1, 2", len(u), len(v),
              "literal, early, late, x5", *counts[1:], "differences", trials[-1])
        if len(u) and 2*counts[-1] >= len(u):
            keep.append(p)
    n = total[0]
    print("totals", total.tolist(), "per tag pass", [p.tag for p in keep])
    if total[-1] < .7*n or total[-1]-max(total[1:-1]) < .2*n:
        raise ValueError("No pooled clock")
    return keep


if __name__ == "__main__":
    angles, profiles = load(Path(sys.argv[1]))
    selected = clock(angles, profiles)
