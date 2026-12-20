"""T03. How many caller labels does overlap order alone reproduce?

The rule is from #159: within a file, by start then row order, a call gets 1
when no earlier call is still active, otherwise one more than the highest
active label. Touching endpoints count as active.
"""
import argparse
import csv
import hashlib
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

# source: (file column, label column, start column, highest gap column)
COLUMNS = {"dominica": ("REC", "Whale", "TsTo", 28), "birth": ("Recording", "SegmentWhale", "TfS", 39)}
NS = Decimal("1e-9")
HASHES = {
    "dominica": "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2",
    "birth": "a5be2fc8c5f35efd3b5f815de7c9fcd4791e1e1e1e7eda8c116e399372f1e5b7",
}


def reproduced(source, path, round_ns):
    if hashlib.sha256(path.read_bytes()).hexdigest() != HASHES[source]:
        raise ValueError(f"{path.name} differs from the release in SOURCES.md")
    rec, label, at, n = COLUMNS[source]
    files = defaultdict(list)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for i, row in enumerate(csv.DictReader(stream)):
            gaps = [Decimal(row[f"ICI{k}"]) for k in range(1, n + 1)]
            if round_ns:
                gaps = [g.quantize(NS) for g in gaps]
            start = Decimal(row[at])
            files[row[rec]].append((start, i, start + sum(gaps), row[label]))
    hits = total = 0
    for calls in files.values():
        active = []
        for start, _, end, given in sorted(calls):
            active = [(e, lab) for e, lab in active if e >= start]
            lab = 1 + max((lab for _, lab in active), default=0)
            hits += str(lab) == given
            total += 1
            active.append((end, lab))
    return hits, total


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in COLUMNS:
        parser.add_argument("--" + key, type=Path, metavar="CSV")
    args = vars(parser.parse_args())
    if not any(args.values()):
        parser.error("Provide at least one source. See experiments/README.md")
    for name, file in args.items():
        if file:
            for round_ns in (False, True):
                hits, total = reproduced(name, file, round_ns)
                print(f"{name}: {hits}/{total} labels reproduced, gaps {'rounded to 1 ns' if round_ns else 'as released'}")
