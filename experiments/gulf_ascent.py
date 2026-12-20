"""T-174. Hold out entire Norwegian pairs and transfer to the plotted SWSS trio."""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
import hashlib
from io import BytesIO
from pathlib import Path

import numpy as np
from PIL import Image
from pypdf import PdfReader
import rdata
from scipy.optimize import minimize
from scipy.special import expit

NOR = "aba021b76f73f759ac98bc435e85faaca4320812a3526502917365b6cbdbd7b8"
GULF = "d63abe59950191c69c88b3d9500b35614ffcc755d3626155e0e7b362204ed8e3"
FIG = "9502e0911167d043dd2e4a719bbc9123f0108d2c0b50a43028877f582d7ba528"
PAIRS = ["241a 241b", "244a 245a", "255b 255c", "259a 259b"]
MIN = 60000


@dataclass
class Tag:
    tag: str
    time: np.ndarray  # ms from epoch or local midnight on the plot
    source: np.ndarray
    depth: np.ndarray
    buzz: np.ndarray
    exposure: np.ndarray
    ok: np.ndarray


def check(data, sha):
    if hashlib.sha256(data).hexdigest() != sha:
        raise ValueError(f"Expected {sha}")


def norway(path):
    check(path.read_bytes(), NOR)
    raw = rdata.read_rda(path)
    m = raw["mtab"]
    m["row"] = np.arange(1, len(m)+1)
    m["exp"] = raw["fitBool_exposures"]
    m["ok"] = raw["fitBool_baseline"] | raw["fitBool_exposures"]
    out = {}
    for pair in PAIRS:
        group = []
        for name in pair.split():
            f = m[m.ind == "sw19_"+name].sort_values("datetime")
            t = np.rint(f.datetime.to_numpy()*1000).astype(np.int64)
            assert len(t) and np.all(np.diff(t) == MIN)
            d, y = f[["depth_first", "BUZZ_pres"]].to_numpy(dtype=float, na_value=np.nan).T
            group.append(Tag(name, t, f.row.to_numpy(), d, y, f.exp.to_numpy(bool),
                             f.ok.to_numpy(bool)))
        out[pair[:3]] = group
    return out


def triangles(gray):
    # Black outline from the isolated symbol centered at x=254, y=170.
    # Exact positions in a 15 x 12 box. Luminance rejects chromatic JPEG fringes.
    ink = gray < 45
    score = np.zeros(ink.shape, dtype=np.uint8)
    for dy, radius in enumerate([0, 1, 1, 2, 3, 3, 4, 4, 5, 6, 6, 7], -6):
        columns = range(-7, 8) if dy == 5 else {-radius, radius}
        for dx in columns:
            score += np.roll(ink, (-dy, -dx), (0, 1))
    score += np.roll(ink, (-3, 5), (0, 1))
    return score >= 31  # 31 / 37 outline pixels. No search near the image edges.


def gulf(path, manual=None, offset=0, verbose=False):
    check(path.read_bytes(), GULF)
    page = PdfReader(path).pages[127]
    data = page["/Resources"]["/XObject"]["/Im12"].get_data()
    check(data, FIG)
    im = Image.open(BytesIO(data))
    dots = triangles(np.asarray(im.convert("L")))
    rgb = np.asarray(im, dtype=int)
    r, g, b = rgb.transpose(2, 0, 1)
    # Colored trajectory, suppress green exposure lines and grey grid.
    trace = (np.ptp(rgb, axis=2) > 55) & ~((g > r+55) & (g > b+55))
    hand = manual.read_text().splitlines() if manual else None
    tags = []
    for k, (name, zero, first, last) in enumerate([
            ("top", 68, 156, 1085), ("middle", 334, 174, 1085),
            ("bottom", 600, 278, 1082)]):
        # 11:00 and 15:00 ticks, inclusive full minutes only.
        scale = (966-249)/240
        t = np.arange(600, 960)
        x = np.rint(249+(t-660)*scale).astype(int)
        use = (x >= first) & (x <= last)
        t, x = t[use], x[use]
        depth = []
        for col in x:
            y = np.flatnonzero(trace[zero-2:zero+185, col])-2
            depth.append(4*np.median(y) if len(y) else np.nan)
        _, centers = np.nonzero(dots[zero+20:zero+185, first:last+1])
        centers = np.unique(centers+first)
        if hand:
            read = np.fromstring(hand[k], dtype=int, sep=" ")
            diff = abs(centers[:, None]-read)
            print(name, "hand nearby / total", (diff.min(0) <= 3).sum(), len(read),
                  "machine nearby / total", (diff.min(1) <= 3).sum(), len(centers))
            centers = read
        marks = 660+(centers-249)/scale+offset
        y = np.isin(t, np.floor(marks)).astype(float)
        if verbose:
            print(name, "plot span, columns with symbols, marked min, gaps",
                  t[0], t[-1], len(centers), int(y.sum()), np.isnan(depth).sum())
        tags.append(Tag(name, t*MIN, t, np.array(depth), y, (t >= 736) & (t < 860),
                        np.ones(len(t), dtype=bool)))
    return tags
