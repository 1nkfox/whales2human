"""T-392. Reconstruct the published comparison, then forecast on a different clock."""

import argparse
import csv
import hashlib
import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from decimal import Decimal
from itertools import accumulate, groupby
from pathlib import Path

import numpy as np
from scipy.io import loadmat
from scipy.special import expit

DEV = "106a 114b 119b 061b 078a 085a 090b".split()
SPENT = "091a 097a 100a 115b 133b 134a".split()
EXTRA = ["103a"]
S = 10_000_000  # ticks per second in S01
DIALOGUE = "S01/sperm-whale-dialogues.csv"
RETAG = "S14/dswp-2014-2016-retagged-maor-2025.csv"
FLAGS = "S01/ornaments.p"
HASH = {FLAGS: "8e37ba3e6ee9938286cc255be0a5fd07067fd8aa4b0393c8978e9968c1655f1d"}
for manifest in ("inputs.sha256", "recipient-pace.sha256"):
    for line in (Path(__file__).resolve().parents[1] / manifest).read_text().splitlines():
        digest, name = line.split()
        HASH[name] = digest


def checked(root, name):
    path = root / name
    if hashlib.sha256(path.read_bytes()).hexdigest() != HASH[name]:
        raise ValueError(f"Unexpected bytes in {name}")
    return path


@dataclass(frozen=True)
class Call:
    row: int
    rec: str
    role: int
    t: int
    gaps: tuple

    @property
    def tag(self):
        return self.rec[2:6]

    @property
    def clicks(self):
        return tuple(accumulate(self.gaps, initial=self.t))

    @property
    def n(self):
        return len(self.gaps) + 1


def ticks(value):
    return round(Decimal(value) * S)


def read_calls(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for i, r in enumerate(csv.DictReader(stream), 2):
            gaps = tuple(ticks(r[f"ICI{k}"]) for k in range(1, int(r["nClicks"])))
            if any(g <= 0 for g in gaps):
                raise ValueError(f"Invalid gap at row {i}")
            role = int(r["Whale"])
            if r.get("Focal") and (float(r["Focal"]) == 1) != (role == 1):
                raise ValueError(f"Conflicting focal assignment at row {i}")
            yield Call(i, r["REC"], role, ticks(r["TsTo"]), gaps)


def flags_from_bytes(path):
    # Only literal 0/1 bytes in four batches in this exact pinned file.
    # No deserialization and no notebook execution.
    raw = path.read_bytes()
    if not re.fullmatch(rb"\x80\x03\x5dq\x00(?:\((?:K[\x00\x01]){1000}e){3}"
                        rb"\((?:K[\x00\x01]){840}e\.", raw):
        raise ValueError("Unexpected flag format")
    return [int(b[0]) for b in re.findall(rb"K([\x00\x01])", raw)]


def reference(a, book, nearest=False, same_rec=False, any_role=False):
    """Does a one-shorter reference exist? P = past, F = future, PF = both."""
    others = [x for x in book if (any_role or x.role == a.role)
              and (not same_rec or x.rec == a.rec) and 0 < abs(x.t - a.t) <= 10*S]
    found = ""
    for direction, mark in [(-1, "P"), (1, "F")]:
        side = [x for x in others if direction * (x.t - a.t) > 0]
        if nearest and side:
            side = [min(side, key=lambda x: abs(x.t - a.t))]
        if any(x.n == a.n - 1 for x in side):
            found += mark
    return found or "-"


def replay(calls, flags, rows):
    """Sharma et al. notebook cells 32–37, including their end-exclusive slices."""
    assert len(calls) == len(flags)
    books = defaultdict(list)
    blocks = []
    for a in calls:
        books[a.tag].append(a)
        if not blocks or a.tag != last.tag or a.t - last.t >= 12*S:
            blocks.append([])
        blocks[-1].append(a)
        last = a

    counts = defaultdict(Counter)
    print("replay", len(calls), "codas", sum(a.n for a in calls), "clicks",
          len(books), "tags", len(blocks), "blocks", sum(flags), "flags")
    for block in blocks:
        size = len(block)
        paired = [False] * size
        for j in range(1, size):
            if not paired[j-1] and block[j].t - block[j-1].t < 2*S:
                paired[j-1] = paired[j] = True
        mask = [flags[a.row-2] for a in block]
        for j, a in enumerate(block):
            nearby = mask[max(0, j-4):min(size-1, j+4)]
            if block[-1].t == block[0].t or (not mask[j] and (not nearby or any(nearby))):
                continue
            k = next((i for i in range(j+1, min(size-1, j+5))
                      if paired[i] != paired[j]), None)
            changed = block[k] if k is not None else None
            event = "end" if j == size-1 else "none"
            if changed:
                event = "same" if changed.role == a.role else "other"
            keys = ["flag" if mask[j] else "comparison"]
            if mask[j]:
                book = books[a.tag]
                refs = [reference(a, book, **kw) for kw in
                        ({}, {"nearest": True}, {"same_rec": True}, {"any_role": True})]
                keys += [f"{name} {value}" for name, value in
                         zip(("any", "nearest", "REC", "pooled"), refs)]
                keys.append(a.tag)
                if rows:
                    print("flag", a.row, a.tag, *refs, event, changed.row if changed else "-",
                          (changed.t - a.clicks[-1])/S if changed else "-")
            for key in keys:
                counts[key][event] += 1
                if changed and event == "other":
                    counts[key]["early"] += changed.t <= a.clicks[-1]
                    counts[key]["wearer"] += changed.role == 1 and changed.t > a.clicks[-1]
    print("group | changes total end same other other_by_final wearer_after")
    for key, c in counts.items():
        changes = c["end"] + c["same"] + c["other"]
        print(key, "|", changes, changes + c["none"], c["end"], c["same"],
              c["other"], c["early"], c["wearer"])
    assert [(counts[k]["none"], sum(counts[k][s] for s in ("end", "same", "other")))
            for k in ("flag", "comparison")] == [(57, 93), (1461, 1524)]


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("inputs", type=Path)
    cli.add_argument("--rows", action="store_true")
    args = cli.parse_args()
    source = list(read_calls(checked(args.inputs, DIALOGUE)))
    replay(source, flags_from_bytes(checked(args.inputs, FLAGS)), args.rows)
