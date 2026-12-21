"""T-563. Sign of the next change in a three-gap span, in figure columns."""
import argparse
from bisect import bisect_right
from collections import Counter
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sparring_tempo import PLOTS, read


def change(x, j):
    return int(x[j] - 2*x[j-3] + x[j-6])


def classify(a, b, j, ms):
    def valid(x, left, right):
        gaps = np.diff(x[left:right+1]) * ms
        return left >= 0 and np.all((50 <= gaps) & (gaps <= 600))

    i = bisect_right(a, b[j] - 1 - 100/ms) - 1
    if not valid(b, j-6, j):
        return "B_history", ()
    if i < 0 or (b[j] - a[i] + 1)*ms > 600:
        return "A_age", ()
    if not valid(a, i-6, i):
        return "A_history", ()
    cue, own = change(a, i), change(b, j)
    history = (i+1, cue, own)
    if abs(own) <= 2:
        return "B_unclear", history
    if abs(cue) <= 2:
        return "A_unclear", history
    if j+3 >= len(b):
        return "no_third", history
    if not valid(b, j, j+3):
        return "target_gap", history
    target = change(b, j+3)
    return ("score" if abs(target) > 2 else "ambiguous"), (*history, target)


def summarize(rows):
    # Return counts. Each other cue position occurs once under nonzero rotations.
    n = len(rows)
    hits = reverse = disagree = 0
    for j, i, cue, own, y in rows:
        hits += cue*y > 0
        reverse += own*y < 0
        disagree += cue*own > 0
    rotated = (sum(c*y > 0 for _, _, c, _, _ in rows for *_, y in rows)
               - hits) / (n-1) if n > 1 else float("nan") if n else 0
    return np.array([n, hits, reverse, n-reverse, disagree, rotated])


def run(path, details):
    plots = read(path)
    for scene, tracks in plots.items():
        _, _, (x0, t0), (x1, t1), _ = PLOTS[scene]
        ms = 1000*(t1-t0)/(x1-x0)
        total = np.zeros(6)
        sparse = np.zeros(6)
        counts = Counter()
        for name, other in (("Ali", "Daren"), ("Daren", "Ali")):
            rows, disjoint = [], []
            for j in range(len(tracks[name])):
                status, fields = classify(tracks[other], tracks[name], j, ms)
                if details:
                    print("stem", scene, name, j+1, status, *fields)
                counts[status] += 1
                if status == "score":
                    row = (j+1, *fields)
                    rows.append(row)
                    if not disjoint or j+1 >= disjoint[-1][0]+3:
                        disjoint.append(row)
            print(scene, name, len(tracks[name]), "N hits reverse continue disagree rotation",
                  *summarize(rows), "A endpoints", len({r[1] for r in rows}))
            total += summarize(rows)
            sparse += summarize(disjoint)
        print(scene, dict(counts))
        print(scene, "total", *total, "disjoint", *sparse)
        n, hits = total[:2]
        unknown = counts["ambiguous"]
        if n:
            print(scene, "accuracy", total[[1, 2, 3, 5]]/n,
                  "bounds", hits/(n+unknown), (hits+unknown)/(n+unknown))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", type=Path)
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    run(args.paper, args.rows)
