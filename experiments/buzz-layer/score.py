# /// script
# requires-python = ">=3.13,<3.14"
# dependencies = ["numpy==2.5.5", "pandas==3.1.2", "rdata==1.1.0", "xarray==2026.12.0", "scipy==1.17.1"]
# ///
"""T-442. Predict a new feeding buzz from two tags, holding out whole pairs."""

import argparse
import hashlib
import warnings
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
import rdata
from scipy.optimize import isotonic_regression, minimize
from scipy.special import expit

SHA = "aba021b76f73f759ac98bc435e85faaca4320812a3526502917365b6cbdbd7b8"
PAIRS = {
    "241": ("241a", "241b"),
    "245": ("244a", "245a"),
    "255": ("255b", "255c"),
    "259": ("259a", "259b"),
}
MINUTE = 600  # tenths of a second


@dataclass
class Tag:
    time: np.ndarray
    row: np.ndarray
    depth: np.ndarray
    strokes: np.ndarray
    mark: np.ndarray
    base: np.ndarray

    def covered(self, i):
        window = slice(i - 5, i)
        return (
            5 <= i < len(self.time)
            and self.base[window].all()
            and np.isfinite(self.depth[i - 5 : i + 1]).all()
            and np.isfinite(self.strokes[window]).all()
            and np.isfinite(self.mark[window]).all()
        )

    def history(self, i, caller=False):
        depth = self.depth[i - 5 : i + 1]
        steps = np.diff(depth)
        strokes = self.strokes[i - 5 : i]
        return [
            depth[-1],
            np.log(max(1.0, depth[-1])),
            steps[-1],
            steps[-2],
            abs(steps[-1]),
            depth[-1] - depth[0],
            abs(steps).sum(),
            strokes[-1],
            strokes.mean(),
            *self.mark[i - 5 : i - int(caller)],
        ]


