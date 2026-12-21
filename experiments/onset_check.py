"""Rebuild the scored intervals from row locators. Use after onset.py --details."""

import csv
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import xlrd
from scipy.special import expit


def micro(x):
    return round(float(x) * 1e6)


def verify(folder, log):
    inputs = defaultdict(dict)
    for filename in ["dialogues.csv", "roles.csv"]:
        for row, f in enumerate(csv.DictReader((folder / filename).open()), 2):
            if filename == "roles.csv" and f["Tag"] != "sw103a":
                continue
            t = micro(f["TsTo"])
            pulses = [t]
            for k in range(1, int(float(f["nClicks"]))):
                pulses.append(pulses[-1] + micro(f["ICI" + str(k)]))
            is_b = f.get("Focal", f["Whale"]) in ("1", "1.0")
            inputs[f["REC"]][row] = (is_b, pulses)
    for line in Path(__file__).with_name("inputs.sha256").read_text().splitlines():
        _, name = line.split()
        if not name.startswith("S04/"):
            continue
        p = folder / name
        sh = xlrd.open_workbook(str(p)).sheet_by_index(0)
        for k in range(1, sh.nrows):
            inputs[p.stem][k + 1] = (
                sh.cell_value(k, 1) == 1,
                [micro(x) for x in sh.row_values(k)[4:] if x != ""],
            )
    calls = {}
    for rec, record in inputs.items():
        bad = set()
        pulses = sorted((t, n) for n, (_, xs) in record.items() for t in xs)
        for n, (b, xs) in record.items():
            if not b and any(abs(xs[0] - t) <= 2000 and n != k for t, k in pulses):
                bad.add(n)
        calls[rec] = (
            np.array(
                sorted(xs[0] for n, (b, xs) in record.items() if not b and n not in bad), dtype=int
            ),
            sorted((xs[0], n) for n, (b, xs) in record.items() if b),
            np.array([t for t, n in pulses if not record[n][0]]),
        )
    rows, features, target, groups, lags = [], [], [], [], []
    observed = set()
    for line in log.read_text().splitlines():
        if line.startswith("trigger "):
            _, d, r, n, j, m, lag, hit, _, _ = line.split()
            assert inputs[r][int(m)][1][0] - inputs[r][int(j)][1][0] == int(lag)
            assert int(hit) == (int(lag) <= 200000)
            observed.add((r, int(n), int(j), int(m)))
        if not line.startswith("case "):
            continue
        _, d, r, n, m, nbins, hit, _loss0, _loss1, gain = line.split()
        n, m = int(n), int(m)
        a, b, raw = calls[r]
        first, second = inputs[r][n][1], inputs[r][m][1]
        left, right = first[0], second[0]
        u = b.index((left, n))
        assert b[u + 1] == (right, m)
        diff = right - left
        past = [s for s, j in b[:u] if s >= left - 20000000]
        prior = (left - past[-1]) / 1e6 if past else 0
        clean = all(np.all(abs(raw - t) > 20000) for t in first + second)
        lo = len(groups)
        for tick in range(10, 99):
            now = left + tick * 100000
            if now >= right:
                break
            c = [x for x in first if x < now]
            ages = now - a
            recent = ages[(ages > 0) & (ages <= 5000000)]
            lag = np.min(recent) if len(recent) else np.inf
            age = np.searchsorted(
                [200000, 500000, 1000000, 1500000, 2500000, 3500000, 5000000], lag
            )
            cat = [float(tick * 100000 // 250000 == j) for j in range(4, 40)]
            dist = abs(tick / 10 - prior)
            features.append(
                [
                    1,
                    *cat,
                    prior / 5,
                    prior == 0,
                    min(dist, 4),
                    dist < 0.5,
                    len(past),
                    len(c) / 5,
                    min(4, (now - c[-1]) / 1e6),
                    len(recent),
                    np.sum((ages > 5000000) & (ages <= 20000000)),
                    *[age == j for j in range(7)],
                ]
            )
            groups.append(d)
            lags.append(0 if lag <= 1000000 else 1 if lag <= 5000000 else 2)
            target.append(right <= now + 100000)
        assert len(groups) - lo == int(nbins) and target[-1] == int(hit)
        rows.append((d, r, n, m, diff, clean, lo, len(groups), float(gain)))
    triggers = {
        (r, n, k, m)
        for _, r, n, m, *rest in rows
        for k, (b, xs) in inputs[r].items()
        if not b
        and xs[0] in calls[r][0]
        and 1000000 <= xs[0] - inputs[r][n][1][0] <= 9800000
        and xs[0] < inputs[r][m][1][0]
    }
    assert observed == triggers
    assert len(rows) == 851 and len(observed) == 370, (
        "Expected the full --transfer --details replay"
    )
    X, y, g, lags = (
        np.array(features, float),
        np.array(target, float),
        np.array(groups),
        np.array(lags),
    )
    dev = sorted(set(g) - {"103a", "140", "143"})
    later = ["103a", "140", "143"]
    losses = []
    for model in [X[:, :-7], X]:
        ll = np.empty(len(y))
        for day in dev + ["later"]:
            train = np.isin(g, dev) & (g != day)
            test = np.isin(g, later) if day == "later" else g == day
            x = model[train]
            w = np.zeros(x.shape[1])
            penalty = np.diag([0] + [4] * (len(w) - 1))
            for _ in range(30):
                p = expit(x @ w)
                jac = x.T @ (p - y[train]) + penalty @ w
                if max(abs(jac)) < 1e-8:
                    break
                H = (x.T * (p * (1 - p))) @ x + penalty
                w -= np.linalg.solve(H, jac)
            assert max(abs(jac)) < 1e-7
            t = model[test] @ w
            ll[test] = np.logaddexp(0, t * (1 - 2 * y[test])) / np.log(2)
        losses.append(ll)
    gains = losses[0] - losses[1]
    error = max(abs(gains[lo:hi].sum() - val) for *_, lo, hi, val in rows)
    print("intervals", len(rows), "triggers", len(triggers), "max loss difference", error)
    assert error < 1e-5
    for ds in [dev, later]:

        def stats(keep, ds=ds):
            days = []
            num = 0
            for day in ds:
                a = [
                    val
                    for d, r, n, m, diff, clean, lo, hi, val in rows
                    if d == day and keep(r, diff, clean)
                ]
                num += len(a)
                if a:
                    days.append(np.mean(a))
            return num, len(days), np.mean(days)

        for d in ds:
            cases = [row for row in rows if row[0] == d]
            print(
                d,
                len(cases),
                "by age",
                *[round(gains[(g == d) & (lags == i)].sum() / len(cases), 6) for i in range(3)],
            )
        print("8s", stats(lambda r, x, c: x <= 8000000), "20ms", stats(lambda r, x, c: c))
        leave = [
            (stats(lambda r, x, c, rec=rec: r != rec)[2], rec)
            for rec in {r for d, r, *_ in rows if d in ds}
        ]
        print("record deletion", min(leave), max(leave))
        print(
            "age contributions",
            *[
                np.mean(
                    [
                        gains[(g == d) & (lags == i)].sum() / sum(row[0] == d for row in rows)
                        for d in ds
                    ]
                )
                for i in range(3)
            ],
        )


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
