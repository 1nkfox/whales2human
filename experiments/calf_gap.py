"""T-371. Next calf-like click after an adult-like arrival, Fig. 3 of S-T18."""
import argparse
import hashlib
import zlib
from bisect import bisect_left, bisect_right
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from statistics import mean, median

SHA = "01387e071c0ba05f8888f8b0b9d69d581d850291fb56a184e8ef9ebfa49ea0cf"
# Milliseconds per PDF point, measured between labelled ticks in m–p.
SCALE = (100000 / 63.120, 1000000 / 68.961, 2000000 / 85.369, 600000 / 84.370)
TOL = 0.0021  # points


def panels(path):
    """Only for these exact bytes. Page 6, object 159, panels e–p."""
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA:
        raise ValueError("Expected the S-T18 author copy. Check SHA-256.")
    raw = data.split(b"\n159 0 obj\n")[1].split(b"stream\n", 1)[1]
    blocks = zlib.decompress(raw).decode("latin1").split(" re\n")[7:19]
    result = []
    for block in blocks:
        # Each panel resets to page coordinates. Dots start at their
        # right edge and reach the left edge after two cubic curves.
        x = y = 0
        curves, points = [], []
        for line in block.splitlines():
            if line.endswith(" cm"):
                assert line.startswith("1 0 0 1 ")
                dx, dy = map(float, line.split()[4:6])
                x += dx
                y += dy
            if line == "0 0 m":
                curves = []
            if line.endswith(" c"):
                curves.append(float(line.split()[-3]))
            if line == "f" and len(curves) == 4:
                assert -1.76 < curves[1] < -1.73
                points.append((x + curves[1], x, y))
                curves = []
        result.append(points)
    assert [len(g) for g in result] == [297, 2259, 4246, 1092, 450, 3117,
                                         4847, 1841, 457, 3283, 5453, 1914]
    return result


@dataclass(frozen=True)
class Mark:
    row: int
    t: float  # ms, arbitrary common origin per panel
    ipi: float
    angle: float | None
    level: float | None
    calf: bool


def marks(groups, d, edge=0, margin=0):
    def positions(group):
        return [((lo + hi + edge * (hi - lo)) / 2, y) for lo, hi, y in group]

    def lookup(group, zero, step):
        xy = sorted(positions(group))
        xs = [x for x, y in xy]

        def unique(x):
            i = bisect_left(xs, x - TOL)
            if bisect_right(xs, x + TOL) == i + 1:
                return (xy[i][1] - zero) / step
        return unique

    angle = lookup(groups[d + 4], 233.721, .29219)
    level = lookup(groups[d + 8], 144.161 - 56.042, .56042)
    for row, (x, y) in enumerate(positions(groups[d]), 1):
        ipi = .5 + (y - 267.764) / 15.862
        a, l = angle(x), level(x)
        calf = ipi < 2 - margin and a is not None and l is not None and l >= 154
        yield Mark(row, x * SCALE[d], ipi, a, l, calf)


@dataclass(frozen=True)
class Forecast:
    d: int
    h: tuple  # three most recent B marks
    issue: float
    cue: Mark | None = None

    @property
    def anchor(self):
        return self.h[-1].t

    @property
    def gaps(self):
        x, y, z = self.h
        return y.t - x.t, z.t - y.t

    @property
    def period(self):
        return (self.anchor - self.h[0].t) / 2

    @property
    def angle(self):
        return median(m.angle for m in self.h)

    def regular(self):
        g = self.gaps
        a = [m.angle for m in self.h]
        return (280 <= min(g) and max(g) <= min(900, 1.25 * min(g))
                and max(a) - min(a) <= 15)


def issue_calls(stream, d, counts, margin=0, loud=False):
    """Walk the IPI panel forward. Only look through the angle join deadline."""
    history = []
    first = True
    wait = TOL * SCALE[d]
    times = [m.t for m in stream]
    for a in stream:
        if a.calf:
            history.append(a)
            first = True
        if a.ipi <= 2:
            continue
        if not first:
            counts["repeat"] += 1
            continue
        first = False
        if (a.angle is None or a.ipi <= 2 + margin or
                (loud and (a.level is None or a.level < 154))):
            counts["source"] += 1
            continue
        f = Forecast(d, tuple(history[-3:]), a.t + wait, a)
        if len(f.h) < 3 or not f.regular():
            counts["history"] += 1
        elif abs(f.angle - a.angle) < 20:
            counts["angle"] += 1
        elif not .20 <= (a.t - f.anchor) / f.period <= .75:
            counts["phase"] += 1
        elif f.issue >= f.anchor + f.period or any(
                m.ipi < 2 for m in stream[bisect_right(times, f.anchor):
                                           bisect_right(times, f.issue)]):
            counts["too_late"] += 1
        else:
            # A cannot share a matched angle dot with any B.
            assert all(a.angle != b.angle for b in f.h)
            counts["issued"] += 1
            yield f


