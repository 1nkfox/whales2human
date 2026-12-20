"""T-291. Minute-ahead depth after loud adult echolocation on a calf tag."""

import argparse
import csv
import hashlib
import math
from bisect import bisect_right
from dataclasses import dataclass
from pathlib import Path
from statistics import mean, median

import pymupdf

HASH = "01387e071c0ba05f8888f8b0b9d69d581d850291fb56a184e8ef9ebfa49ea0cf"
# S-T18, Fig. 1. Depth stroke through last sound stroke (zero-based),
# x ticks 0 and 6 hours, y ticks surface and bottom labelled depth in points.
# The same horizontal scale extends across all three panels.
X0, X6 = 217.894, 523.694
PANELS = {
    "R": (154, 247, 131.482, 185.276, 400, 16),
    "A": (332, 419, 200.497, 248.912, 800, 19),
    "J": (13, 31, 61.794, 115.588, 400, 2),
}


@dataclass
class Record:
    time: list
    depth: list
    adult: list
    calf: list
    codas: list

    def interpolate(self, t, limit=math.inf):
        i = bisect_right(self.time, t) - 1
        if i < 0 or t > self.time[-1]:
            return None
        if self.time[i] == t:
            return self.depth[i]
        width = self.time[i + 1] - self.time[i]
        if width > limit:
            return None
        w = (t - self.time[i]) / width
        return self.depth[i] + w * (self.depth[i + 1] - self.depth[i])

    def history(self, t):
        i = bisect_right(self.time, t) - 1
        if i < 0 or t - self.time[i] > 30:
            return None
        earlier = self.interpolate(self.time[i] - 60)
        if earlier is not None:
            return self.depth[i], t - self.time[i], (self.depth[i] - earlier) / 60


def read(pdf, name):
    if hashlib.sha256(pdf.read_bytes()).hexdigest() != HASH:
        raise ValueError("Expected the author-hosted S-T18 PDF")
    with pymupdf.open(pdf) as doc:
        paths = doc[3].get_drawings()
    first, last, surface, bottom, metres, count = PANELS[name]

    def seconds(x):
        return (round(x, 3) - X0) * 21600 / (X6 - X0)

    black = paths[first]
    if black["color"] != (0, 0, 0) or len(black["items"]) < 1000:
        raise ValueError("Missing depth profile")
    points = [black["items"][0][1]] + [v[-1] for v in black["items"]]
    series = {seconds(p.x): (round(p.y, 3) - surface) * metres / (bottom - surface)
              for p in points}
    if list(series) != sorted(series):
        raise ValueError("Unexpected vertex order")
    adult, calf, codas = [], [], []
    for path in paths[first + 1:last + 1]:
        rgb = tuple(round(c, 2) for c in path["color"] or ())
        marks = {(0.30, 0.75, 0.93): adult, (1, 0, 0): calf,
                 (0.75, 0, 0.75): codas}.get(rgb)
        if marks is not None:
            marks.append((seconds(path["rect"].x0), seconds(path["rect"].x1)))
    if len(adult) != count:
        raise ValueError("Check mark extraction and PyMuPDF version")
    return Record(list(series), list(series.values()), sorted(a for a, b in adult),
                  sorted(calf), sorted(codas))


@dataclass
class Trial:
    onset: float
    status: str = "ok"
    depth: float = None
    age: float = None
    speed: float = None
    prior: float = None
    repeat: float = None
    history: float = None
    cue: float = None
    target: float = None
    overlap: bool = False
    decoy: float = None
    decoy_gain: float = None

    def gain(self, step=10):
        residual = self.target - self.history
        return abs(residual) - abs(residual - step)


def forecast(rec, starts):
    unlock = -math.inf
    for onset in sorted(starts):
        t = onset + 15
        row = Trial(onset)
        state = rec.history(t)
        if t < unlock:
            row.status = "locked"
        elif state is None:
            row.status = "no-history"
        else:
            unlock = t + 60
            row.depth, row.age, row.speed = state
            pre = rec.history(onset)
            row.prior = pre[2] if pre else None
            row.overlap = any(a <= onset <= b for a, b in rec.calf)
            row.repeat = max(0, row.depth)
            row.history = max(0, row.depth + (60 + row.age) * row.speed)
            row.cue = row.history + 10
            row.target = rec.interpolate(t + 60, 60)
            if row.target is None:
                row.status = "no-follow-up"
        yield row


def scored(rows):
    return [r for r in rows if r.status == "ok"]


def saving(rows):
    return mean(r.gain() for r in rows) if rows else math.nan


