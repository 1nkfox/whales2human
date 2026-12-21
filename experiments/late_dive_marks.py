"""T-577. One first-passage forecast per pair of shallow returns."""
import argparse
from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from itertools import islice
from math import exp
from pathlib import Path
import runpy

import numpy as np

MINUTE = 600  # tenths of a second
K = np.arange(1, 16)
NAMES = ("flat", "own", "both", "late", "reverse", "rotate", "fixed_last")
PIN = "ae185c0db20cdcd50f64b8f256432f0f54bb9828b752a8b13ca04b9e3c4ca694"


def position(mask):
    idx = np.flatnonzero(mask)
    if not len(idx) or len(idx) == len(mask):
        return 0.0
    return float(sum(2*idx+1-len(mask))) / (len(idx)*(len(mask)-1))


@dataclass
class Return:
    name: str
    track: object
    j: int
    start: int
    previous: int | None

    @property
    def row(self):
        return int(self.track.rows[self.j])

    @property
    def time(self):
        return int(self.track.ticks[self.j])

    @property
    def window(self):
        return slice(max(self.start, self.j-16), self.j-1)

    @property
    def marks(self):
        x = self.track.x[self.window]
        assert len(x) and np.isfinite(x).all()
        return x.astype(bool)

    def features(self):
        x = self.marks
        elapsed = len(x)+1-np.flatnonzero(x)[-1] if x.any() else 20
        previous = 15 if self.previous is None else min(15, self.previous)
        return (self.track.z[self.j]/10, self.track.z[self.j-1]/100,
                (self.j-self.start)/40, len(x)/15, x.sum()/5, elapsed/15,
                previous/15, int(self.previous is None), position(x))

    def outcomes(self):
        for k in range(1, 16):
            i = self.j+k
            if i >= len(self.track.z) or not np.isfinite(self.track.z[i]):
                return tuple(range(k, 17))
            if self.track.z[i] >= 30:
                return (k,)
        return (16,)


def returns(ref, name, s):
    last = None
    for j, start in ref["ascents"](s, 10):
        previous = None
        if last is not None:
            for k in range(last+1, j):
                if not np.isfinite(s.z[k]):
                    break
                if s.z[k] >= 30:
                    previous = k-last
                    break
        last = j
        r = Return(name, s, j, start, previous)
        window = s.x[r.window]
        if len(window) and np.isfinite(window).all():
            yield r


@dataclass
class Spell:
    group: str
    a: Return
    b: Return
    latest: int

    @property
    def age(self):
        return int(self.b.time-self.a.track.ticks[self.latest])

    def features(self):
        a, b = self.a, self.b
        depth = a.track.z
        return b.features() + a.features()[:-1] + (
            (b.time-a.time)/(5*MINUTE), depth[self.latest]/10, self.age/MINUTE,
            position(depth[a.window] >= 100))


def select(ref, root):
    single, paired, test = [], [], []
    for g, tracks in islice(ref["load"](root), 7):
        train = g in ref["TRAIN"]
        lookup = {(n, r.row): r for n, s in tracks.items() for r in returns(ref, n, s)}
        excluded = Counter()
        if train:
            for r in lookup.values():
                y = r.outcomes()
                if len(y) == 1:
                    single.append((r.features(), y[0]))
                else:
                    excluded["single censored"] += 1
        n = 0
        for row in ref["freeze"](tracks, 10, excluded):
            x, y = (lookup[row[k], row[k+"row"]] for k in ("a", "b"))
            if x.time == y.time:
                excluded["simultaneous"] += 1
                continue
            a, b = sorted((x, y), key=lambda r: r.time)
            i = int(a.track.ticks.searchsorted(b.time, side="right"))-1
            trial = Spell(g, a, b, i)
            assert b.time == row["t"] and 0 <= trial.age < MINUTE
            n += 1
            if train:
                label = b.outcomes()
                if len(label) == 1:
                    paired.append((trial.features(), label[0]))
                else:
                    excluded["pair censored"] += 1
            else:
                test.append(trial)
        print(g, "eligible individuals", len(lookup), "spells", n, dict(excluded))
    print("training individual", len(single), "paired", len(paired), "transfer", len(test))
    return single, paired, test


