"""Check whether an undated trio in LATTE can be joined to the Gulf panels."""
import hashlib
from itertools import permutations
from pathlib import Path
import sys

import numpy as np
import pymupdf

from . import trio_choice

LATTE = "764f42ccabc5e98badad5d228d0218704b97c6f7f75de16ca23ab0a7522da963"
SWSS = "d63abe59950191c69c88b3d9500b35614ffcc755d3626155e0e7b362204ed8e3"
TIMES = np.arange(2450, 43695, 3)
CLOCK = np.arange(675, 931)*60
TRAIN = CLOCK <= 795*60
PANELS = ("top", "mid", "low")


def plots(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == LATTE
    with pymupdf.open(path) as doc:
        page = doc[378]
        assert [x[4] for x in page.get_text("words")[23:26]] == ["dAB", "dBC", "dAC"]
        dots = page.get_drawings()
    # Black, red, green in each rotated panel. Red depth B has the full
    # grid. Infer pixel-to-time from its extrema, check against ticks.
    out = np.full((6, len(TIMES)), np.nan)
    residual = []
    for mark in dots:
        if mark["type"] != "f":
            continue
        x1, y1, x2, y2 = mark["rect"]
        x, y = (x1+x2)/2, (y1+y2)/2
        distance = x > 280
        red, green, _ = mark["fill"]
        line = 3*int(distance) + (1 if red else 2 if green else 0)
        i = round((569.941-y)/(569.941-165.157)*(len(TIMES)-1))
        assert 0 <= i < len(TIMES) and np.isnan(out[line, i])
        t = 10000 + (495.850-y)*30000/(495.850-201.411)
        residual.append(abs(t-TIMES[i]))
        out[line, i] = ((421.353-x)*3000/(421.353-286.645) if distance else
                        (x-93.548)*800/(262.416-93.548))
    print("tick error s", max(residual))
    for k, row in zip(("A", "B", "C", "AB", "BC", "AC"), out):
        print(k, np.isfinite(row).sum(), np.round(np.nanpercentile(row, [0, 25, 50, 75, 100]), 2))
    print("means", np.round(np.nanmean(out, axis=1), 2))
    assert max(residual) < 1.5
    return out


def audit(arr):
    ranges = arr[3:].copy()
    for i, (a, b) in enumerate(((0, 1), (1, 2), (0, 2))):
        dz = abs(arr[a]-arr[b])
        bad = dz > ranges[i]+20
        print("vertical contradictions", i, bad.sum())
        ranges[i, bad | ~np.isfinite(dz)] = np.nan
    common = np.isfinite(ranges).all(axis=0)
    bad = 2*np.max(ranges, axis=0) > np.sum(ranges, axis=0)+20
    print("all ranges, triangle contradictions", common.sum(), bad.sum())
    ranges[:, bad] = np.nan
    return ranges


def align(arr, gulf):
    # Offset is local seconds minus report seconds. A three-second grid
    # fixes the phase at the first simultaneous dot for minute boundaries.
    offsets = np.arange(CLOCK[0]-TIMES[0], CLOCK[-1]-TIMES[-1]-1, -3)
    idx = (CLOCK[None, :]-offsets[:, None]-TIMES[0])//3
    target = np.array([[gulf[s][t][0] for t in CLOCK] for s in PANELS])
    errors = abs(target[:, None, None, :]-arr[None, :3, idx])
    stats = []
    for mask in (TRAIN, ~TRAIN):
        e = errors[..., mask]
        count = np.isfinite(e).sum(-1)
        stats.append((count, np.nanmean(e, axis=-1)))
    perms = list(permutations(range(3)))
    fits = np.stack([stats[0][1][range(3), p].mean(0) for p in perms])
    k, i = np.unravel_index(fits.argmin(), fits.shape)
    rival = fits.copy()
    rival[k, abs(offsets-offsets[i]) < 300] = np.inf
    q, j = np.unravel_index(rival.argmin(), rival.shape)
    def inspect(label, m, n):
        print(label, "panels", perms[m], "local minus LATTE", offsets[n])
        scores = []
        for count, loss in stats:
            numbers = count[range(3), perms[m], n]
            cost = loss[range(3), perms[m], n]
            print("  pairs", numbers, "MAE", cost.round(3), "pooled",
                  round(np.average(cost, weights=numbers), 3))
            scores.append((numbers, cost))
        return scores
    best, other = inspect("selected", k, i), inspect("runner", q, j)
    def validation(v):
        numbers, cost = v[1]
        return np.average(cost, weights=numbers)
    ok = (all(min(n) >= 100 and max(loss) < 25 for n, loss in best)
          and validation(other)-validation(best) >= 10)
    print("eligible", ok)
    return (perms[k], int(offsets[i])) if ok else None


def main(root):
    path = root/"swss.pdf"
    assert hashlib.sha256(path.read_bytes()).hexdigest() == SWSS
    arr = plots(root/"latte.pdf")
    ranges = audit(arr)
    g = trio_choice.gulf(path)
    matched = align(arr, g)
    if matched is None:
        return


if __name__ == "__main__":
    main(Path(sys.argv[1]))
