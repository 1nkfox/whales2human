"""Reconstruct #325 and look for the opening and earlier movement on the other tag."""
import argparse
import csv
import hashlib
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from decimal import Decimal
from itertools import accumulate, combinations, product
from pathlib import Path
from statistics import median

import numpy as np
from scipy.io import loadmat

SECOND = 10**9
STEP = SECOND // 10
TOL = 2_000_000
PAIRS = ("106ab", "119ab", "078abc", "090ab", "091ab", "100ab")
STOP = {"106a": 30655, "106b": 32175, "119a": 33470, "119b": 31620,
        "078a": 35600, "090b": 32485}
EXTRA = {
    "S06/sw15_091aprh10.mat": "f8a49612a76605918ee1876c7d5b16911c81ad5a3e2c3ced080f019aa879d82e",
    "S06/sw15_091bprh10.mat": "b7baa5cc481c90b2492d3cb0ade81c56fd33735ef0a8d885e965e5388c059853",
    "S06/sw15_100aprh10.mat": "7e86b54c24c9d9d19a9d8ab12951967abaf66274f92c1cb2a211cdc46cc46792",
    "S06/sw15_100bprh10.mat": "4d379bf111dc7341e2115b9fc4dc101b877f0358a546630e89f8c696a008467b",
    "T211/long-return.csv": "41887958a15f4ad5d79db778eba1742366233108252aee821841726f5647532e",
}


def checked(root, path):
    with Path(__file__).with_name("inputs.sha256").open() as f:
        hashes = {name: h for h, name in (s.split() for s in f if s.strip())}
    with (root/path).open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != (hashes | EXTRA)[path]:
            raise ValueError(f"Check {path}")
    return root/path


