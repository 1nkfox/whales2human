"""Post hoc challenges to T-1273. See decisions.md before interpreting."""
from datetime import datetime, timezone
import itertools
from pathlib import Path
import runpy
import sys

import numpy as np
from scipy.special import expit, logit


check = runpy.run_path(str(Path(__file__).with_name("check.py")))
KEY, BETA = check["KEY"], check["BETA"]


def influence(primary):
    by_target = primary.groupby(["group", "b", "br"]).agg(
        gain=("gain", "mean"), run=("run", "first"), time=("time", "first"), y=("y", "first"))
    baseline = by_target.groupby(level=0).gain.mean()
    for g, d in by_target.groupby(level=0):
        for unit in ("br", "run"):
            blocks = d.reset_index().groupby(["b", unit]).gain.agg(["size", "sum"])
            omitted = (d.gain.sum() - blocks["sum"]) / (len(d)-blocks["size"])
            all_groups = baseline.mean() + (omitted-baseline[g])/3
            print(g, unit, "count", len(blocks), "group range", omitted.min(), omitted.max(),
                  "at", omitted.idxmin(), omitted.idxmax(), "overall", all_groups.min(),
                  all_groups.max(), "group flips", sum(omitted*baseline[g] < 0))
    windows = {"182": ("2017-07-01T17:36", "2017-07-01T22:18"),
               "186": ("2017-07-05T23:40", "2017-07-06T04:12")}
    means = [baseline["199"]]
    for g, dates in windows.items():
        lo, hi = (datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp() for s in dates)
        d = primary[primary.group == g]
        # Require both five-minute histories and the entire B target before cutoff.
        keep = d[(d.time-d.lag-300 >= lo) & (d.time+60 <= hi)]
        print(g, "pre-exposure", keep.y.sum(), len(keep), keep.gain.mean())
        means.append(keep.gain.mean())
    print("with 2005", np.mean(means))


def saving(rows, shift, wq):
    """Hold selected A bins fixed. Vary the lag input to the 2019 fit only."""
    # shift is the later letter's clock displacement minus the earlier's, in tenths.
    delta = rows.offset - rows.sign*shift/10
    k = rows.k.to_numpy()
    m = np.zeros(len(rows))
    for x, v in itertools.product((0, 1), repeat=2):
        weight = (k if x else 5-k) * (k-x if v else 4-k+x) / 20
        q = expit(rows.q_base + wq[8]*delta + wq[15]*(k-x) + wq[16]*v)
        m += weight * expit(logit(rows.h)+BETA*(x-q)).to_numpy()
    inc = BETA*rows.step/4
    return (rows.y*inc - np.log1p(m*np.expm1(inc))).to_numpy()


def envelope(pair, wq):
    """Upper bound over an entire real interval, with both orders at exact ties."""
    # Each history seen on the grid applies when 30 <= age at issue < 90 s.
    # Every possible row is represented since the full displacement span is <= 60 s.
    pair = pair.assign(sign=np.where(pair.a > pair.b, 1, -1),
                       age=np.rint(10*(pair.lag+pair.offset)).astype(int))
    radius = int(10*max(abs(pair.offset)))
    edges = set((pair.sign*(pair.age-300))) | set((pair.sign*(pair.age-900)))
    knots = sorted({-radius, 0, radius} | {x for x in edges if abs(x) <= radius})
    original = pair[pair.offset == 0].set_index(KEY)
    bounds = []
    # Check each knot itself and each open interval. Limits use the same bin
    # as the interior even when a different bin qualifies at the endpoint.
    for lo, hi in [(x, x) for x in knots] + list(zip(knots, knots[1:])):
        mid = (lo+hi)/2
        lag = pair.age - pair.sign*mid
        rows = pair[(lag >= 300) & (lag < 900)]
        assert rows.groupby(KEY).ar.nunique().eq(1).all()
        rows = rows.drop_duplicates(KEY).set_index(KEY).loc[original.index]
        left, right = saving(rows, lo, wq), saving(rows, hi, wq)
        if lo == hi == 0:
            np.testing.assert_allclose(left, original.gain, rtol=0, atol=1e-10)
        # All four possible q's are monotone in the same direction in lag.
        # Thus M, and hence each fixed-increment gain, is monotone too.
        upper = rows.weight @ np.maximum(left, right)
        bounds.append((upper, lo/10, hi/10, rows.weight @ left, rows.weight @ right))
    return max(bounds)


def clocks(d, wq):
    limits = []
    for g, group in d.groupby("group"):
        base = group[group.offset == 0]
        n = len(base.drop_duplicates(KEY[:2]))
        wt = (1 / base.groupby(KEY[:2]).size() / n).rename("weight")
        group = group.join(wt, on=KEY[:2])
        total = 0.
        for a, b in itertools.combinations(sorted(set(group.b)), 2):
            pair = group[group.a.isin([a, b]) & group.b.isin([a, b])]
            result = envelope(pair, wq)
            print(a, b, "upper, interval (s), limits", *result)
            total += result[0]
        print(g, "upper", total)
        limits.append(total)
    print("optimistic upper allowing inconsistent trio offsets", np.mean(limits))


if __name__ == "__main__":
    data, coef = check["verify"](*map(Path, sys.argv[1:]))
    influence(check["recount"](data))
    clocks(data, coef)
