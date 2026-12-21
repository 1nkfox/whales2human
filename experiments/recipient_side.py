"""T-612. At the same opening, which tag gains more from the midpoint?"""
import argparse
from collections import Counter, defaultdict
import csv
from dataclasses import dataclass
from math import floor, isfinite
from pathlib import Path
from statistics import mean
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import paired_descent as pd

EPS = 1e-12
SOURCE = "dswp-2014-2016-retagged-maor-2025.csv"


def annotation(root):
    by_tag = defaultdict(list)
    pd.checked(root, "S19A/"+SOURCE) if "S19A/"+SOURCE in pd.HASHES else None
    path = root / "S19A" / SOURCE
    import hashlib
    if hashlib.sha256(path.read_bytes()).hexdigest() != pd.HASHES["retagged/"+SOURCE]:
        raise ValueError("Check S19A release")
    with path.open(newline="") as stream:
        for r in csv.DictReader(stream):
            by_tag[r["Tag"][2:]].append(r)
    return by_tag


def focal(c, marks):
    rows = [r for r in marks[c.tag] if abs(float(r["TsTo"])-c.times[0]) <= 1e-6]
    if len(rows) != 1:
        return "missing" if not rows else "multiple"
    r = rows[0]
    if float(r["nClicks"]) < 5 or any(abs(float(r[f"ICI{i}"])-gap) > .002
                                      for i, gap in enumerate(c.gaps, 1)):
        return "gaps"
    return r["Focal"] or "blank"


def windows(c, trace, shift):
    i = floor(c.times[0]*10)-10+shift
    j = floor(c.times[4]*10)+shift
    if i < 54 or j+55 >= trace.shape[1]:
        return None
    prior, later, depth = map(float, (trace[1, i], trace[1, j+55], trace[0, j]))
    if all(map(isfinite, (prior, later, depth))):
        return prior, later, max(0., depth)/5


@dataclass(frozen=True)
class Case:
    day: str
    pair: str
    ids: tuple
    fast: bool
    labels: tuple
    contrast: float
    capped: float
    closing: float


def compare(trial, traces, marks, shift, details):
    a, b = trial.caller, trial.listener
    va, vb = [windows(c, traces[c.tag], shift) for c in (a, b)]
    if va is None or vb is None:
        print("skip", shift, *trial.ids)
        return None
    x, u, ca = va
    y, v, cb = vb
    mid = (x+y)/2
    ea, ma, eb, mb = abs(u-x), abs(u-mid), abs(v-y), abs(v-mid)
    contrast = (eb-mb)-(ea-ma)
    shared = (x-y)*((u-x)+(v-y))
    assert abs((eb**2-mb**2)-(ea**2-ma**2)-shared) < EPS
    assert contrast*shared >= -EPS

    def cap_gain(p, q, cap):
        return abs(q-max(-cap, p))-abs(q-max(-cap, mid))

    capped = cap_gain(y, v, cb)-cap_gain(x, u, ca)
    closing = abs(x-y)-abs(u-v)
    labels = focal(a, marks), focal(b, marks)
    if details:
        print("case", shift, *trial.ids, a.tag, b.tag, int(b.fast), *labels,
              ea, ma, eb, mb, contrast, capped, shared, closing)
    return Case(a.tag[:3], a.tag+"-"+b.tag, trial.ids, b.fast, labels, contrast, capped, closing)


def groups(rows, attr):
    blocks = defaultdict(list)
    for c in rows:
        blocks[getattr(c, attr)].append(c)
    return blocks


def swaps(values):
    total = sum(values)
    for i, v in enumerate(sorted(values, reverse=True)):
        if total <= EPS:
            return i
        total -= 2*v
    return len(values)


def report(name, rows):
    diffs, rotations = [], []
    for day, block in sorted(groups(rows, "day").items()):
        fast = [c.contrast for c in block if c.fast]
        slow = [c.contrast for c in block if not c.fast]
        print(name, day, len(fast), len(slow), mean(fast) if fast else None,
              mean(slow) if slow else None, "swaps", swaps(fast) if fast else None)
        if not fast or not slow:
            continue
        diffs.append(mean(fast)-mean(slow))
        # All other positions in the same direction occur once at each mark.
        mass = 0.
        for seq in groups(block, "pair").values():
            n = sum(c.fast for c in seq)
            for c in seq:
                p = (n-c.fast)/(len(seq)-1) if len(seq) > 1 else n
                mass += p*c.contrast
        rotations.append(mass/len(fast)-(sum(fast)+sum(slow)-mass)/len(slow))
        print(name, day, "difference rotated", diffs[-1], rotations[-1])
    if diffs:
        print(name, "dates difference rotated", len(diffs), mean(diffs), mean(rotations))


def run(root, details):
    marks = annotation(root)
    links, _ = pd.link(*pd.read_calls(root), .002)
    traces = {c.tag: pd.movement(root, c.tag) for link in links for c in link}
    _, broad = pd.select(links, traces)
    samples = {}
    for shift in (0, -150):
        cases = [compare(t, traces, marks, shift, details) for t in broad]
        samples[shift] = [c for c in cases if c is not None]
    rows = samples[0]
    print("labels", Counter(c.labels for c in rows))
    for pair, block in sorted(groups(rows, "pair").items()):
        for flag in (True, False):
            sub = [c for c in block if c.fast == flag]
            if sub:
                print(pair, flag, len(sub), mean(c.contrast for c in sub),
                      "B wins ties", sum(c.contrast > EPS for c in sub),
                      sum(abs(c.contrast) <= EPS for c in sub))
    print("signs", Counter((c.fast, c.contrast > EPS, c.closing > EPS)
                            for c in rows if abs(c.contrast) > EPS))
    report("primary", rows)
    common = {c.ids for c in rows} & {c.ids for c in samples[-150]}
    for shift, subset in samples.items():
        report("common"+str(shift), [c for c in subset if c.ids in common])
    report("confirmed-labels", [c for c in rows if c.labels == ("1.0", "0.0")])
    from dataclasses import replace
    report("surface", [replace(c, contrast=c.capped) for c in rows])
    report("omit-1350", [c for c in rows if c.ids != (1350, 1501)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    run(args.data, args.rows)
