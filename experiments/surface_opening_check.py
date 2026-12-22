"""Independent recount of surface_opening.py (implementation check, same spec).

Written separately: pandas reader for S19A, scipy.io.loadmat for S06, numpy
weighted least squares. It does not import surface_chorus.py or
surface_opening.py. It recomputes anchors, the cue, the outcome, the frozen
fit, the later-date scores, the abstention counts and the verdict.

    python3 -I experiments/surface_opening_check.py "$D"
"""
import hashlib
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.io import loadmat

S19A_SHA = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
DEV = ["sw106a", "sw114b", "sw119a", "sw061b", "sw078a", "sw085a", "sw090a"]
LATER = ["sw091a", "sw091b", "sw097a", "sw100b", "sw103a", "sw134a"]
DATE = dict(zip(DEV + LATER, ["2014-04-16", "2014-04-24", "2014-04-29", "2015-03-02", "2015-03-19",
                              "2015-03-26", "2015-03-31", "2015-04-01", "2015-04-01", "2015-04-07",
                              "2015-04-10", "2016-04-12", "2016-05-13"]))
RELEASE = {"sw061b": 26830, "sw078a": 35600, "sw085a": 34260, "sw090b": 32485, "sw106a": 30655,
           "sw106b": 32175, "sw114b": 23390, "sw119a": 33470, "sw119b": 31620}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_s19a(root):
    path = root / "S01" / "retag.csv"
    assert sha(path) == S19A_SHA, "S19A checksum"
    df = pd.read_csv(path, encoding="utf-8-sig", low_memory=False)
    df["line"] = np.arange(len(df)) + 2
    df = df[df["Focal"].isin([0.0, 1.0])].copy()
    gaps = df[["ICI1", "ICI2", "ICI3", "ICI4"]].apply(pd.to_numeric, errors="coerce")
    ok = (pd.to_numeric(df["nClicks"], errors="coerce") >= 5) & (gaps > 0).all(axis=1)
    df["span"] = np.where(ok, gaps.sum(axis=1), np.nan)
    keep = []
    for _, g in df.sort_values(["Tag", "Focal", "TsTo", "line"]).groupby(["Tag", "Focal"]):
        last = None
        for idx, t in zip(g.index, g["TsTo"]):
            if last is not None and t - last <= 0.010:
                continue
            keep.append(idx)
            last = t
    return df.loc[keep]


def load_track(root, tag):
    names = {ln.split("\t")[0]: ln.split("\t")[1] for ln in
             (Path(__file__).resolve().parent / "lead-runs" / "motion.tsv").read_text().splitlines()}
    name = [n for n in names if n[5:9] == tag[2:]][0]
    path = root / "S06" / name
    assert sha(path) == names[name], name
    m = loadmat(path, variable_names=["p", "pitch", "fs"])
    fs = float(np.ravel(m["fs"])[0])
    d = np.ravel(m["p"]).astype(float)
    pitch = np.degrees(np.ravel(m["pitch"]).astype(float))
    d[0] = d[1]
    n = len(d)
    if tag in RELEASE:
        n = min(n, int(fs * (RELEASE[tag] - 30)))
    if tag == "sw103a":
        n -= 300
    return fs, d[:n], pitch[:n]


def anchors(tag, fs, d, pitch, calls):
    n, w = len(d), int(round(60 * fs))
    deeper20 = d > 20
    # run_after[i]: consecutive samples > 20 m starting at i + 1
    run_after = np.zeros(n, dtype=int)
    for i in range(n - 2, -1, -1):
        run_after[i] = run_after[i + 1] + 1 if deeper20[i + 1] else 0
    idx = np.arange(n)
    cross = idx[(d >= 30) & (run_after >= w) & (idx + w < n)]
    deep_ok = (d >= 30) & (idx >= fs)
    last_deep = np.maximum.accumulate(np.where(deep_ok, idx, -1))
    last_shal = np.maximum.accumulate(np.where(d < 10, idx, -1))
    foc = np.sort(calls.loc[calls["Focal"] == 1, "TsTo"].to_numpy())
    oth = np.sort(calls.loc[calls["Focal"] == 0, "TsTo"].to_numpy())
    out = []
    for _, r in calls[calls["Focal"] == 1].iterrows():
        t0 = r["TsTo"] + r["Duration"]
        i0 = int(math.floor(fs * t0))
        if i0 >= n or i0 < int(10 * fs) or d[i0] >= 10 or last_deep[i0] < 0:
            continue
        k = np.searchsorted(cross, i0, side="right")
        if k == len(cross):
            continue
        dep = last_shal[cross[k] - 1]
        if np.isnan(r["span"]):
            continue
        prev = last_deep[i0]
        f5 = int(5 * fs)
        x = [1.0, math.log(t0 - prev / fs), d[i0], (d[i0] - d[i0 - int(10 * fs)]) / 10,
             pitch[i0 - f5 + 1:i0 + 1].mean(),
             math.log1p(((foc >= t0 - 60) & (foc <= t0)).sum()),
             math.log1p(((oth >= t0 - 180) & (oth < t0 - 30)).sum())]
        out.append({"tag": tag, "line": int(r["line"]), "iv": (tag, int(prev)),
                    "y": max(dep / fs - t0, 0.0), "x": x, "F": float(r["span"] < 0.5)})
    return out


