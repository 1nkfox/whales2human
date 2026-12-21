"""T-481. Forecast two future depth samples on a second tagged whale."""

import argparse
import hashlib
import warnings
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
import rdata
from scipy.special import expit

SHA = "aba021b76f73f759ac98bc435e85faaca4320812a3526502917365b6cbdbd7b8"
PAIRS = {1: ("241a", "241b"), 3: ("244a", "245a"),
         8: ("255b", "255c"), 9: ("259a", "259b")}
STEP = np.log(1.5)
BAND = 75


@dataclass
class Track:
    row: np.ndarray
    time: np.ndarray  # integer tenths of a second
    base: np.ndarray
    depth: np.ndarray
    strokes: np.ndarray
    buzz: np.ndarray

    def covered(self, i):
        return (5 <= i < len(self.time) and self.base[i-5:i+1].all()
                and np.isfinite(self.depth[i-5:i+1]).all()
                and np.isfinite(self.strokes[i-5:i]).all()
                and np.isfinite(self.buzz[i-5:i]).all())

    def motion(self, i):
        z = self.depth[i]
        step = z - self.depth[i-1]
        return [z, step, abs(step), z - self.depth[i-5],
                self.strokes[i-1], self.strokes[i-5:i].mean()]


def read(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Unexpected S160W digest")
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", 'Missing constructor for R class "POSIX')
        obj = rdata.read_rda(path)
    m = obj["mtab"]
    m["base"] = obj["fitBool_baseline"]
    tracks = {}
    for pair in PAIRS.values():
        for name in pair:
            g = m[m.ind == "sw19_" + name]
            raw = g.datetime.to_numpy(float) * 10
            t = np.rint(raw).astype(np.int64)
            if (not len(t) or not np.all(abs(raw-t) < 1e-4)
                    or not np.all(np.diff(t) == 600)
                    or not g.BUZZ_pres.dropna().isin([0, 1]).all()):
                raise ValueError(f"Check minute clock or marks on {name}")
            tracks[name] = Track(g.index.to_numpy(int), t, g.base.fillna(False).to_numpy(bool),
                                 *(g[k].to_numpy(float, na_value=np.nan)
                                   for k in ("depth_first", "fluken", "BUZZ_pres")))
    return tracks


def opportunities(tracks, offset=0, reflect=False):
    records = []
    for group, pair in PAIRS.items():
        counts = Counter()
        for a, b in (pair, pair[::-1]):
            A, B = tracks[a], tracks[b]
            for i, t in enumerate(B.time):
                if not B.covered(i):
                    counts["B_history"] += 1
                    continue
                # j is the end boundary of A's cue bin, not its start.
                j = np.searchsorted(A.time, t-600-offset*10, side="right") - 1
                if not A.covered(j) or t-A.time[j]-offset*10 >= 1200:
                    counts["A_history_or_time"] += 1
                    continue
                lag = (t-A.time[j])/10 - offset
                center = (A.depth[j-1] + A.depth[j])/2
                z = B.depth[i]
                if min(z, center) < 100:
                    counts["shallow"] += 1
                    continue
                if abs(center-z) > BAND:
                    counts["outside"] += 1
                    continue
                future = B.depth[i+1:i+3]
                if len(future) != 2 or not (B.base[i+1:i+3].all() and np.isfinite(future).all()):
                    counts["followup"] += 1
                    continue
                if reflect:
                    center = 2*z - center
                gap = center-z
                x = (B.motion(i) + A.motion(j)
                     + [B.buzz[i-1], B.buzz[i-5:i].mean(), A.buzz[j-5:j-1].mean(),
                        lag, gap, abs(gap), abs(2*(z-B.depth[i-1]) - gap)])
                k = np.searchsorted(B.time, A.time[j-1]+offset*10, side="right") - 1
                prior = np.all(abs(B.depth[k-1:k+1]-center) <= BAND)
                delta = future - center
                records.append(dict(group=group, A=a, a_row=A.row[j-1], B=b, b_row=B.row[i],
                                    lag=lag, mark=int(A.buzz[j-1]), stay=int(np.all(abs(delta) <= BAND)),
                                    prior=int(prior), delta1=delta[0], delta2=delta[1],
                                    time=t, X=x))
                counts["kept"] += 1
        assert sum(counts.values()) == sum(len(tracks[n].row) for n in pair)
        if not offset and not reflect:
            print("experiment", group, "total", sum(counts.values()), dict(counts))
    return pd.DataFrame(records)


def logits(train, y, test):
    mean, sd = train.mean(axis=0), train.std(axis=0)
    sd[sd == 0] = 1

    def design(x):
        return np.column_stack((np.ones(len(x)), (x-mean)/sd))

    X = design(train)
    penalty = np.diag([0.] + [10.]*train.shape[1])
    w = np.zeros(X.shape[1])
    for _ in range(60):
        p = expit(X @ w)
        gradient = X.T @ (p-y) + penalty @ w
        if np.max(abs(gradient)) < 1e-8:
            return design(test) @ w
        hessian = X.T @ ((p*(1-p))[:, None] * X) + penalty
        w -= np.linalg.solve(hessian, gradient)
    raise ArithmeticError("Check logistic fit")


def loss(score, y):
    return np.logaddexp(0, score) - score*y


def predict(df):
    x = np.stack(df.pop("X"))
    for group in df.group.unique():
        test = df.group.to_numpy() == group
        for label, column in [("stay", "score"), ("mark", "expected")]:
            df.loc[test, column] = logits(x[~test], df[label].to_numpy()[~test], x[test])
    df["p"] = expit(df.score)
    df["q"] = expit(df.expected)
    df["residual"] = df.mark - df.q
    update = df.score + STEP*df.residual
    df["updated"] = expit(update)
    df["base"] = loss(df.score, df.stay)
    df["cue"] = loss(update, df.stay)
    df["slope"] = (df.p-df.stay)*df.residual
    df["gain"] = df.base-df.cue
    return df


def summary(name, df):
    stats = df.groupby("group")[["base", "cue", "gain", "slope"]].mean()
    print(name, len(df), "experiments", len(stats), " ".join(
        f"{k}={v:.8f}" for k, v in stats.mean().items()))
    return stats


def rotations(df):
    rng = np.random.default_rng(241)
    r = df.residual.to_numpy()
    rotated = np.empty((999, len(df)))
    blocks = df.groupby(["B", df.time // 36000]).indices
    for idx in blocks.values():
        start = rng.integers(len(idx), size=(len(rotated), 1))
        rotated[:, idx] = r[idx[(np.arange(len(idx)) - start) % len(idx)]]
    w = 1 / (df.groupby("group").group.transform("size") * df.group.nunique())
    new_loss = loss(df.score.to_numpy() + STEP*rotated, df.stay.to_numpy())
    gains = (df.base.to_numpy() - new_loss) @ w.to_numpy()
    tail = np.count_nonzero(gains >= df.gain @ w - 1e-12)
    mixed = sum(len(i) for i in blocks.values() if df.mark.iloc[i].nunique() == 2)
    print("rotations at least as good", tail, "/ 999, add-one", (tail+1)/1000,
          "central 95%", np.quantile(gains, [.025, .975]), "rows in mixed hours", mixed)
    return tail


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    tracks = read(args.file)
    df = predict(opportunities(tracks))
    print("lag seconds", sorted(df.lag.unique().tolist()))
    supported = 0
    for group, g in df.groupby("group"):
        counts = [g.mark.sum(), g.stay.sum()]
        supported += int(all(8 <= n <= len(g)-8 for n in counts))
        for flag, h in g.groupby("mark"):
            print(group, "mark", flag, "stay", h.stay.sum(), "/", len(h),
                  "already", h.prior.sum(), "better", (h.gain > 0).sum(),
                  "worse", (h.gain < 0).sum())
    stats = summary("primary", df)
    print(stats.to_string(float_format="%.8f"))
    omit = (stats.gain.sum()-stats.gain)/(len(stats)-1)
    print("omit from score", omit.round(8).to_dict())
    tail = rotations(df)
    gain = stats.gain
    if supported < 3:
        verdict = "inconclusive (support)"
    elif gain.mean() <= 0 or (gain < 0).sum() >= 2:
        verdict = "retire"
    elif gain.mean() >= .002 and (gain > 0).sum() >= 3 and omit.min() > 0 and tail < 50:
        verdict = "candidate pending specificity checks"
    else:
        verdict = "inconclusive"
    print("supported", supported, "decision", verdict)
    summary("prior not both inside", df[df.prior == 0])
    last, keep = {}, []
    for row in df.itertuples():
        if row.time >= last.get(row.B, 0) + 1200:
            last[row.B] = row.time
            keep.append(row.Index)
    summary("nonoverlap", df.loc[keep])
    summary("reflected", predict(opportunities(tracks, reflect=True)))
    for offset in (-20, 20):
        summary(f"clock {offset:+d}s", predict(opportunities(tracks, offset)))
    if args.details:
        columns = "group A a_row B b_row lag mark stay prior p q updated delta1 delta2"
        print(df[columns.split()].to_csv(index=False, lineterminator="\n"), end="")


if __name__ == "__main__":
    main()