@dataclass(frozen=True)
class Call:
    line: int
    tag: str
    role: int
    gaps: tuple
    time: tuple

    def fast(self):
        return int(self.time[4]-self.time[0] < SECOND//2)


def read_calls(root):
    def ns(text):
        return int(Decimal(text)*SECOND)

    calls = defaultdict(list)
    with checked(root, "S01/sperm-whale-dialogues.csv").open(encoding="utf-8-sig") as f:
        for i, r in enumerate(csv.DictReader(f), 2):
            gaps = tuple(ns(r[f"ICI{k}"]) for k in range(1, int(r["nClicks"])))
            tag = r["REC"][2:6]
            times = tuple(accumulate(gaps, initial=ns(r["TsTo"])))
            calls[tag].append(Call(i, tag, int(r["Whale"]), gaps, times))
    conflict = {}
    for group in calls.values():
        marks = sorted((t, c.line) for c in group for t in c.time)
        times = [t for t, i in marks]
        for c in group:
            conflict[c.line] = next((j for j, t in enumerate(c.time)
                                     if any(i != c.line for _, i in marks[
                                         bisect_right(times, t-TOL):bisect_left(times, t+TOL)])), 999)
    return calls, conflict


def duplicate_times(calls):
    groups, blocked = defaultdict(list), set()
    for c in (c for rows in calls.values() for c in rows if c.role == 1):
        groups[c.tag[:3], len(c.gaps)].append(c)
    for group in groups.values():
        for a, b in combinations(group, 2):
            if a.tag != b.tag and all(abs(x-y) <= TOL for x, y in zip(a.gaps, b.gaps)):
                blocked.update((a.line, b.line))
    print("disputed", len(blocked))
    return {tag: [c.time[0] for c in rows if c.line in blocked] for tag, rows in calls.items()}


class Track:
    def __init__(self, root, tag):
        year = "14" if tag[:3] in ("106", "119") else "15"
        data = loadmat(checked(root, f"S06/sw{year}_{tag}prh10.mat"),
                       variable_names=["fs", "p", "pitch"], squeeze_me=True)
        p = data["p"]
        if data["fs"] != 10 or p.ndim != 1 or data["pitch"].shape != p.shape:
            raise ValueError(tag)
        p[0] = p[1]
        self.depth = np.r_[np.full(4, np.nan), np.median(
            np.lib.stride_tricks.sliding_window_view(p, 5), axis=1)]
        self.speed = np.r_[np.full(50, np.nan), (self.depth[50:]-self.depth[:-50])/5]
        self.pitch = np.degrees(data["pitch"])
        shallow = self.depth <= 10
        edges = np.flatnonzero(np.diff(np.r_[False, shallow, False]))
        self.end = min(len(p), 10*(STOP[tag]-30)) if tag in STOP else len(p)
        if shallow[-1]:
            self.end = min(self.end, int(edges[-2]))
        self.visits = [(int(s), int(e)) for s, e in edges.reshape(-1, 2) if e-s >= 50]
        self.ends = [e for s, e in self.visits]

    def excursion(self, i):
        j = bisect_right(self.ends, i)
        return self.ends[j-1] if j else 0

    def status(self, i, j):
        if (i < 54 or j < 4 or j+12050 > self.end or not np.isfinite(self.speed[i-10])
                or not np.isfinite(self.depth[j:j+12050]).all()):
            return "coverage"
        if self.depth[j] <= 10:
            return "shallow"
        return "ok"

    def away(self, j):
        return int(not any(j <= s < j+12000 for s, e in self.visits))

    def prior(self, i):
        speed, pitch = self.speed[i-50:i], self.pitch[i-50:i]
        if i < 104 or i > self.end or not np.isfinite([speed, pitch]).all():
            return (-1,)*9
        fast, steep = speed >= .9, pitch <= -10
        hit = np.flatnonzero(fast | steep)
        return (int(self.speed[i-10] >= .9), int(fast.any()), int(steep.any()),
                int(hit[0])-50 if hit.size else 0,
                *(f"{v:.6f}" for v in (self.depth[i-10], self.speed[i-10],
                                       self.pitch[i-10], speed.max(), pitch.min())))


def match(calls, pairs, tol, same_count):
    shifts, linked = {}, defaultdict(list)
    for a, b in pairs:
        bins = defaultdict(list)
        for x, y in product(calls[a], calls[b]):
            if min(len(x.gaps), len(y.gaps)) < 4:
                continue
            if same_count and len(x.gaps) != len(y.gaps):
                continue
            if not same_count and min(x.gaps[:4]+y.gaps[:4]) <= 0:
                continue
            if all(abs(u-v) < tol for u, v in zip(x.gaps[:4], y.gaps[:4])):
                dt = y.time[0]-x.time[0]
                bins[round(dt/SECOND)].append((x, y, dt))
        largest = max(map(len, bins.values()), default=0)
        modes = [k for k in bins if len(bins[k]) == largest]
        kind = "clock" if same_count else "gap"+str(tol//10**6)
        if largest < 5 or len(modes) != 1:
            print(kind, a, b, "none", largest)
            continue
        k, = modes
        offsets = [dt for x, y, dt in bins[k]]
        lo, mid, hi = min(offsets), int(median(offsets)), max(offsets)
        shifts[a, b], shifts[b, a] = (lo, mid, hi), (-hi, -mid, -lo)
        print(kind, a, b, k, largest, lo, mid, hi,
              sum(len(bins[z]) for z in range(k-10, k+11) if z != k))
        for x, y, _ in bins[k]:
            linked[x].append(y)
            linked[y].append(x)
    return shifts, linked


def select(calls, tracks, conflict, blocks, shifts, details):
    seen, selected, cases = set(), [], []
    counts, recipients = Counter(), Counter()
    for tag in [*sorted(tracks), "133a", "133b"]:
        for c in sorted(calls[tag], key=lambda c: c.time[0]):
            if c.role != 1 or len(c.gaps) < 4:
                continue
            i, j = c.time[0]//STEP, c.time[4]//STEP
            if tag not in tracks:
                reason = "disputed-clock"
            elif min(c.gaps) <= 0 or conflict[c.line] < len(c.time):
                reason = "conflict"
            else:
                t = tracks[tag]
                reason = t.status(i, j)
                if reason == "ok":
                    start = t.excursion(j)*STEP
                    if (tag, start) in seen:
                        reason = "repeat"
                    else:
                        seen.add((tag, start))
                        if any(start <= u <= c.time[4] for u in blocks[tag]):
                            reason = "duplicate"
                        else:
                            selected.append((c, start))
            counts[reason] += 1
            if details:
                print("screen", c.line, tag, reason)
    for c, start in selected:
        for tag, t in tracks.items():
            if tag == c.tag or tag[:3] != c.tag[:3]:
                continue
            if (c.tag, tag) not in shifts:
                reason = "no-clock"
            else:
                mid = shifts[c.tag, tag][1]
                i, j = ((c.time[k]+mid)//STEP for k in (0, 4))
                reason = t.status(i, j)
                if any(start+mid <= u <= c.time[4]+mid for u in blocks[tag]):
                    reason = "duplicate"
                if reason == "ok":
                    cases.append((c, tag, i, j))
            recipients[reason] += 1
            if details:
                print("recipient", c.line, tag, reason)
    print("caller", sum(counts.values()), sorted(counts.items()))
    print("receiver", sum(recipients.values()), sorted(recipients.items()))
    if counts != dict(ok=31, repeat=354, conflict=73, shallow=150, coverage=17,
                      duplicate=9, **{"disputed-clock": 31}) or recipients != dict(
                          ok=12, shallow=7, coverage=3, duplicate=1, **{"no-clock": 15}):
        raise ValueError("Check #325 screens")
    return cases


def witness(c, tag, links, conflict):
    options = [r for r in links[c] if r.tag == tag]
    if not options:
        return "absent", None
    r = options[0]
    if len(links[c]) != 1 or len(links[r]) != 1:
        return "multiple", None
    if r.role == 1:
        return "both", r
    if r.fast() != c.fast():
        return "tempo", r
    if min(conflict[c.line], conflict[r.line]) < 5:
        return "conflict", r
    return "ok", r


def run(root, details):
    calls, conflict = read_calls(root)
    blocks = duplicate_times(calls)
    groups = [[d[:3]+s for s in d[3:]] for d in PAIRS]
    pairs = [p for group in groups for p in combinations(group, 2)]
    shifts, _ = match(calls, pairs, TOL, True)
    links = [match(calls, pairs, limit, False)[1] for limit in (TOL, TOL//2)]
    tracks = {tag: Track(root, tag) for group in groups for tag in group}
    cases = select(calls, tracks, conflict, blocks, shifts, details)
    reference = defaultdict(list)
    by_id = {c.line: c for rows in calls.values() for c in rows}
    with checked(root, "T211/long-return.csv").open() as f:
        for row in csv.DictReader(f):
            # #211's five 103a locators refer to S19A. Only S01 pairs can overlap.
            if row["tag"] not in tracks:
                continue
            r = by_id[int(row["source_row"])]
            if r.tag != row["tag"]:
                raise ValueError("Check #211 locator")
            reference[r.tag, tracks[r.tag].excursion(r.time[4]//STEP)].append(r.line)
    results = []
    for c, tag, i, j in cases:
        t = tracks[tag]
        lo, mid, hi = shifts[c.tag, tag]
        exc = tag, t.excursion(j)
        sound, movement, away = c.fast(), int(t.speed[i-10] >= .9), t.away(j)
        prior = t.prior(i)
        print("case", c.line, c.tag, tag, i, j, exc[1], sound, movement, away, *prior[1:])
        a, b = ((c.time[0]+s)//STEP for s in (lo, hi))
        sweep = [t.prior(k) for k in range(a, b+1)]
        print("sweep", c.line, a, b, len(sweep), *(sum(p[k] == 1 for p in sweep) for k in range(3)),
              sum(max(p[1:3]) == 1 for p in sweep), sum(p[0] < 0 for p in sweep))
        state, r = witness(c, tag, links[0], conflict)
        tighter, _ = witness(c, tag, links[1], conflict)
        print("link", c.line, state, r.line if r else "-", tighter,
              ",".join(map(str, reference[exc])) or "-")
        clean = -1
        if state == "ok":
            u, v = r.time[0]//STEP, r.time[4]//STEP
            local = t.prior(u)
            status = t.status(u, v)
            print("local", c.line, r.line, r.time[0]-c.time[0]-mid, r.time[4]-c.time[4]-mid,
                  u, v, status, t.away(v) if status == "ok" else "-", *local)
            if local[0] >= 0:
                clean = int(max(local[1:3]) == 0)
        results.append((c.line, tag[:3], exc, sound, movement, away, state, clean,
                        int(bool(reference[exc])), int(state == "ok" and r.line in reference[exc])))
    wins = sorted(r[0] for r in results if r[3] != r[4])
    dates = sorted({r[1] for r in results})
    for key in ["all", "dev", "later", *dates, *["omit-"+d for d in dates]]:
        group = [r for r in results if key in ("all", r[1], "later" if r[1] == "091" else "dev")
                 or (key.startswith("omit-") and r[1] != key[5:])]
        print("summary", key, len(group), len({r[2] for r in group}),
              sum(r[3] for r in group), sum(r[3] != r[4] for r in group),
              sum(r[6] == "ok" for r in group), sum(r[7] == 1 and r[0] in wins for r in group),
              sum(r[8] for r in group), sum(r[9] for r in group))
    if (wins != [1532, 2061] or any(r[3] != r[5] for r in results)
            or Counter((r[1], r[3]) for r in results) != {
                ("119", 0): 1, ("078", 1): 1, ("090", 1): 4, ("090", 0): 3, ("091", 1): 3}):
        raise ValueError("Check #325 dates or predictions")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    run(args.root, args.details)
