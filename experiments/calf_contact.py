"""T-288. Forecast a new mark of rubbing on a calf's tag. See calf-contact-plan.md."""

import argparse
import hashlib
from bisect import bisect_right
from dataclasses import dataclass, replace
from fractions import Fraction
from itertools import product
from pathlib import Path
from statistics import mean

import pymupdf

PDF = "01387e071c0ba05f8888f8b0b9d69d581d850291fb56a184e8ef9ebfa49ea0cf"
# Panel limits, depth ticks in PDF points, and metres between ticks.
PANELS = {"J": (54, 116, 61.794, 115.588, 400),
          "R": (124, 186, 131.482, 185.276, 400),
          "A": (194, 256, 200.497, 248.912, 800)}


def seconds(x):
    return round((x - 217.895) * 14400 / (421.761 - 217.895), 1)


@dataclass
class Track:
    depth: list  # (seconds, decimetres)
    rub: list
    adult: list
    calf: list
    coda: list

    def last(self, t):
        return self.depth[bisect_right(self.depth, t, key=lambda p: p[0]) - 1]


def extract(drawings, name):
    low, high, zero, tick, metres = PANELS[name]
    track = Track([], [], [], [], [])
    for d in drawings:
        box = d["rect"]
        if not (low < box.y0 < high and box.x0 > 216):
            continue
        if d["fill"] == (1, 1, 0):
            if not (2.54 < box.width < 2.55 and 2.54 < box.height < 2.55):
                raise ValueError("Unexpected marker")
            track.rub.append(seconds((box.x0 + box.x1) / 2))
        if not d["color"] or abs(d["width"] - 2.292) > .001:
            continue
        parts = d["items"]
        if any(p[0] not in ("c", "l") for p in parts):
            raise ValueError("Unexpected path")
        # Do not count curve control points as observations.
        vertices = [parts[0][1]] + [p[-1] for p in parts]
        if d["color"] == (0, 0, 0):
            if track.depth or len(parts) < 1000:
                raise ValueError("Unexpected depth trace")
            track.depth = [(seconds(p.x), max(0, round((p.y-zero)*metres*10/(tick-zero))))
                           for p in vertices]
        else:
            spans = {(1, 0, 0): track.calf, (.3, .7, .9): track.adult,
                     (.7, 0, .7): track.coda}
            spans[tuple(round(c, 1) for c in d["color"])].append(
                (seconds(vertices[0].x), seconds(vertices[-1].x)))
    times = [t for t, _ in track.depth]
    if times != sorted(times) or times[0] != 0:
        raise ValueError("Depth clock")
    for spans in (track.adult, track.calf, track.coda):
        if any(a > b for a, b in spans):
            raise ValueError("Reversed interval")
    track.rub.sort()
    return track


def present(spans, start, end):
    return any(b > start and a <= end for a, b in spans)


@dataclass
class Window:
    t: int
    age: float  # seconds since last depth vertex
    depth: int
    change: int
    recent: bool
    calf: bool
    coda: bool
    adult: bool
    outcome: bool
    p: float = 0.

    def distance(self, other):
        # Integer multiple (30,000) of the planned distance, for exact ties.
        flags = lambda w: (w.depth > 500, w.recent, w.calf, w.coda)
        return (30 * abs(self.depth - other.depth) + 100 * abs(self.change - other.change)
                + 30000 * sum(a != b for a, b in zip(flags(self), flags(other))))

    def nearest(self, rows):
        return sorted(rows, key=lambda b: (self.distance(b), b.t))

    def loss(self, delta=0):
        return (min(1, self.p + delta) - self.outcome) ** 2


def windows(track, phase=0, starts=None):
    rows = []
    end = int(track.depth[-1][0])
    grid = range(120+phase, end-119, 120)
    for t in grid if starts is None else starts:
        def marked(lo, hi):
            return any(lo < r <= hi for r in track.rub)

        if marked(t-120, t):
            continue
        when, z = track.last(t)
        rows.append(Window(t, t-when, z, z-track.last(t-60)[1],
                           marked(t-600, t-120), present(track.calf, t-120, t-15),
                           present(track.coda, t-120, t-15), present(track.adult, t-120, t-15),
                           marked(t, t+120)))
    return rows


