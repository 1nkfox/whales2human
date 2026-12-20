"""Conditional partner-gap forecast on the seven S01 development dates (stdlib)."""
import argparse
import csv
import hashlib
import math
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from statistics import mean

S01 = "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
# One prespecified tag per day, regardless of how many opportunities it has.
DAYS = {"sw106a": "2014-04-16", "sw114a": "2014-04-24",
        "sw119a": "2014-04-29", "sw061b": "2015-03-02",
        "sw078a": "2015-03-19", "sw085a": "2015-03-26", "sw090a": "2015-03-31"}


@dataclass(frozen=True)
class Call:
    row: int       # 1 = first data row after header
    role: int      # local to this recording
    start: float
    duration: float
    gap: float     # first ICI; zero means unavailable


def read(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != S01:
        raise ValueError("Unexpected S01 checksum; see SOURCES.md")
    groups = defaultdict(list)
    raw_counts = Counter()
    with path.open(newline="", encoding="utf-8-sig") as f:
        for i, r in enumerate(csv.DictReader(f), 1):
            tag = r["REC"][:6]
            if tag not in DAYS:
                raw_counts["other tags/dates"] += 1
                continue
            raw_counts["selected rows"] += 1
            gap = float(r["ICI1"]) if int(r["nClicks"]) >= 2 else 0
            c = Call(i, int(r["Whale"]), float(r["TsTo"]), float(r["Duration"]), gap)
            if not all(map(math.isfinite, (c.start, c.duration, c.gap))):
                raise ValueError(f"nonfinite time on line {i + 1}")
            groups[DAYS[tag], r["REC"]].append(c)
    return groups, raw_counts


def gaps(calls):
    """One output status per annotated start. A scored status has paired errors."""
    ordered = sorted(calls, key=lambda c: (c.start, c.row))
    cnt = Counter(c.start for c in ordered)
    for i, a in enumerate(ordered):
        if i < 2:
            yield "lack history", None
            continue
        old, b = ordered[i-2:i]
        if not (old.role == a.role != b.role and min(a.role, b.role) > 0):
            yield "role sequence", None
            continue
        if min(old.gap, b.gap, a.gap) <= 0 or any(cnt[c.start] > 1 for c in (old,b,a)):
            yield "ambiguous history or cue", None
            continue
        if (old.duration < old.gap - 1e-4 or b.duration < b.gap - 1e-4
                or old.start + old.duration >= b.start or b.start + b.duration >= a.start):
            yield "history incomplete or overlapping", None
            continue
        if a.start - old.start > 16:
            yield "history too old", None
            continue
        landmark = a.start + a.gap
        nxt = ordered[i+1] if i+1 < len(ordered) else None
        if nxt and nxt.start <= landmark:
            yield "next start by landmark", None
            continue
        if nxt is None:
            yield "issued: record ends", None
        elif nxt.start - landmark > 5:
            yield "issued: beyond five seconds", None
        elif nxt.role != b.role:
            yield "issued: different role", None
        elif cnt[nxt.start] > 1 or nxt.gap <= 0:
            yield "issued: ambiguous return", None
        else:
            # Predict at click two; target is used only below as the score.
            logb, loga, logo, logy = map(math.log, (b.gap, a.gap, old.gap, nxt.gap))
            preds = (logb, (logb + loga) / 2, (logb + logo) / 2)
            errs = tuple(abs(p-logy) for p in preds)
            yield "scored", (errs, (old.row, b.row, a.row, nxt.row),
                             (old.gap, b.gap, a.gap, nxt.gap))


def run(path):
    groups, source = read(path)
    sums = Counter()
    dates = defaultdict(list)
    records = defaultdict(set)
    for (day, rec), calls in sorted(groups.items()):
        for status, observation in gaps(calls):
            sums[status] += 1
            if observation is not None:
                dates[day].append(observation)
                records[day].add(rec)
    print("Selected rows, other rows:", source["selected rows"], source["other tags/dates"])
    print("Status (one per selected row):", dict(sorted(sums.items())))
    print("date  records  returns  own  current-blend  previous-blend (mean absolute log error)")
    day_means = []
    for day in sorted(DAYS.values()):
        obs = dates[day]
        if not obs:
            print(day, 0, 0, "NA"); continue
        vals = tuple(mean(o[0][j] for o in obs) for j in range(3))
        day_means.append(vals)
        print(day, len(records[day]), len(obs), *(f"{v:.5f}" for v in vals))
    if not day_means:
        print("No scored dates"); return
    print("Macro:", *(f"{mean(col):.5f}" for col in zip(*day_means)))
    # Gains > 0 favor the current caller over that comparator.
    gains = [(p-c,h-c) for p,c,h in day_means]
    for i, name in enumerate(("own", "previous-blend")):
        vals = [g[i] for g in gains]
        loo = [mean(vals[:j] + vals[j+1:]) for j in range(len(vals))] if len(vals)>1 else []
        print("Gain vs", name, f"{mean(vals):.5f}", "LODO range",
              f"{min(loo):.5f} to {max(loo):.5f}" if loo else "NA")
    best_miss = max((o for obs in dates.values() for o in obs),
                    key=lambda o: o[0][1]-o[0][0])
    print("Largest loss to own history: rows, gaps(seconds), errors =", best_miss[1:],
          tuple(round(e, 5) for e in best_miss[0]))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dialogues", type=Path)
    run(p.parse_args().dialogues)
