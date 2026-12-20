"""T-377. Does the order of the two rate measurements help?"""
import argparse
import csv
import io
import math
import sys
import zipfile
from bisect import bisect_left
from collections import Counter, defaultdict
from pathlib import Path
from typing import NamedTuple

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import buzz_peaks as bp


class Trial(NamedTuple):
    case: bp.Case
    x: list
    y: float
    d: float
    fine: bool
    keys: tuple
    count: int


def extra(path, tags):
    heading = {}
    bins = defaultdict(list)
    with zipfile.ZipFile(path) as archive:
        for table in ("btab", "ltab"):
            with archive.open("IsojunnoMiller_2018_"+table+".csv") as f:
                for line, r in enumerate(csv.DictReader(io.TextIOWrapper(f, newline="")), 2):
                    tag = r["ind"]
                    if tag not in tags:
                        continue
                    if table == "btab":
                        h = r["head_var"]
                        heading[r[""]] = float(h) if h not in ("NA", "") else math.nan
                    elif round(1000*float(r["duration"])) == 500:
                        s = round(1000*float(r["sfromtot"]))
                        rate = r["clickrate"]
                        bins[tag].append((s, float(rate) if rate not in ("NA", "") else math.nan,
                                          r["filtBool1"] == "TRUE", line))
    for seq in bins.values():
        seq.sort()
    return heading, bins


def trials(records, day, heading, bins):
    counts = Counter()
    result = []
    for c in bp.select(records, day):
        h = [heading[r.key] for r in (c.p, c.a, c.b)]
        if not all(0 <= v <= 1 for v in h):
            counts["heading"] += 1
            continue
        a = c.a
        origin = bp.seconds(bp.ON[day][a.tag])+bp.CORRECTION[a.tag]
        lo, hi = round((a.start-origin)*1000), round((a.end-origin)*1000)
        seq = bins[a.tag]
        group = seq[bisect_left(seq, (lo,)):bisect_left(seq, (hi-499,))]
        if len(group) < 4:
            counts["short"] += 1
            continue
        if (group[0][0]-lo >= 500 or hi-group[-1][0] >= 1000 or
                any(v[0]-u[0] != 500 for u, v in zip(group, group[1:]))):
            counts["coverage"] += 1
            continue
        rates = [r[1] for r in group]
        if not all(math.isfinite(v) and v >= 0 for v in rates):
            counts["missing"] += 1
            continue
        e, l = sum(rates[:2])/2, sum(rates[-2:])/2
        if e+l == 0:
            counts["zero"] += 1
            continue
        p, a_heading, y = map(math.sqrt, h)
        x = c.x()[:-1]+[p, a_heading, min(e, l), max(e, l), np.mean(rates)]
        result.append(Trial(c, x, y, (l-e)/(l+e), all(r[2] for r in group),
                            (group[0][3], group[-1][3]), len(group)))
    print(day, "filters", dict(counts), "retained", len(result),
          "A", len({r.case.a.key for r in result}), "bins",
          sum(r.count for r in {r.case.a.key: r for r in result}.values()))
    return result


def fit(rows):
    x = np.array([r.x for r in rows])
    y = np.array([r.y for r in rows])
    mu, sd = x.mean(0), x.std(0)
    sd[sd == 0] = 1
    z = (x-mu)/sd
    beta = np.linalg.solve(z.T@z+20*np.eye(len(mu)), z.T@(y-y.mean()))
    return lambda r: np.clip(y.mean()+((r.x-mu)/sd)@beta, .05, .95)


def evaluate(rows, predict, details):
    base = np.array([predict(r) for r in rows])
    d = np.array([r.d for r in rows])
    y = np.array([r.y for r in rows])
    repeat = np.array([r.x[-5] for r in rows])
    errors = (np.array([base, base+.025*d, base-.025*d, repeat]).T-y[:, None])**2
    keys = [r.case.a.key for r in rows]
    freq = Counter(keys)
    blocks = np.array([int(r.case.b.start//1800) for r in rows])
    print("direction", sum(d < 0), sum(d == 0), sum(d > 0),
          "max reuse", max(freq.values()), "wins", sum(errors[:, 1] < errors[:, 0]))
    p, q = np.mean(d*(y-base)), np.mean(d*d)
    print("quadratic", p, q, "second root", 2*p/q if q else None)

    def report(name, mask, equal=False):
        indices = np.flatnonzero(mask)
        if len(indices):
            w = [1/freq[keys[i]] if equal else 1 for i in indices]
            loss = np.average(errors[indices], axis=0, weights=w)
            print(name, len(indices), len({keys[i] for i in indices}),
                  *loss, "gain", 1-loss[1]/loss[0])
        else:
            print(name, "empty")

    report("all", np.ones(len(rows)))
    report("equal", np.ones(len(rows)), True)
    for tag in sorted({r.case.b.tag for r in rows}):
        report(tag, [r.case.b.tag == tag for r in rows])
    report("clean", [r.case.clean() for r in rows])
    report("fine", [r.fine for r in rows])
    report("later", [r.case.a.end > r.case.p.end for r in rows])
    report("overlap", [r.case.a.start < r.case.p.end and r.case.p.start < r.case.a.end
                       for r in rows])
    drops = [errors[blocks != k].mean(0) for k in set(blocks)]
    gains = [1-v[1]/v[0] for v in drops]
    print("omit", len(gains), min(gains), max(gains))
    if details:
        for r, b in zip(rows, base):
            print("trial", r.case.b.key, r.case.p.key, r.case.a.key,
                  *r.keys, r.y, r.d, b, b+.025*r.d, b-.025*r.d, r.x[-5])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    archive = bp.read(args.path, True)
    fields = extra(args.path, {key for tags in bp.ON.values() for key in tags})
    model = fit(trials(archive, bp.TRAIN, *fields))
    for date in (bp.JUL1, bp.JUL5):
        evaluate(trials(archive, date, *fields), model, args.details)