def controls(stream, f, used):
    """Match on earlier gaps and angle, preserving elapsed fraction at issue."""
    phase = (f.issue - f.anchor) / f.period
    history, choices = [], []
    for i, m in enumerate(stream):
        if not m.calf:
            continue
        history.append(m)
        dt = abs(m.t - f.anchor)
        if len(history) < 3 or not 2000 <= dt <= 60000 or m.row in used:
            continue
        h = tuple(history[-3:])
        issue = m.t + phase * (m.t - h[0].t) / 2
        g = Forecast(f.d, h, issue)
        if not g.regular() or abs(g.angle - f.angle) > 15:
            continue
        if i + 1 < len(stream) and stream[i + 1].t <= issue:
            continue
        cost = (sum(abs(a - b) for a, b in zip(g.gaps, f.gaps)) / 40
                + abs(g.angle - f.angle) / 10 + dt / 60000)
        choices.append((cost, m.row, g))
    for _, row, g in sorted(choices)[:5]:
        used.add(row)
        yield g


@dataclass(frozen=True)
class Result:
    f: Forecast
    run: int
    target: Mark
    others: tuple

    @property
    def actual(self):
        return self.target.t - self.f.anchor

    @property
    def residual(self):
        return self.actual - self.f.period

    @property
    def gain(self):
        return abs(self.residual) - abs(self.residual - .2 * self.f.period)


def score(stream, f, run):
    others = []
    for m in stream:
        if m.t <= f.issue:
            continue
        if m.t > f.anchor + 2 * f.period:
            break
        if m.calf:
            return Result(f, run, m, tuple(others))
        others.append(m)


def summary(label, results):
    if not results:
        print(label, "none")
        return
    pace = mean(abs(r.residual) for r in results)
    gain = mean(r.gain for r in results)
    last = mean(abs(r.actual - r.f.gaps[1]) for r in results)
    wins = sum(r.gain > 0 for r in results)
    print(f"{label:18} {len(results):3}  last {last:6.2f}  mean {pace:6.2f}  "
          f"delayed {pace-gain:6.2f}  saved {gain:+7.2f}  wins {wins}")


def compare(groups, label, edge=0, margin=0, loud=False, full=False):
    results, pairs = [], []
    run = 0
    for d in range(4):
        stream = sorted(marks(groups, d, edge, margin), key=lambda m: m.t)
        counts = Counter()
        calls = list(issue_calls(stream, d, counts, margin, loud))
        if full:
            print("Dive", d + 1, "IPI", len(stream), "B", sum(m.calf for m in stream),
                  "long", sum(counts.values()), dict(counts))
        prev, used = -float("inf"), set()
        for f in calls:
            run += f.cue.t - prev > 10000
            prev = f.cue.t
            matches = list(controls(stream, f, used)) if full else []
            r = score(stream, f, run)
            if not r:
                print(label, d+1, f.cue.row, "no verified return within 2P")
                continue
            results.append(r)
            if full:
                cs = [score(stream, g, run) for g in matches]
                pairs.append((r, [c for c in cs if c]))
                print(f" run {run} B", *(m.row for m in f.h), "A", f.cue.row,
                      "B", r.target.row, "issue/P", round((f.issue-f.anchor)/f.period, 3),
                      "P delayed actual saved",
                      *(f"{v:.2f}" for v in (f.period, 1.2*f.period, r.actual, r.gain)),
                      "other", [m.row for m in r.others],
                      "controls", [g.h[-1].row for g in matches], "scored", len(pairs[-1][1]))
    summary(label, results)
    if full and results:
        diagnostics(results, pairs)
    return results


def diagnostics(rows, pairs):
    def average_gain(rs):
        return mean(r.gain for r in rs)

    for d in sorted(set(r.f.d for r in rows)):
        summary(f"Dive {d+1}", [r for r in rows if r.f.d == d])
    for slower in (True, False):
        summary(f"slowing {slower}", [r for r in rows
                                    if (r.f.gaps[1] > r.f.gaps[0]) == slower])
    summary("clean return", [r for r in rows if not r.others
                             and abs(r.target.angle - r.f.angle) <= 15])
    runs = {r.run: [x for x in rows if x.run == r.run] for r in rows}
    summary("first in run", [rr[0] for rr in runs.values()])
    print("Equal-run saving", round(mean(map(average_gain, runs.values())), 2))
    if len(runs) > 1:
        print("Drop one run", [round(average_gain([r for r in rows if r.run != k]), 2)
                               for k in runs])
    matched = [(r, cs) for r, cs in pairs if cs]
    if matched:
        summary("matched cues", [r for r, cs in matched])
        summary("decoys (pooled)", [x for r, cs in matched for x in cs])
        print("Cue minus decoy saving, equal sets",
              round(mean(r.gain - average_gain(cs) for r, cs in matched), 2))
    # Piecewise-linear absolute loss: minima at zero or a residual breakpoint.
    for relative in (False, True):
        scales = [r.f.period if relative else 1 for r in rows]
        def error(k):
            return mean(abs(r.residual - k*s) for r, s in zip(rows, scales))
        candidates = [0] + [max(0, r.residual/s) for r, s in zip(rows, scales)]
        best = min(candidates, key=error)
        print("Best extra", "fraction" if relative else "ms", round(best, 5),
              "saved", round(error(0)-error(best), 3))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    data = panels(parser.parse_args().pdf)
    compare(data, "primary", full=True)
    compare(data, "left edges", edge=-1)
    compare(data, "right edges", edge=1)
    compare(data, "IPI margin", margin=.1)
    compare(data, "A >=154 dB", loud=True)
