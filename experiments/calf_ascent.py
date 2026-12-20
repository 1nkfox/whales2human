"""T-289. Forecast one calf's rise from the plots in Tønnesen et al. (2018)."""

import argparse
from bisect import bisect_right
from dataclasses import dataclass
from hashlib import sha256
from math import comb
from pathlib import Path
from statistics import mean

import pymupdf

PDF = "01387e071c0ba05f8888f8b0b9d69d581d850291fb56a184e8ef9ebfa49ea0cf"
# Fig. 3 in page points from top left. x at zero and 30 min in a–d,
# x at final labelled tick and its value (seconds) in e–h.
AXES = [(121.879, 203.905, 184.999, 100), (220.881, 298.354, 289.842, 1000),
        (319.884, 379.100, 405.253, 2000), (418.887, 493.807, 503.257, 600)]
NAMES = ("I", "II", "III", "IV")


def points(path):
    """Flatten rare cubic segments between straight sections of a depth trace."""
    yield path["items"][0][1]
    for op, *nodes in path["items"]:
        if op == "c":
            for j in range(1, 101):
                u = j / 101
                w = [comb(3, k) * u**k * (1-u)**(3-k) for k in range(4)]
                yield tuple(sum(a * b for a, b in zip(w, axis)) for axis in zip(*nodes))
        elif op != "l":
            raise ValueError(op)
        yield nodes[-1]


def interpolate(trace, t, past_only=False):
    if not trace[0][0] <= t <= trace[-1][0]:
        raise ValueError("outside profile")
    i = bisect_right(trace, (t, float("inf"))) - 1
    a, start = trace[i]
    if past_only or a == t:
        return start
    b, end = trace[i + 1]
    return start + (end - start) * (t - a) / (b - a)


@dataclass
class Dive:
    name: str
    profile: list
    start: float     # first coloured mark in seconds from beginning of dive
    blue: float      # first blue mark on same axis, retrospective
    tag: float       # corresponding red or blue start in Fig. 1c, seconds
    marks: list      # seconds from zoom origin, pulse interval in ms

    def warn(self, threshold=2.0):
        for j in range(4, len(self.marks)):
            group = self.marks[j-4:j+1]
            if group[-1][0] - group[0][0] <= 10 and min(p for t, p in group) > threshold:
                return j, group[-1][0]
        raise ValueError("no warning")


def layers(paths, low, high, left, right):
    for p in paths:
        x, y, u, v = p["rect"]
        if left <= x and u <= right and low <= y and v <= high and p["type"] == "s":
            c = p["color"]
            if c == (1, 0, 0) or (0.29 < c[0] < 0.31 and c[2] > .9):
                yield (x, u, c[2] > .9)


def extract(pdf):
    if sha256(pdf.read_bytes()).hexdigest() != PDF:
        raise ValueError("expected the S-T18 article PDF")
    with pymupdf.open(pdf) as doc:
        a, b = doc[3].get_drawings(), doc[5].get_drawings()
    # Fig. 1c. The four coloured stretches are separated by more than 10 min.
    tag_trace, = [p for p in a if 194 < p["rect"].y0 < 255 and len(p["items"]) > 1000]
    overview = [((x-217.894)*18000/254.833, (y-200.497)*800/48.415)
                for x, y in points(tag_trace)]
    colours = sorted(layers(a, 200, 248, 217, 456))
    origins = [(x-217.894)*18000/254.833 for i, (x, _, _) in enumerate(colours)
               if i == 0 or x - colours[i-1][1] > 10]
    if len(origins) != 4:
        raise ValueError("Fig. 1c colour groups")
    dives = []
    for name, tag, (zero, end, tick, seconds) in zip(NAMES, origins, AXES):
        scale = 1800 / (end-zero)
        black, = [p for p in b if zero-.1 < p["rect"].x0 < zero+.1
                  and 382 < p["rect"].y0 < 384 and len(p["items"]) > 300]
        profile = [((x-zero)*scale, (y-382.999)*600/46.915) for x, y in points(black)]
        spans = list(layers(b, 382, 438, zero, zero+87))
        start = (min(x for x, u, blue in spans)-zero)*scale
        first_blue = (min(x for x, u, blue in spans if blue)-zero)*scale
        length = (max(u for x, u, blue in spans)-zero)*scale - start
        marks = []
        for p in b:
            x, y, u, v = p["rect"]
            mid = (x+u)/2
            if (zero-.1 < mid < zero+87 and 467 < (y+v)/2 < 524
                    and p["fill"] == (0, 0, 0) and len(p["items"]) == 4):
                t = (mid-zero) * seconds / (tick-zero)
                marks.append((t, round(4 - ((y+v)/2-467.586)*3/47.585, 3)))
        marks.sort(key=lambda m: m[0])
        dive = Dive(name, profile, start, first_blue, tag, marks)
        j, dt = dive.warn()
        print(f"{name}: {len(marks)} IPIs, {sum(p > 2 for t,p in marks)} high,"
              f" {sum(abs(p-2) <= .010001 for t,p in marks)} near 2,"
              f" mark {j+1}, span {dt-marks[j-4][0]:.2f} s,"
              f" zoom end discrepancy {length-marks[-1][0]:+.2f} s,"
              f" start {start:.2f}, blue {first_blue:.2f}, tag {tag:.2f}")
        dives.append(dive)
    return dives, overview


def forecast(depth, t, past=None):
    before = past or depth
    now = before(t)
    last = 4 * (before(t-15) - now)
    history = (last + before(t-60) - now) / 2
    return before(t-30)-now, depth(t)-depth(t+60), history, history+15, last


def show(label, rows):
    print(f"\n{label}   seconds  prior30  rise60  history  update  last15  errH  errU   gain (m)")
    errors, gains, clean = [], [], []
    for name, t, (prior, y, h, u, last) in rows:
        eh, eu = abs(y-h), abs(y-u)
        errors.append((eh, eu, abs(y), abs(y-last)))
        gains.append(eh-eu)
        if prior < 10:
            clean.append((eh-eu, y >= 30))
        values = t, prior, y, h, u, last, eh, eu, eh-eu
        print(f"{name:>4}", " ".join(f"{x:8.2f}" for x in values))
    print("MAE history/update/hold/last15", *(f"{mean(e):.3f}" for e in zip(*errors)),
          f"gain {mean(gains):+.3f}, improved {sum(g > 0 for g in gains)}/{len(rows)},"
          f" rises {sum(r[2][1] >= 30 for r in rows)},"
          f" fresh {sum(hit for g,hit in clean)}/{len(clean)}")
    if clean:
        print(f"gain excluding prior rises {mean(g for g,hit in clean):+.3f}")
    if len(gains) > 1:
        print("omit I to IV", *(f"{(sum(gains)-g)/(len(gains)-1):+.3f}" for g in gains))


def run(pdf):
    dives, overview = extract(pdf)
    for label, delta, cutoff in [
        ("Primary", 0, 2), ("Earlier", -120, 2), ("-15s", -15, 2), ("+15s", 15, 2),
        ("Past vertices", 0, 2), ("Low", 0, 1.99), ("High", 0, 2.01),
        ("Blue onset", 0, 2),
    ]:
        rows = []
        for d in dives:
            t = d.blue if label == "Blue onset" else d.start + d.warn(cutoff)[1] + delta
            read = lambda s: interpolate(d.profile, s)
            past = (lambda s: interpolate(d.profile, s, True)) if label == "Past vertices" else None
            rows.append((d.name, t, forecast(read, t, past)))
        show(label, rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    run(parser.parse_args().pdf)
