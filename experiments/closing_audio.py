"""Screen the #348 roster for recoverable stereo examples. No downloads."""
import argparse
import csv
import hashlib
import json
import sys
import wave
from array import array
from collections import Counter, defaultdict
from dataclasses import dataclass
from decimal import Decimal
from itertools import accumulate, pairwise
from pathlib import Path
from statistics import median, pstdev

HERE = Path(__file__).parent
FS, S = 120000, 10**9
DEV = "106a 106b 114a 114b 119a 119b 061b 078a 078b 078c 085a 090a 090b".split()
LOCAL = {1205, 1219, 1226, 1266, 1278, 1302, 1413}
PIN = {
    "S01": "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2",
    "S19A": "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856",
    "sha": "16dd0636f179672581261743da1467e4d50fbd73b7ac1e902bf4d6f0f42b94c7",
    "index": "174da5e37dd2e53d43c804602d2522ee46a1c7b1fb1aa88a8c4013bc96cdf3a0",
}


def check(path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"Check {path.name}")


def table(path, name):
    check(path, PIN[name])
    with path.open(encoding="utf-8-sig", newline="") as src:
        yield from csv.DictReader(src)


def ticks(value):
    return round(Decimal(value)*S)


def frames(t):
    return round(Decimal(t)*FS/S)


@dataclass(frozen=True)
class Call:
    line: int
    tag: str
    focal: bool
    number: str
    role: str
    start: int
    n: int
    gaps: tuple
    pulses: tuple

    @property
    def relative(self):
        return tuple(accumulate(self.gaps, initial=0))

    def intact(self):
        return self.n >= 5 and len(self.gaps) == self.n-1 and min(self.gaps) > 0


def read(path, name):
    for i, r in enumerate(table(path, name), 2):
        tag = r["REC"][2:6]
        if tag in DEV:
            n = int(r["nClicks"])
            g = tuple(ticks(r[f"ICI{k}"] or 0) for k in range(1, n) if f"ICI{k}" in r)
            ip = tuple(float(r.get(f"IPI{k}") or 0) for k in range(1, n+1))
            yield Call(i, tag, r.get("Focal") == "1.0", r.get("codaNUM2018", "-"),
                       r["Whale"], ticks(r["TsTo"]), n, g, ip)


def opening(g):
    j = int(g[1] > g[0])
    fast = g[j+1:j+7] if g[j] >= S//10 else g[:6]
    return min(g[:8]) >= 15000000 and max(g[:2]) <= 230000000 and 3e7 <= median(fast) <= 6e7


def validity(c, k):
    if not all(0 < x < 20 for x in c.pulses):
        return "missing"
    reg = c.pulses[:k]
    center = median(reg)
    if any(abs(x/center-1) > .15 for x in reg):
        return "outlier"
    if pstdev(reg) > (.1 if c.focal else .05):
        return "spread"
    return "valid"