def estimate(pool, target=None):
    weights = np.array([1.0 if target is None else
                        exp(-2*np.mean(np.abs(np.subtract(x, target)))) for x, _ in pool])
    by_k = np.array([y <= K for _, y in pool])
    return (.5 + weights @ by_k)/(1+weights.sum())


def shift(p, q):
    odds = p/(1-p) * 2**(-q)
    return odds/(1+odds)


def rotations(x, fixed):
    end = int(np.flatnonzero(x)[-1]) if fixed and x.any() else len(x)
    if end < 2:
        return [position(x)]
    return [position(np.r_[np.roll(x[:end], i), x[end:]]) for i in range(1, end)]


def forecasts(trial, single, paired):
    x = trial.a.marks
    q = position(x)
    base = estimate(paired, trial.features())
    fixed = rotations(x, True)
    forecasts = [[estimate(single)], [estimate(single, trial.b.features())],
                 [base], [shift(base, q)], [shift(base, -q)],
                 [shift(base, v) for v in rotations(x, False)],
                 [shift(base, v) for v in fixed]]
    assert all(np.all(np.diff(p) >= -1e-12) for group in forecasts for p in group)
    return forecasts, any(v != q for v in fixed)


@dataclass
class Score:
    trial: Spell
    losses: np.ndarray   # possible first hit x forecast
    movable: bool

    @property
    def group(self):
        return self.trial.group

    @property
    def gain(self):
        return self.losses - self.losses[:, 3:4]


def evaluate(trial, single, paired, details):
    models, movable = forecasts(trial, single, paired)
    # Read the test outcome only after all forecasts have been issued.
    labels = trial.b.outcomes()
    truth = np.array([k <= K for k in labels])
    losses = np.stack([np.mean((np.array(ps)[:, None, :]-truth)**2, axis=(0, 2))
                       for ps in models], axis=1)
    s = Score(trial, losses, movable)
    a, b = trial.a, trial.b
    print("case", trial.group, a.name, a.row, b.name, b.row,
          "lead/age s", (b.time-a.time)/10, trial.age/10, "last change m",
          round(float(b.track.z[b.j]-b.track.z[b.j-1]), 4),
          "n,m,q", len(a.marks), a.marks.sum(), round(position(a.marks), 6),
          "movable", movable, "outcomes", labels[0], labels[-1],
          "gain", f"{s.gain[:, 2].min():+.9f}", f"{s.gain[:, 2].max():+.9f}")
    if details:
        for name, ps in zip(NAMES[:5], models[:5]):
            print(name, *[f"{v:.8f}" for v in ps[0]])
        for k, row in zip(labels, losses):
            print("loss", k, *[f"{v:.9f}" for v in row])
    return s


def summary(label, scores):
    groups = sorted({s.group for s in scores})
    print("summary", label, len(scores), groups,
          "nonzero", sum(position(s.trial.a.marks) != 0 for s in scores),
          "movable", sum(s.movable for s in scores))
    if not scores:
        return
    for attr in ("losses", "gain"):
        for op in (np.min, np.max):
            rows = [np.mean([op(getattr(s, attr), axis=0) for s in scores if s.group == g],
                            axis=0) for g in groups]
            print(label, attr, op.__name__, *[f"{v:.9f}" for v in np.mean(rows, axis=0)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("reference", type=Path, help="reviewed first_down.py at 3d73b971")
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    if sha256(args.reference.read_bytes()).hexdigest() != PIN:
        raise ValueError("Unexpected selector")
    single, paired, test = select(runpy.run_path(str(args.reference)), args.data)
    print("columns", *NAMES)
    scores = [evaluate(t, single, paired, args.details) for t in test]
    summary("transfer", scores)
    for g in sorted({s.group for s in scores}):
        summary(g, [s for s in scores if s.group == g])
        summary("omit-"+g, [s for s in scores if s.group != g])
    for row in scores:
        summary("drop-"+str(row.trial.b.row), [s for s in scores if s is not row])
    summary("complete", [s for s in scores if len(s.losses) == 1])
    summary("fresh", [s for s in scores if s.trial.age <= MINUTE/2])
    kept, ends = [], {}
    for s in sorted(scores, key=lambda s: s.trial.b.time):
        t = s.trial.b.time
        if t >= ends.get(s.group, -1):
            kept.append(s)
            ends[s.group] = t+15*MINUTE
    summary("disjoint", kept)


if __name__ == "__main__":
    main()
