"""T-180. Check tag bars against deployment clocks before testing bout ends."""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
import hashlib
from io import BytesIO
import logging
from pathlib import Path

import numpy as np
from PIL import Image
from pypdf import PdfReader

H = "2ac583b3daf12801f219753bdebdc572f39524a7354894a5c5e0f49c2aa64669"
M = "3a0621d8abd590db467b40229a243eba8f4c9ee70bb5c5c414ccc4322e15b016"
# Nonempty bars, top to bottom. Omit blank 206a (no green coverage).
TAGS = """207a 206c 202a 201b 197b 197a 173b 167a 165b 165a 164a 163a 162a
156a 254c 254b 254a 253a 249a 248a 240c 240a 239b 239a 238b 238a 237a 235c
209c 208b 204 200""".split()
# Miller Table 1, local minutes extended past midnight.
FIELD = {"254a": (613, 1305), "254b": (628, 1372), "254c": (634, 1376),
         "165a": (815, 1819), "165b": (818, 1805)}
WARD = {"254a": 669, "254b": 628, "254c": 634, "165a": 966}
PHASE = {"254": (736, 860), "165": (1021, 1141)}
STEP = 23*60/(909-201)  # 09 through next 08


def time(x):
    return 540+(x-201)*STEP


def read(path, expected, page, key):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"Check release {expected}")
    obj = PdfReader(path).pages[page-1]["/Resources"]["/XObject"][key]
    return Image.open(BytesIO(obj.get_data()))


def runs(mask):
    change = np.diff(np.r_[0, mask, 0].astype(int))
    return list(zip(np.where(change == 1)[0], np.where(change == -1)[0]-1))


@dataclass
class Bar:
    lo: int
    hi: int
    on: list

    def cue(self):
        flag = np.zeros(self.hi-self.lo+1)
        for start, end in self.on:
            if end-start >= 2 and end < self.hi:
                flag[end+1-self.lo] = 1
        return flag


def extract(path, cutoff=80):
    im = read(path, H, 10, "/Im9")
    r, g, b = np.array(im, int).transpose(2, 0, 1)
    green = (g-r > 80) & (g-b > 80)
    ink = np.asarray(im.convert("L")) < cutoff
    rows = runs(green[:, 175:925].sum(axis=1) > 5)
    bars = {}
    for key, (u, v) in zip(TAGS, rows, strict=True):
        x = np.where(green[u:v+1, 175:925])[1]+175
        lo, hi = x.min(), x.max()
        # Choose the scanline with most ink inside each band.
        j = u+np.argmax(ink[u:v+1, lo:hi+1].sum(axis=1))
        on = runs(ink[j] & (np.arange(im.width) >= lo) & (np.arange(im.width) <= hi))
        bars[key] = Bar(lo, hi, on)
    return bars


def clock_gate(bars, path):
    good = []
    for key, (start, end) in FIELD.items():
        tag = bars[key]
        dates = np.array([time(tag.lo), time(tag.hi)])
        error = dates - [start, end]
        print(key, "limits, field residuals, Ward start residual, first ink, periods",
              *dates.round(1), *error.round(1),
              round(dates[0]-WARD[key], 1) if key in WARD else "NA",
              round(time(tag.on[0][0]), 1), len(tag.on))
        if max(abs(error)) <= 15:
            good.append(key)
    # Miller Figure 1. Merge tiny red interruptions at green buzz markers.
    r, g, b = np.array(read(path, M, 6, "/Im0"), int).transpose(2, 0, 1)
    red = (r > 140) & (r > g+80) & (r > b+80)
    spans = []
    for left, right in runs(red[100:440].any(0)):
        if spans and left-spans[-1][1] <= 4:
            spans[-1][1] = right
        else:
            spans.append([left, right])
    assert len(spans) == 5
    ref = 960+(np.array(spans)-126)*240/(714-126)
    on = time(np.array(bars["165b"].on))
    # Compare complete bar sequences starting at each possible bout.
    for delta in [0, -30, 30]:
        errors = [on[i:i+5]+delta-ref for i in range(len(on)-4)]
        best = min(errors, key=lambda a: abs(a).max())
        print("165b offset, max absolute error, edges within 10 min",
              delta, round(abs(best).max(), 2), (abs(best) <= 10).sum())
        if delta == 0:
            print("edge residuals", best.round(1).tolist())
            if abs(best).max() > 10 and "165b" in good:
                good.remove("165b")
    for key in ["165a", "165b"]:
        blocks = time(np.array(bars[key].on))
        print(key, "overlaps with exposure before/after 17:31",
              *[int(np.sum((blocks[:, 0] < end) & (blocks[:, 1] > start)))
                for start, end in [(1021, 1051), (1051, 1141)]])
    print("compatible boundaries and checks", *good)
    return good


if __name__ == "__main__":
    import sys
    logging.getLogger("pypdf").setLevel(logging.ERROR)
    clock_gate(extract(Path(sys.argv[1])), Path(sys.argv[2]))