def events(calls):
    flow, seen, roster = Counter(), defaultdict(list), {}
    for c in sorted(calls, key=lambda x: (not x.focal, x.line)):
        if c.n < 9 or c.n > 41:
            flow["short" if c.n < 9 else "truncated"] += 1
            continue
        g = tuple(round(v, -2) for v in c.gaps)
        if not (opening(c.gaps) and opening(g)):
            flow["opening"] += 1
            continue
        k = next((i for i in range(8, c.n) if g[i-1] >= S//10), None)
        if k is None:
            flow["never"] += 1
            continue
        views = seen[c.tag[:3], c.n]
        if any(c.tag != tag and all(abs(x-y) < 2000000 for x, y in zip(g, gaps))
               for tag, gaps in views):
            flow["duplicate"] += 1
            print("duplicate", c.line, c.tag)
            continue
        views.append((c.tag, g))
        why = validity(c, k)
        roster[c.line] = (c, k, why)
        flow["kept"] += 1
    totals = Counter((c.tag[:3], int(c.focal), why) for c, k, why in roster.values())
    print("flow", len(calls), *sorted(flow.items()))
    for key, n in sorted(totals.items()):
        print("day", *key, n)
    for f in (True, False):
        group = [v for v in roster.values() if v[0].focal == f]
        print("status", int(f), len(group), sum(w == "valid" for c, k, w in group))
    return dict(sorted(roster.items()))


def inventory(path):
    f = HERE / "lead-runs/clips.sha256"
    check(f, PIN["sha"])
    hashes = {int(Path(p).stem): h for h, p in (l.split() for l in f.read_text().splitlines())}
    meta = json.loads(path.read_text())
    if isinstance(meta, dict):
        if meta["sha"] != "a2e5d6dd02fc60343e1288c33314e14e8b7aa5be":
            raise ValueError("Check S07 revision")
        meta = meta["siblings"]
    sizes = {}
    names = {f"{i}.wav": i for i in hashes}
    for r in meta:
        i = names.get(r["rfilename"])
        if not i:
            continue
        n = r["size"]
        if (i in sizes or r["lfs"]["sha256"] != hashes[i] or n != r["lfs"]["size"]
                or not isinstance(n, int) or n <= 44 or n % 4):
            raise ValueError(f"Check {i} metadata")
        sizes[i] = n
    if sizes.keys() != hashes.keys():
        raise ValueError("Incomplete inventory")
    return sizes, hashes


def placements(sizes, s01):
    positions = {}
    for row in table(HERE / "recipient/wham.csv", "index"):
        i = int(row["clip"])
        a, b = map(ticks, (row["start_s"], row["end_s"]))
        anchor = row["timing_anchor"]
        if 4*frames(b-a)+44 != sizes[i]:
            raise ValueError(f"Check length {i}")
        if anchor:
            c = s01[int(anchor)]
            if c.tag != row["tag"] or abs(c.start-a-S//2) > 1000000:
                raise ValueError(f"Check anchor {i}")
        positions[i] = (row["tag"], a, b, row["spectral_ids"].split(), anchor or "-")
    return positions


def options(calls, sizes, index, roster):
    by_length = defaultdict(list)
    for i, size in sizes.items():
        by_length[(size-44)//4].append(i)
    whole, partial = defaultdict(dict), defaultdict(list)
    for c in calls:
        if not c.intact():
            continue
        span = sum(c.gaps)
        for offset in range(-2, 3):
            for i in by_length[frames(S+span)+offset]:
                whole[c.line][i] = (2, S//2, offset)
        for i, (tag, a, b, ids, anchor) in index.items():
            if tag != c.tag or c.start+span < a or c.start >= b:
                continue
            if a+5000000 <= c.start and c.start+span+5000000 <= b:
                old = whole[c.line].get(i)
                if old and abs(c.start-a-S//2) > 1000000:
                    print("disagree", c.line, i)
                    del whole[c.line][i]
                else:
                    whole[c.line][i] = (int(c.number not in ids), c.start-a, old[2] if old else "-")
            elif c.line in roster:
                partial[c.line].append(i)
    return whole, partial


def choose(roster, sizes, whole, partial):
    files = set(LOCAL)
    order = []
    for line, (c, k, why) in roster.items():
        print("event", line, c.tag, int(c.focal), c.number, c.n, k, why, int(c.intact()),
              ",".join(map(str, sorted(partial[line]))) or "-")
        for i, (kind, start, error) in sorted(whole[line].items()):
            print("link", line, i, kind, start, error)
            order.append((int(why != "valid")*2 + int(why == "valid" and not c.focal),
                          kind, line, i))
    remaining = 12000000 - sum(sizes[i] for i in files)
    for _, _, line, i in sorted(order):
        if files.isdisjoint(whole[line]) and sizes[i] <= remaining:
            remaining -= sizes[i]
            files.add(i)
            print("fetch", i, sizes[i], line)
    print("files", *sorted(files), "spare", remaining)
    return files


def main(args):
    d = args.data
    path = d / "S19A/dswp-2014-2016-retagged-maor-2025.csv"
    if not path.exists():
        path = d / "S14" / path.name
    calls = list(read(path, "S19A"))
    s01 = {c.line: c for c in read(d / "S01/sperm-whale-dialogues.csv", "S01")}
    sizes, hashes = inventory(d / "S07-metadata-a2e5d6d.json")
    index = placements(sizes, s01)
    print("inputs", len(sizes), len(index), len(s01), len(calls))
    roster = events(calls)
    whole, partial = options(calls, sizes, index, roster)
    files = choose(roster, sizes, whole, partial)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    main(parser.parse_args())