def describe(name, track, rows):
    end = track.depth[-1][0]
    n = int(end // 120) - 1
    c = sum(w.adult for w in rows)
    print(name, "end", end, "s, depth vertices, yellow, blue, red, magenta:",
          *(len(series) for series in vars(track).values()))
    print(f"  full {n}, prior mark {n-len(rows)}, eligible {len(rows)}, "
          f"alert {c}, no alert {len(rows)-c}, new marks {sum(w.outcome for w in rows)}")


def predict(rows, reference):
    for w in rows:
        w.p = (sum(x.outcome for x in w.nearest(reference)[:10]) + .5) / 11


def saving(rows, delta=.10):
    return mean(w.loss() - w.loss(delta) for w in rows) if rows else float("nan")


def optimistic(samples):
    # Loss is quadratic up to each probability cap. Check all endpoints
    # and every interior optimum. Weight dates equally even after capping.
    edges = sorted({0., 1.} | {1-w.p for sample in samples for w in sample})
    candidates = edges[:]
    for lo, hi in zip(edges, edges[1:]):
        active = [(w, 1/len(sample)) for sample in samples for w in sample if 1-w.p > lo]
        if active:
            x = sum((w.outcome-w.p)*a for w, a in active) / sum(a for _, a in active)
            if lo < x < hi:
                candidates.append(x)
    return max((mean(saving(s, x) for s in samples), x) for x in candidates)


def rotations(rows):
    # Integer scores in units of 1/110^2 for exact tail comparisons.
    def gain(w):
        p = round(w.p * 110)
        y = 110 * w.outcome
        return (p-y)**2 - (min(110, p+11)-y)**2

    ix = [i for i, w in enumerate(rows) if w.adult]
    return [Fraction(sum(gain(rows[(i+k) % len(rows)]) for i in ix), len(ix))
            for k in range(len(rows))]


def timing(track, ref):
    def alerts(tr, phase=0):
        rows = [w for w in windows(tr, phase) if w.adult]
        predict(rows, ref)
        return rows

    for dt in (-15, 15):
        shifted = alerts(replace(track, rub=[r+dt for r in track.rub]))
        print(f"  yellow {dt:+d} s: {sum(w.outcome for w in shifted)}/{len(shifted)} "
              f"gain {saving(shifted):+.7f}")
    gains = [saving(a) for i in range(120) if (a := alerts(track, i))]
    if gains:
        print(f"  phases with gain {sum(g > 0 for g in gains)}/{len(gains)} "
              f"range {min(gains):+.7f} to {max(gains):+.7f}")
    # A path start is usable after 120 s without another blue segment.
    starts = sorted(a for a, b in track.adult
                    if not any(x < a and y > a-120 for x, y in track.adult))
    ready = [round(a+15, 1) for a in starts if a >= 120 and a+135 <= track.depth[-1][0]]
    rows = windows(track, starts=ready)
    predict(rows, ref)
    print(f"  starts {len(starts)}, covered {len(ready)}, free of recent mark {len(rows)}, "
          f"hits {sum(w.outcome for w in rows)}, gain {saving(rows):+.7f}")
    for w in rows:
        print(f"    decision {w.t:.1f} mark {int(w.outcome)} p {w.p:.6f}")


def evaluate(track, rows, ref, cases):
    predict(rows, ref)
    alerted = [w for w in rows if w.adult]
    others = [w for w in rows if not w.adult]
    if not alerted or not others:
        print("  No contrast")
        return []
    matches = [w.nearest(others)[0] for w in alerted]
    print("  depth beyond J range, >100 m deeper than nearest J, oldest vertex s:",
          sum(w.depth > max(v.depth for v in ref) for w in alerted),
          sum(w.depth - w.nearest(ref)[0].depth > 1000 for w in alerted),
          f"{max(w.age for w in alerted):.1f}")
    print(f"  paired hits {sum(w.outcome for w in alerted)}/{len(alerted)} "
          f"vs {sum(w.outcome for w in matches)} on {len(set(w.t for w in matches))} unique controls")
    rate = mean(w.outcome for w in ref)
    for label, sample in [("alert", alerted), ("all", rows)]:
        print(f"  {label}: J rate loss {mean((w.outcome-rate)**2 for w in sample):.7f} "
              f"history {mean(w.loss() for w in sample):.7f} "
              f"cue {mean(w.loss(.1*w.adult) for w in sample):.7f} "
              f"gain {mean(w.loss()-w.loss(.1*w.adult) for w in sample):+.7f}")
    blocks = {w.t//600 for w in rows}
    leave = [saving([w for w in alerted if w.t//600 != b]) for b in blocks]
    print(f"  delete block {min(leave):+.7f} to {max(leave):+.7f}")
    phase = windows(track, 60)
    predict(phase, ref)
    for label, sample in [
        ("phase 60", [w for w in phase if w.adult]),
        ("own", [w for w in rows if w.calf]),
        ("future", [w for w in rows if present(track.adult, w.t+15, w.t+120)]),
        ("-15 s", [w for w in rows if present(track.adult, w.t-105, w.t)]),
        ("+15 s", [w for w in rows if present(track.adult, w.t-135, w.t-30)]),
    ]:
        print(f"  {label} {sum(w.outcome for w in sample)}/{len(sample)} gain {saving(sample):+.7f}")
    gain, d = optimistic([alerted])
    print(f"  best possible gain {gain:.7f} at +{d:.5f}")
    if cases:
        print("  t_s age_s depth_m change_m recent_red_magenta alert mark p q loss_p loss_q match_s match_mark")
        for w in rows:
            m = w.nearest(others)[0] if w.adult else None
            print(f"  {w.t} {w.age:.1f} {w.depth/10:.1f} {w.change/10:.1f} "
                  f"{int(w.recent)}{int(w.calf)}{int(w.coda)} {int(w.adult)} {int(w.outcome)} "
                  f"{w.p:.6f} {min(1, w.p+.10*w.adult):.6f} {w.loss():.6f} "
                  f"{w.loss(.10*w.adult):.6f}", f"{m.t} {int(m.outcome)}" if m else "- -")
    return alerted


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--reference", action="store_true")
    parser.add_argument("--cases", action="store_true")
    args = parser.parse_args()
    if hashlib.sha256(args.pdf.read_bytes()).hexdigest() != PDF:
        raise ValueError("Expected the linked Tønnesen et al. (2018) PDF")
    with pymupdf.open(args.pdf) as doc:
        paths = doc[3].get_drawings()
    j = extract(paths, "J")
    ref = windows(j)
    describe("J", j, ref)
    if args.reference:
        return
    samples, shifts = [], []
    for name in ("R", "A"):
        track = extract(paths, name)
        rows = windows(track)
        describe(name, track, rows)
        timing(track, ref)
        sample = evaluate(track, rows, ref, args.cases)
        if not sample:
            continue
        samples.append(sample)
        shifts.append(rotations(rows))
    if len(samples) < 2:
        return
    actual = sum(s[0] for s in shifts)
    tail = sum(x+y >= actual for x, y in product(*shifts))
    pairs = len(shifts[0])*len(shifts[1])
    print(f"Equal dates, alerted: history {mean(mean(w.loss() for w in s) for s in samples):.7f} "
          f"cue {mean(mean(w.loss(.1) for w in s) for s in samples):.7f} "
          f"gain {mean(map(saving, samples)):+.7f}")
    print(f"Shift tail {tail}/{pairs} = {tail/pairs:.6f}")
    gain, d = optimistic(samples)
    print(f"Best possible common gain {gain:.7f} at +{d:.5f}")


if __name__ == "__main__":
    main()
