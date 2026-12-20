"""W03. Recompute the association from the 19 coded opportunities.

The two thresholds were inspected in the discovery data. This is a replay.
The acoustic assignments and margins are inputs, not inferred by this script.
"""
import csv
from collections import defaultdict
from itertools import product
from pathlib import Path
from statistics import mean


def compare(rows, cutoff):
    blocks = defaultdict(list)
    for row in rows:
        blocks[row["recording"]].append((float(row["lag_ms"]) <= cutoff, int(row["both_split"])))
    rotations = []
    for group in blocks.values():
        hits = [sum(close * group[(i-shift) % len(group)][1]
                    for i, (close, _) in enumerate(group))
                for shift in range(len(group))]
        rotations.append(hits)
    scores = list(map(sum, product(*rotations)))
    near = sum(close for group in blocks.values() for close, _ in group)
    total = sum(int(r["both_split"]) for r in rows)
    print(f"Within {cutoff} ms: {scores[0]}/{near}, farther: {total-scores[0]}/{len(rows)-near}")
    if cutoff == 250:
        print(f"Same-file rotations: {mean(scores):.2f} expected. "
              f"{sum(x >= scores[0] for x in scores)}/{len(scores)} as high.")


if __name__ == "__main__":
    with Path(__file__).with_name("paired-starts.csv").open(newline="", encoding="utf-8") as f:
        pairs = list(csv.DictReader(f))
    for ms in (250, 300):
        compare(pairs, ms)
    for pair in pairs:
        if int(pair["both_split"]):
            print(f"{pair['date']} {pair['earlier']}/{pair['later']}: "
                  f"later start minus earlier second click {float(pair['margin_ms']):+.1f} ms")
