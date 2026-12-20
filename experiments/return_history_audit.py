"""Rebuild the primary histories from source rows and fit by Newton steps. No scorer imports."""

import argparse
import csv
import hashlib
import math
from itertools import groupby
from pathlib import Path
from statistics import median

import numpy as np
import xlrd
from scipy.special import expit

S = 1_000_000_000
STEP = 250_000_000
TAGS = {
    "106a": "20140416",
    "114b": "20140424",
    "119a": "20140429",
    "061b": "20150302",
    "078a": "20150319",
    "085a": "20150326",
    "090a": "20150331",
}


def files(root):
    """Return (date, recording, local label, row, times)."""

    def t(x):
        return int(round(float(x) * S))

    paths = [("retagged/codas.csv", "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856")]
    for line in Path(__file__).with_name("inputs.sha256").read_text().splitlines():
        digest, name = line.split()
        if name == "S01/sperm-whale-dialogues.csv" or name.startswith("S04/"):
            paths.append((name, digest))
    for name, digest in paths:
        path = root / name
        with path.open("rb") as f:
            if hashlib.file_digest(f, "sha256").hexdigest() != digest:
                raise ValueError(name)
        if name.endswith(".xls"):
            rows = xlrd.open_workbook(str(path)).sheets()[0]
            if set(rows.col_values(1)[1:]) != {0, 1}:
                continue
            for j in range(1, rows.nrows):
                n, role, _, _, *values = rows.row_values(j)
                day = "20180520" if path.stem.startswith("sw140") else "20180523"
                clicks = [t(x) for x in values if x != ""]
                if len(clicks) > 1:
                    yield day, path.stem, int(role), j + 1, clicks
        else:
            with path.open(encoding="utf-8-sig", newline="") as f:
                lines = csv.reader(f)
                fields = next(lines)
                for j, values in enumerate(lines, 2):
                    rec = values[fields.index("REC")]
                    if "Tag" in fields:
                        if values[0] != "sw103a":
                            continue
                        day = "20160412"
                    elif rec[2:6] in TAGS:
                        day = TAGS[rec[2:6]]
                    else:
                        continue
                    n = int(values[fields.index("nClicks")])
                    if n < 2:
                        continue
                    a = fields.index("ICI1")
                    gaps = [t(v) for v in values[a : a + n - 1]]
                    start = t(values[fields.index("TsTo")])
                    yield (
                        day,
                        rec,
                        int(values[fields.index("Whale")]),
                        j,
                        [start + sum(gaps[:i]) for i in range(n)],
                    )


def lags(events, now):
    bins = [0] * 5
    for mark in events:
        gap = now - mark
        if 0 <= gap < 16 * STEP:
            bins[(gap // STEP).bit_length()] += 1
    return [math.log1p(count) for count in bins]


def rebuild(root):
    for (day, rec), batch in groupby(sorted(files(root)), key=lambda v: v[:2]):
        group = list(batch)
        roles = {v[2] for v in group}
        first = min(v[-1][0] for v in group)
        if len(roles) < 2 or max(v[-1][-1] for v in group) - first < 28 * S:
            continue
        for b in sorted(roles):
            own = sorted((times, row) for _, _, role, row, times in group if role == b)
            other = [v[-1] for v in group if v[2] != b]
            astart = [a[0] for a in other]
            rest = [u for a in other for u in a[1:]]
            for i, ((clicks, row), (nxt, target)) in enumerate(zip(own, own[1:])):
                s = clicks[0]
                before = [a[0] for a, j in own[: i + 1]]
                periods = [max(0.25, min(30, (v - u) / S)) for u, v in zip(before, before[1:])][-3:]
                for k in range(40):
                    now = s + k * STEP
                    mid = now + STEP // 2
                    y = int(nxt[0] <= now + STEP)
                    x = [1] + [int(z == k) for z in range(40)]
                    x.extend([math.log(periods[-1]) if i else 0, int(i == 0)])
                    x.extend(
                        math.log1p(sum(now - width * S < u <= now for u in events))
                        for events in (before, astart)
                        for width in (5, 30)
                    )
                    x.append(any(abs(s - u) <= S and u <= now for u in astart))
                    for stamps in ([u + S for u in astart], [a[-1] for a in other]):
                        x.append(any(10 * STEP < mid - u <= 14 * STEP for u in stamps))
                    if i:
                        z = [math.log((mid - s) / (S * p)) for p in (periods[-1], median(periods))]
                        p, q = [math.exp(-8 * u * u) for u in z]
                        width = min(2, math.log(max(periods) / min(periods)))
                        x.extend([p, q, z[0] > 0, z[1] > 0, width, q * width])
                    else:
                        q = 0.0
                        x.extend([0] * 6)
                    x.extend(lags(clicks[1:], now - S // 10))
                    x.extend(lags(astart, now))
                    x.extend([math.log1p(sum(s <= u <= now for u in astart)), now - first >= 30 * S])
                    arrivals = lags(rest, now - S // 10)
                    x.extend(arrivals + [q * int(any(arrivals[:2]))])
                    yield (day, rec, row, target, b, k, y), x
                    if y:
                        break


def refit(x, y):
    """Newton's method with an analytic Hessian, independent of the main optimizer."""
    beta = np.zeros(x.shape[1])
    penalty = np.eye(len(beta))
    penalty[0, 0] = 0
    for _ in range(30):
        p = expit(x @ beta)
        gradient = x.T @ (p - y) + penalty @ beta
        if abs(gradient).max() < 1e-8:
            return beta
        hessian = x.T @ (x * (p * (1 - p))[:, None]) + penalty
        beta -= np.linalg.solve(hessian, gradient)
    raise ValueError("refit failed to converge")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    expected = {}
    with args.output.open() as f:
        for line in f:
            if not line.startswith("bin "):
                continue
            tok = line.split()
            key = (tok[1], tok[2], *map(int, tok[3:8]))
            if key in expected:
                raise ValueError("duplicate forecast")
            expected[key] = np.array(tok[8:], float)
    keys, features = zip(*rebuild(args.root))
    x = np.array(features, float)
    days = np.array([k[0] for k in keys])
    y = np.array([k[-1] for k in keys])
    pred = np.stack([expected.pop(k) for k in keys])
    if expected or x.shape[1] != 74 or pred.shape != (len(keys), 7):
        raise ValueError("wrong sample or design")
    print("matched bins and intervals", len(keys), sum(k[5] == 0 for k in keys))
    # The original ending flag (column 49) belongs to just one model.
    error = np.zeros(7)
    dates = sorted(TAGS.values())
    for held in [*dates, None]:
        train = np.isin(days, [d for d in dates if d != held])
        score = (days == held) if held else ~train
        for j, n in enumerate((48, 49, 50, 56, 61, 68, 74)):
            cols = [k for k in range(n) if k != 49 or j == 2]
            model = x[:, cols]
            beta = refit(model[train], y[train])
            actual = expit(model[score] @ beta)
            error[j] = max(error[j], np.max(abs(actual - pred[score, j])))
    print("maximum probability differences", error)
    if not np.isfinite(error).all() or error.max() > 1e-5:
        raise ValueError("prediction mismatch")


if __name__ == "__main__":
    main()