def match(rec, rows):
    def recent(r, marks):
        return any(r.onset + 15 - 120 < a <= r.onset + 15 for a, b in marks)

    def distance(a, b):
        return (abs(a.depth - b.depth) / 50 + abs(a.speed - b.speed) / .2
                + abs(a.onset - b.onset) / 1800
                + sum(recent(a, m) != recent(b, m) for m in (rec.calf, rec.codas)))

    grid = range(0, int(rec.time[-1]), 60)
    controls = [r for r in scored(forecast(rec, grid))
                if all(abs(r.onset - a) > 60 for a in rec.adult)]
    for r in rows:
        options = [c for c in controls if abs(c.onset - r.onset) >= 120]
        if options:
            c = min(options, key=lambda b: (distance(r, b), b.onset))
            r.decoy, r.decoy_gain = c.onset, c.gain()


def summary(rows):
    if not rows:
        return "0 scored"
    errors = [mean(abs(getattr(r, key) - r.target) for r in rows)
              for key in ("repeat", "history", "cue")]
    wins = [sum(sign(r.gain()) for r in rows)
            for sign in (lambda x: x > 0, lambda x: x < 0, lambda x: x == 0)]
    return (f"n={len(rows)} hold/history/cue=" + "/".join(f"{v:.4f}" for v in errors)
            + f" gain={saving(rows):+.4f} W/L/T={wins}")


def evaluate(rec, name, writer):
    print(name, "vertices/blue/red/magenta", len(rec.time), len(rec.adult),
          len(rec.calf), len(rec.codas))
    trials = list(forecast(rec, rec.adult))
    rows = scored(trials)
    match(rec, rows)
    for r in trials:
        if writer:
            writer.writerow([name, *vars(r).values()])
        if r.status != "ok":
            print(f"  {r.onset:9.2f}s {r.status}")
        else:
            print(f"  {r.onset:9.2f}s history {r.history:7.2f} cue {r.cue:7.2f}"
                  f" actual {r.target:7.2f} gain {r.gain():+7.2f}")
    print("primary", summary(rows))
    if not rows:
        return rows
    print("prior >0.2, unknown", sum(r.prior is not None and r.prior > .2 for r in rows),
          sum(r.prior is None for r in rows))
    print("without descent", summary([r for r in rows if r.prior is not None and r.prior <= .2]))
    print("without calf overlap", summary([r for r in rows if not r.overlap]))
    # Absolute error is minimized at a median of the residuals.
    best = max(0, median(r.target - r.history for r in rows))
    print(f"hindsight step={best:.4f} best gain={mean(r.gain(best) for r in rows):.4f}")
    pairs = [r for r in rows if r.decoy is not None]
    if pairs:
        print(f"pairs={len(pairs)} distinct decoys={len(set(r.decoy for r in pairs))}"
              f" gain={saving(pairs):+.4f} decoy={mean(r.decoy_gain for r in pairs):+.4f}")
    for b in sorted(set(int(r.onset // 600) for r in rows)):
        print(f"omit block {b}", summary([r for r in rows if r.onset // 600 != b]))
    for dt in (-60, -15, 15):
        shifted = [s + dt for s in rec.adult if 0 <= s + dt <= rec.time[-1]]
        print("shift", dt, summary(scored(forecast(rec, shifted))))
    null = []
    for dt in range(60, math.ceil(rec.time[-1]), 60):
        rotated = [(s + dt) % rec.time[-1] for s in rec.adult]
        cases = scored(forecast(rec, rotated))
        if len(cases) >= .8 * len(rows):
            null.append(saving(cases))
    ge = sum(g >= saving(rows) - 1e-9 for g in null)
    print(f"rotations >= observed {ge}/{len(null)} tail={(ge+1)/(len(null)+1):.4f}")
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("--later", action="store_true", help="include the two 2016 profiles")
    ap.add_argument("--csv", type=Path, help="new local audit file outside checkout")
    args = ap.parse_args()
    out = args.csv.open("x", newline="", encoding="utf8") if args.csv else None
    try:
        writer = csv.writer(out) if out else None
        if writer:
            writer.writerow(["calf", *Trial.__annotations__])
        results = {}
        for name in ("RAJ" if args.later else "R"):
            results[name] = evaluate(read(args.pdf, name), name, writer)
        if args.later and all(results.values()):
            for omit in ("none", *results):
                groups = [rs for name, rs in results.items() if name != omit]
                print("omit", omit, "equal calf gain", round(mean(map(saving, groups)), 4))
    finally:
        if out:
            out.close()


if __name__ == "__main__":
    main()
