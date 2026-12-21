"""Rebuild layer-stay forecasts from the caller forward with pyreadr and BFGS."""

import argparse
import hashlib
import io
from bisect import bisect_left, bisect_right
from pathlib import Path

import numpy as np
import pandas as pd
import pyreadr
import rdata
from scipy.optimize import minimize
from scipy.special import expit

PAIRS = {1: ("241a", "241b"), 3: ("244a", "245a"),
         8: ("255b", "255c"), 9: ("259a", "259b")}
SHA = "aba021b76f73f759ac98bc435e85faaca4320812a3526502917365b6cbdbd7b8"


def read(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Unexpected S160W bytes")
    raw = pyreadr.read_r(str(path))
    m = raw["mtab"]
    m["valid"] = raw["fitBool_baseline"].iloc[:, 0].fillna(False).to_numpy(bool)
    # pyreadr loses the R row names. Verify the tag order before attaching them.
    named = rdata.read_rda(path)["mtab"]
    np.testing.assert_array_equal(m.ind.to_numpy(), named.ind.to_numpy())
    m["row"] = named.index.to_numpy(int)
    m["tick"] = m.datetime.dt.round("100ms").dt.as_unit("ns").astype("int64") // 100_000_000
    tags = {}
    for pair in PAIRS.values():
        for tag in pair:
            h = m[m.ind == "sw19_" + tag]
            if len(h) < 8 or not (np.diff(h.tick) == 600).all():
                raise ValueError(f"Check minute clock on {tag}")
            tags[tag] = list(h[["tick", "valid", "row", "depth_first", "fluken", "BUZZ_pres"]]
                             .itertuples(index=False))
    return tags


def history(w):
    if not all(r.valid and np.isfinite(r.depth_first) for r in w):
        return None
    if not all(np.isfinite(r.fluken) and r.BUZZ_pres in (0, 1) for r in w[:-1]):
        return None
    depth = w[-1].depth_first
    step = depth - w[-2].depth_first
    return [depth, step, abs(step), depth - w[0].depth_first,
            w[-2].fluken, sum(r.fluken for r in w[:-1]) / 5]


def cases(tags):
    for group, pair in PAIRS.items():
        for a, b in (pair, pair[::-1]):
            sender, recipient = tags[a], tags[b]
            times = [r.tick for r in recipient]
            for j in range(4, len(sender) - 1):
                cue, end = sender[j:j+2]
                i = bisect_left(times, end.tick + 600)
                if i < 5 or i + 2 >= len(times) or times[i] >= end.tick + 1200:
                    continue
                left, right = sender[j-4:j+2], recipient[i-5:i+1]
                xa, xb = history(left), history(right)
                if xa is None or xb is None:
                    continue
                center = (cue.depth_first + end.depth_first) / 2
                gap = center - xb[0]
                if min(center, xb[0]) < 100 or abs(gap) > 75:
                    continue
                future = recipient[i+1:i+3]
                if not all(r.valid and np.isfinite(r.depth_first) for r in future):
                    continue
                k = bisect_right(times, cue.tick)
                prior = all(abs(r.depth_first - center) <= 75 for r in recipient[k-2:k])
                d1, d2 = (r.depth_first - center for r in future)
                stay = max(abs(d1), abs(d2)) <= 75
                lag = (times[i] - end.tick) / 10
                x = xa + xb + [sum(r.BUZZ_pres for r in left[:4]) / 4, right[-2].BUZZ_pres,
                               sum(r.BUZZ_pres for r in right[:-1]) / 5, lag, gap, abs(gap),
                               abs(gap - 2 * xb[1])]
                yield (group, a, cue.row, b, recipient[i].row, lag, int(cue.BUZZ_pres),
                       int(stay), int(prior), d1, d2, x)


def logits(x, y, test):
    train = x[~test]
    scale = train.std(0)
    z = np.column_stack((np.ones(len(x)), (x - train.mean(0)) / np.where(scale, scale, 1)))
    u, target = z[~test], y[~test]

    def objective(w):
        s = u @ w
        cost = np.logaddexp(0., s * (1 - 2 * target)).sum() + 5 * (w[1:] @ w[1:])
        grad = (expit(s) - target) @ u + np.r_[0., 10 * w[1:]]
        return cost, grad

    fit = minimize(objective, np.zeros(z.shape[1]), jac=True, method="BFGS", tol=1e-10)
    if np.max(abs(fit.jac)) > 1e-5:
        raise ValueError("Check optimizer convergence")
    return z[test] @ fit.x


def check(source, details):
    columns = "group A a_row B b_row lag mark stay prior".split()
    offsets = ["delta1", "delta2"]
    data = pd.DataFrame(cases(read(source)), columns=columns + offsets + ["x"]).sort_values("b_row")
    text = details.read_text(encoding="utf-8-sig")
    start = text.index(",".join(columns))
    given = pd.read_csv(io.StringIO(text[start:])).sort_values("b_row")
    np.testing.assert_array_equal(data[columns].to_numpy(), given[columns].to_numpy())
    np.testing.assert_allclose(data[offsets], given[offsets], atol=1e-8, rtol=0)
    x, y, mark = np.stack(data.x), data.stay.to_numpy(), data.mark.to_numpy()
    losses = []
    for group in PAIRS:
        test = data.group.to_numpy() == group
        base = logits(x, y, test)
        q = expit(logits(x, mark, test))
        update = base + np.log(1.5) * (mark[test] - q)
        probs = np.column_stack((expit(base), q, expit(update)))
        delta = abs(probs - given.loc[test, ["p", "q", "updated"]].to_numpy())
        np.testing.assert_allclose(delta, 0, atol=1e-7)
        loss = np.logaddexp(0., (1 - 2 * y[test]) * np.stack((base, update))).mean(1)
        losses.append(loss)
        print(group, f"{sum(y[test])}/{sum(test)}", *loss, "max discrepancy", delta.max())
    print("Equal pairs", *np.mean(losses, axis=0))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("details", type=Path)
    args = parser.parse_args()
    check(args.source, args.details)