def read(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Expected the S160W Supplementary_data.Rdata at 0a36e4c")
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", 'Missing constructor for R class "POSIX')
        data = rdata.read_rda(path)
    table = data["mtab"].assign(base=data["fitBool_baseline"])
    tags = {}
    for name in sum(PAIRS.values(), ()):
        h = table[table.ind == "sw19_" + name].sort_values("datetime")
        stamp = h.datetime.to_numpy() * 10
        time = np.rint(stamp).astype("int64")
        assert np.max(abs(stamp - time)) < 1e-4 and (np.diff(time) == MINUTE).all()
        assert h.index.is_unique and h.BUZZ_pres.dropna().isin([0, 1]).all()
        tags[name] = Tag(
            time,
            h.index.to_numpy(int),
            h.depth_first.to_numpy(float),
            h.fluken.to_numpy(float),
            h.BUZZ_pres.to_numpy(float),
            h.base.fillna(False).to_numpy(bool),
        )
    return tags


def select(tags):
    rows = []
    for pair, (left, right) in PAIRS.items():
        counts = Counter()
        for a, b in [(left, right), (right, left)]:
            donor, rec = tags[a], tags[b]
            for i, t in enumerate(rec.time):
                counts["all"] += 1
                if not rec.covered(i):
                    counts["B_history"] += 1
                    continue
                if rec.depth[i] < 100:
                    counts["B_depth"] += 1
                    continue
                if rec.mark[i - 1]:
                    counts["B_recent"] += 1
                    continue
                # j is the boundary AFTER A's cue. Neither history includes bin i on B.
                j = donor.time.searchsorted(t - 300, side="right") - 1
                if not donor.covered(j) or t - donor.time[j] >= 900:
                    counts["A_history"] += 1
                    continue
                if donor.depth[j - 1] < 100:
                    counts["A_depth"] += 1
                    continue
                if not rec.base[i]:
                    counts["outside"] += 1
                    continue
                if not np.isfinite(rec.mark[i]):
                    counts["unknown"] += 1
                    continue
                mid = donor.time[j] - MINUTE // 2
                z_a = donor.depth[j - 1 : j + 1].mean()
                z_b = np.interp(mid, rec.time[i - 2 : i + 1], rec.depth[i - 2 : i + 1])
                gap = abs(z_a - z_b)
                lag = (t - donor.time[j]) / 10
                own = rec.history(i)
                both = own + donor.history(j, caller=True) + [lag, gap, 100 / (100 + gap)]
                rows.append(
                    (
                        pair,
                        a,
                        donor.row[j - 1],
                        b,
                        rec.row[i],
                        t,
                        lag,
                        gap,
                        donor.mark[j - 1],
                        rec.mark[i],
                        not rec.mark[i - 3 : i].any(),
                        own,
                        both,
                    )
                )
                counts["kept"] += 1
        print("screen", pair, dict(counts))
    return pd.DataFrame(rows, columns="pair a ar b br t lag gap x y strict own both".split())


def predict(features, y, test):
    train = ~test
    z = np.stack(features)
    scale = z[train].std(axis=0)
    z = (z - z[train].mean(axis=0)) / np.where(scale == 0, 1, scale)
    design = np.column_stack((np.ones(len(z)), z))
    x, target = design[train], y[train]

    def objective(coef):
        eta = x @ coef
        loss = (np.logaddexp(0, eta) - target * eta).sum() + 5 * (coef[1:] @ coef[1:])
        gradient = x.T @ (expit(eta) - target)
        gradient[1:] += 10 * coef[1:]
        return loss, gradient

    fit = minimize(objective, np.zeros(x.shape[1]), jac=True, method="BFGS", tol=1e-7)
    if np.max(abs(fit.jac)) > 1e-4:
        raise RuntimeError(fit.message)
    return expit(design[test] @ fit.x)


def forecast(f):
    for pair in PAIRS:
        test = (f.pair == pair).to_numpy()
        for model, features, target in (
            ("history", f.own, f.y),
            ("p", f.both, f.y),
            ("q", f.both, f.x),
        ):
            f.loc[test, model] = predict(features, target.to_numpy(), test)
    f["residual"] = f.x - f.q
    f["factor"] = f.p * (1 - f.p)
    f["weight"] = 50 / (100 + f.gap)
    f["cue"] = f.p + f.factor * f.residual * f.weight
    f["reverse"] = 2 * f.p - f.cue
    f["constant"] = f.p + 0.25 * f.factor * f.residual
    f["saved"] = (f.y - f.p) ** 2 - (f.y - f.cue) ** 2
    f["near"] = f.gap <= 100
    f["mass"] = 1 / (len(PAIRS) * f.groupby("pair").y.transform("size"))


def ceiling(f):
    """Maximum saving for the fixed p, q and any decreasing weight in [0,1]."""
    r = f.factor * f.residual
    # A row saves 2*u*w - v*w**2. Pool exact ties before imposing the order.
    terms = pd.DataFrame({"u": f.mass * r * (f.y - f.p), "v": f.mass * r**2})
    pooled = terms.groupby(f.gap, sort=True).sum()
    u, v = pooled.to_numpy().T
    fit = isotonic_regression(u / v, weights=v, increasing=False)
    w = np.clip(fit.x, 0, 1)
    return np.sum(2 * u * w - v * w**2)


def shifts(f):
    rng = np.random.default_rng(20261221)
    residual = f.residual.to_numpy()
    shuffled = residual.copy()
    groups = f.groupby(["a", "near"]).indices.values()
    error = (f.y - f.p).to_numpy()
    update = (f.weight * f.factor).to_numpy()
    mass = f.mass.to_numpy()
    observed = mass @ f.saved.to_numpy()
    draws = []
    for _ in range(999):
        for idx in groups:
            if len(idx) > 1:
                shuffled[idx] = np.roll(residual[idx], rng.integers(1, len(idx)))
        diff = update * shuffled
        draws.append(mass @ (diff * (2 * error - diff)))
    extreme = np.sum(np.array(draws) >= observed - 1e-14)
    print(f"shifts mean saving {np.mean(draws):+.8f}, >= observed {extreme}/999")
    return (1 + extreme) / 1000


def report(f):
    models = ["history", "p", "cue", "constant", "reverse"]
    losses = f[models].sub(f.y, axis=0).pow(2).groupby(f.pair).mean()
    print(losses.assign(saved=losses.p - losses.cue).to_string(float_format="%.8f"))
    supported = min(f.near.sum(), (~f.near).sum()) >= 30
    for pair, g in f.groupby("pair"):
        supported &= len(g) >= 40 and g.y.sum() >= 5 and min(g.x.sum(), len(g) - g.x.sum()) >= 5
        blocks = g.saved.groupby(g.t // 6000).agg(["sum", "size"])
        omit = (g.saved.sum() - blocks["sum"]) / (len(g) - blocks["size"])
        print(
            pair,
            "drop block",
            len(blocks),
            f"{omit.min():+.8f}..{omit.max():+.8f}",
            "lag (s)",
            sorted(set(g.lag)),
        )
    for label, data in [("pair", f), ("caller", f), ("depth", f), ("strict", f[f.strict])]:
        key = {"caller": "a", "depth": "near"}.get(label, "pair")
        for name, g in data.groupby(key):
            rates = [f"{int(g.y[g.x == x].sum())}/{sum(g.x == x)}" for x in [1, 0]]
            print(
                label,
                name,
                "with/without",
                *rates,
                "help/tie/hurt",
                (g.saved > 0).sum(),
                (g.saved == 0).sum(),
                (g.saved < 0).sum(),
                f"saved {g.saved.mean():+.8f}",
            )
    avg = losses.mean()
    saving = losses.p - losses.cue
    leave = (saving.sum() - saving) / (len(PAIRS) - 1)
    strict = f[f.strict].groupby("pair").saved.mean()
    tail = shifts(f)
    print("equal pairs", " ".join(f"{k}={v:.8f}" for k, v in avg.items()))
    print("omit pair", " ".join(f"{k}={v:+.8f}" for k, v in leave.items()))
    print(
        f"saving {saving.mean():+.8f}, strict {strict.mean():+.8f}, "
        f"tail {tail:.3f}, hindsight ceiling {ceiling(f):.8f}"
    )
    verdict = "INCONCLUSIVE"
    if supported:
        if (
            saving.mean() < 0.001
            or avg.cue >= min(avg.history, avg.constant)
            or (saving > 0).sum() < 3
            or saving["241"] <= 0
        ):
            verdict = "RETIRE"
        elif leave.min() > 0 and len(strict) == len(PAIRS) and strict.mean() > 0 and tail <= 0.05:
            verdict = "CANDIDATE"
    print(verdict)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    cases = select(read(args.archive))
    forecast(cases)
    report(cases)
    if args.details:
        columns = "pair a ar b br lag gap x y strict history p q cue constant reverse saved"
        print("row", columns)
        for case in cases[columns.split()].itertuples(index=False, name=None):
            print("row", *case)