def fit(rows, cue):
    X = np.array([a["x"] + ([a["F"]] if cue else []) for a in rows])
    y = np.log(np.array([a["y"] for a in rows]) + 10)
    size = pd.Series([a["iv"] for a in rows]).map(pd.Series([a["iv"] for a in rows]).value_counts())
    wt = 1 / size.to_numpy()
    keep = [0] + [j for j in range(1, X.shape[1]) if np.unique(X[:, j]).size > 1]
    b = np.zeros(X.shape[1])
    Xk = X[:, keep]
    b[keep] = np.linalg.solve(Xk.T @ (Xk * wt[:, None]), Xk.T @ (y * wt))
    return b


def score(rows, b, cue):
    per = {}
    for a in rows:
        x = np.array(a["x"] + ([a["F"]] if cue else []))
        per.setdefault(a["iv"], []).append(abs(math.log(a["y"] + 10) - x @ b))
    return np.mean([np.mean(v) for v in per.values()])


def main():
    root = Path(sys.argv[1]).resolve()
    s19a = load_s19a(root)
    rows = []
    for tag in DEV + LATER:
        fs, d, pitch = load_track(root, tag)
        got = anchors(tag, fs, d, pitch, s19a[s19a["Tag"] == tag])
        rows += got
        print(tag, len(got), "anchors", sum(a["F"] == 1 for a in got), "fast",
              len({a["iv"] for a in got}), "intervals")
    dev = [a for a in rows if a["tag"] in DEV]
    lat = [a for a in rows if a["tag"] in LATER]
    b0, b1 = fit(dev, False), fit(dev, True)
    print(f"dev {len(dev)} anchors, F=1 {sum(a['F'] == 1 for a in dev)}, F coef {b1[-1]:+.4f}")
    dates = sorted({DATE[a["tag"]] for a in lat})
    gains, both = {}, []
    for dt in dates:
        t = [a for a in lat if DATE[a["tag"]] == dt]
        m0, m1 = score(t, b0, False), score(t, b1, True)
        gains[dt] = m0 - m1
        if {a["F"] for a in t} == {0.0, 1.0}:
            both.append(dt)
        print(f"{dt} n={len(t)} M0 {m0:.6f} M1 {m1:.6f} gain {m0 - m1:+.6f}")
    G = np.mean(list(gains.values()))
    n_iv = len({a["iv"] for a in lat})
    n_fast = sum(a["F"] == 1 for a in lat)
    print(f"G = {G:+.6f}; later dates with both F: {len(both)}; later intervals: {n_iv}; later F=1: {n_fast}")
    abstain = len(both) < 3 or n_iv < 10 or n_fast < 5 or sum(a["F"] == 1 for a in dev) < 5
    # Post hoc, after review: leave one development date out, recounted.
    for dt in sorted({DATE[t] for t in DEV}):
        tr = [a for a in dev if DATE[a["tag"]] != dt]
        te = [a for a in dev if DATE[a["tag"]] == dt]
        c1 = fit(tr, True)
        if te:
            g = score(te, fit(tr, False), False) - score(te, c1, True)
            print(f"LODO {dt} n={len(te)} fast={sum(a['F'] == 1 for a in te)} gain {g:+.6f} coef {c1[-1]:+.6f}")
        else:
            print(f"LODO {dt} no anchors, coef {c1[-1]:+.6f}")
    print("recount verdict (shift test not recomputed):",
          "INCONCLUSIVE (abstain)" if abstain else
          ("pass on G, dates and sign" if G > 0 and b1[-1] < 0 and
           3 * sum(gains[d] > 0 for d in both) >= 2 * len(both) else "FAILED"))


if __name__ == "__main__":
    main()
