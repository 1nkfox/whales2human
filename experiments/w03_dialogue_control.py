"""Rebuild #1258's broad S01 pairs for the W03 pause comparison. Python 3.11+."""
import csv
import hashlib
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

SOURCE = "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
MAP_FILE = Path(__file__).with_name("w03-part5-date-split-output.txt")
MAP_HASH = "91a5461db80a703348562e8def62a6c2b4e5e36833c183c8f5da9fdf9504fae8"
CUTOFF = "2015-04-01"


@dataclass(frozen=True)
class Call:
    row: int
    rec: str
    tag: str
    date: str
    role: str
    start: float
    end: float
    gaps: tuple[float, ...]

    def split(self):
        if len(self.gaps) != 4:
            return False
        a, b, c, d = self.gaps
        return (.2 <= a <= .32 and .2 <= b <= .32 and .1 <= c <= .2
                and .1 <= d <= .2 and a + b >= 1.4 * (c + d))


def read_calls(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SOURCE:
        raise ValueError("Check the S01 revision and preserve the original line endings")
    mapping = MAP_FILE.read_text(encoding="utf-8").rstrip("\n") + "\n"
    if hashlib.sha256(mapping.encode()).hexdigest() != MAP_HASH:
        raise ValueError("Unexpected #1258 date map")
    dates = dict(re.findall(r"^(sw\d+[a-z])\t([0-9-]+)\t", mapping, re.M))
    recordings = defaultdict(list)
    with path.open(newline="", encoding="utf-8") as data:
        for i, r in enumerate(csv.DictReader(data), 2):
            rec, start = r["REC"], float(r["TsTo"])
            tag = re.match(r"sw\d+[a-z]", rec)[0]
            gaps = tuple(float(r[f"ICI{k}"] or 0) for k in range(1, int(float(r["nClicks"]))))
            recordings[rec].append(Call(i, rec, tag, dates[tag], r["Whale"], start,
                                        start + float(r["Duration"]), gaps))
    return recordings


def select(recordings):
    pairs = []
    for calls in recordings.values():
        ordered = sorted(calls, key=lambda x: x.start)
        for a, b in zip(ordered, ordered[1:]):
            if a.role == b.role or b.start - a.start > 1.5 or not a.gaps or not b.gaps:
                continue
            if all(any(p.role == x.role and p.end <= a.start and x.start - p.start <= 16
                       for p in ordered) for x in (a, b)):
                pairs.append((a, b))
    return sorted(pairs, key=lambda p: (p[0].tag, p[0].rec, p[0].start))


def same(x, y):
    return len(x.gaps) == len(y.gaps) and all(
        abs(i - j) < .003 for i, j in zip(x.gaps, y.gaps))


def deduplicate(pairs):
    kept = []
    for a, b in pairs:
        if not any(a.date == x.date and a.tag != x.tag and same(a, x) and same(b, y)
                   for x, y in kept):
            kept.append((a, b))
    return kept


def check_selection(pairs):
    # Independent guard against the four published #1258 cell counts.
    cells = []
    for late in (False, True):
        for close in (True, False):
            group = [(a, b) for a, b in pairs if (a.date >= CUTOFF) == late
                     and (b.start - a.start <= .25) == close]
            cells.append((sum(a.split() and b.split() for a, b in group), len(group)))
    print("Joint / pairs by period, near then far:", cells)
    if cells != [(24, 232), (17, 463), (5, 80), (4, 92)]:
        raise ValueError("Selection differs from #1258")


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Pass the path to the pinned S01 sperm-whale-dialogues.csv")
    recordings = read_calls(Path(sys.argv[1]))
    pairs = select(recordings)
    kept = deduplicate(pairs)
    print(sum(map(len, recordings.values())), "calls in", len(recordings), "recordings")
    print(len(pairs), "eligible,", len(pairs) - len(kept), "copies removed,", len(kept), "kept")
    if len(pairs) != 907 or len(kept) != 867:
        raise ValueError("Unexpected opportunity count")
    check_selection(kept)


if __name__ == "__main__":
    main()
