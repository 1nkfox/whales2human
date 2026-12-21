"""T-866. Omnibus Granger-style test: do the other voices' codas improve a
hazard forecast of when the tag wearer starts its next coda?

Plan: experiments/omnibus-granger-plan.md (frozen before scoring).
Input: S19A retagged table (SOURCES.md#s19a-retagged-deployment), kept
outside the checkout. Requires numpy and scipy.

    python3 -I experiments/omnibus_granger.py "$D/S19A/retag.csv"
    python3 -I experiments/omnibus_granger.py "$D/S19A/retag.csv" --nulls 200 --details
"""
import argparse
import csv
import hashlib
import math
import sys

import numpy as np
from scipy.optimize import minimize

SHA256 = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
DEV = {
    "sw106a": "2014-04-16", "sw106b": "2014-04-16",
    "sw114a": "2014-04-24", "sw114b": "2014-04-24",
    "sw119a": "2014-04-29", "sw119b": "2014-04-29",
    "sw061b": "2015-03-02",
    "sw078a": "2015-03-19", "sw078b": "2015-03-19", "sw078c": "2015-03-19",
    "sw085a": "2015-03-26",
    "sw090a": "2015-03-31", "sw090b": "2015-03-31",
}
REUSED = {
    "sw091a": "2015-04-01", "sw091b": "2015-04-01", "sw097a": "2015-04-07",
    "sw100a": "2015-04-10", "sw100b": "2015-04-10", "sw103a": "2016-04-12",
    "sw115b": "2016-04-24", "sw133a": "2016-05-12", "sw134a": "2016-05-13",
}
LARGEST = "2015-03-02"
W = 0.25          # bin width, s
MAXGAP = 30.0     # wearer gap limit, s
LAM = 1.0         # L2 penalty on standardised features
HAZ = [0, 0.5, 1, 2, 4, 8, 1e9]
MIN_GAIN = 0.02   # bits per wearer gap

B_COLS = ["b_logn", "b_logdur", "b_logprev", "b_prevmiss", "b_rate60"]
SLOW = ["a_rate30", "a_none30"]
FINE = ["a_inprog", "a_end01", "a_end12", "a_end24", "a_end48"]
FORM = ["a_logn", "a_logdur"]
MODELS = {"M0": B_COLS, "M1": B_COLS + SLOW, "M2": B_COLS + SLOW + FINE,
          "M3": B_COLS + SLOW + FINE + FORM}


def read(path):
    raw = open(path, "rb").read()
    if hashlib.sha256(raw).hexdigest() != SHA256:
        sys.exit("S19A checksum mismatch")
    rows = []
    for i, r in enumerate(csv.DictReader(raw.decode("utf-8").splitlines()), start=2):
        tag = r["Tag"]
        date = DEV.get(tag) or REUSED.get(tag)
        if date is None or r["Focal"] not in ("0.0", "1.0"):
            continue
        n = int(float(r["nClicks"]))
        gaps = [float(r[f"ICI{k}"]) for k in range(1, 41)]
        pos = [g for g in gaps[: n - 1] if g > 0]
        dur = sum(pos) if len(pos) == n - 1 else float(r["Duration"])
        s = float(r["TsTo"])
        rows.append(dict(row=i, tag=tag, rec=r["REC"], date=date, focal=r["Focal"] == "1.0",
                         start=s, end=s + dur, n=n, dur=dur))
    return rows


def streams(rows):
    out = {}
    for r in rows:
        out.setdefault((r["tag"], r["rec"]), []).append(r)
    for k in out:
        out[k].sort(key=lambda r: (r["start"], r["row"]))
    return out


class AStream:
    def __init__(self, a):
        self.s = np.array([x["start"] for x in a], float)
        self.e = np.array([x["end"] for x in a], float)
        self.n = np.array([x["n"] for x in a], float)
        self.d = np.array([x["dur"] for x in a], float)
        self.sort()

    def sort(self):
        o = np.argsort(self.s, kind="stable")
        self.s, self.e, self.n, self.d = self.s[o], self.e[o], self.n[o], self.d[o]
        self.oe = np.argsort(self.e, kind="stable")
        self.cummax = np.maximum.accumulate(self.e) if len(self.e) else self.e

    def features(self, t):
        f = {}
        k = len(t)
        if len(self.s) == 0:
            z = np.zeros(k)
            f.update(a_rate30=z, a_none30=np.ones(k), a_inprog=z, a_end01=z, a_end12=z,
                     a_end24=z, a_end48=z, a_logn=z, a_logdur=z)
            return f
        i_t = np.searchsorted(self.s, t, "left")
        i_30 = np.searchsorted(self.s, t - 30.0, "left")
        c30 = i_t - i_30
        f["a_rate30"] = np.log1p(c30)
        f["a_none30"] = (c30 == 0).astype(float)
        cm = np.where(i_t > 0, self.cummax[np.maximum(i_t - 1, 0)], -np.inf)
        f["a_inprog"] = (cm > t).astype(float)
        es = self.e[self.oe]
        j = np.searchsorted(es, t, "right") - 1
        has = j >= 0
        jj = self.oe[np.maximum(j, 0)]
        since = np.where(has, t - es[np.maximum(j, 0)], np.inf)
        for name, lo, hi in (("a_end01", 0, 1), ("a_end12", 1, 2), ("a_end24", 2, 4), ("a_end48", 4, 8)):
            f[name] = ((since >= lo) & (since < hi)).astype(float)
        recent = has & (since < 30.0)
        f["a_logn"] = np.where(recent, np.log(self.n[jj]), 0.0)
        f["a_logdur"] = np.where(recent, np.log(np.maximum(self.d[jj], 1e-3)), 0.0)
        return f


def build(rows, drop_near=False):
    """Return opportunity list and per-stream data needed to rebuild A features."""
    opps, recs = [], {}
    excl = dict(nonpos=0, toolong=0)
    for key, cs in streams(rows).items():
        b = [c for c in cs if c["focal"]]
        a = [c for c in cs if not c["focal"]]
        if drop_near:
            bs = np.array([c["start"] for c in b])
            a = [c for c in a if not (len(bs) and np.min(np.abs(bs - c["start"])) < 0.5)]
        lo = min(c["start"] for c in cs)
        hi = max(c["end"] for c in cs)
        recs[key] = dict(a=a, lo=lo, span=hi - lo, date=cs[0]["date"])
        bstarts = np.array([c["start"] for c in b])
        for k in range(1, len(b)):
            p, q = b[k - 1], b[k]
            g = q["start"] - p["end"]
            if g <= 0:
                excl["nonpos"] += 1
                continue
            if g > MAXGAP:
                excl["toolong"] += 1
                continue
            nb = int(math.floor(g / W)) + 1
            t = p["end"] + W * np.arange(nb)
            y = np.zeros(nb)
            y[-1] = 1
            prev = None
            if k >= 2:
                pg = p["start"] - b[k - 2]["end"]
                if 0 < pg <= MAXGAP:
                    prev = pg
            ts = W * np.arange(nb)
            haz = np.stack([((ts >= HAZ[i]) & (ts < HAZ[i + 1])).astype(float) for i in range(6)], 1)
            rate60 = np.array([np.sum((bstarts < tt) & (bstarts >= tt - 60.0)) for tt in t], float)
            bf = np.column_stack([
                np.full(nb, math.log(p["n"])), np.full(nb, math.log(max(p["dur"], 1e-3))),
                np.full(nb, math.log(prev) if prev else 0.0), np.full(nb, 0.0 if prev else 1.0),
                np.log1p(rate60)])
            opps.append(dict(key=key, date=p["date"], t=t, y=y, haz=haz, bf=bf,
                             row=q["row"], prev_row=p["row"], gap=g))
    return opps, recs, excl


def a_matrix(opps, recs, mode=None, rng=None):
    """A features for every bin; mode None, 'shift' or 'form'."""
    streams_ = {}
    for key, r in recs.items():
        st = AStream(r["a"])
        if mode == "shift" and len(st.s):
            off = rng.uniform(0.25, 0.75) * r["span"]
            if r["span"] > 0:
                ns = (st.s - r["lo"] + off) % r["span"] + r["lo"]
                st.e = ns + (st.e - st.s)
                st.s = ns
                st.sort()
        elif mode == "form" and len(st.s) > 1:
            p = rng.permutation(len(st.s))
            st.n, st.d = st.n[p], st.d[p]
        streams_[key] = st
    cols = SLOW + FINE + FORM
    out = []
    for o in opps:
        f = streams_[o["key"]].features(o["t"])
        out.append(np.column_stack([f[c] for c in cols]))
    return np.vstack(out)


def assemble(opps):
    haz = np.vstack([o["haz"] for o in opps])
    bf = np.vstack([o["bf"] for o in opps])
    y = np.concatenate([o["y"] for o in opps])
    gid = np.concatenate([np.full(len(o["y"]), i) for i, o in enumerate(opps)])
    return haz, bf, y, gid


def fit(H, X, y):
    mu, sd = X.mean(0), X.std(0)
    sd[sd == 0] = 1
    Z = (X - mu) / sd
    D = np.hstack([H, Z])
    nh = H.shape[1]

    def f(w):
        eta = D @ w
        ll = np.sum(y * eta - np.logaddexp(0, eta))
        pen = 0.5 * LAM * np.sum(w[nh:] ** 2)
        p = 1 / (1 + np.exp(-eta))
        g = D.T @ (p - y)
        g[nh:] += LAM * w[nh:]
        return -ll + pen, g

    w0 = np.zeros(D.shape[1])
    w0[:nh] = math.log(y.mean() / (1 - y.mean()))
    res = minimize(f, w0, jac=True, method="L-BFGS-B", options=dict(maxiter=2000))
    return res.x, mu, sd


def loglik_bits(w, mu, sd, H, X, y):
    eta = np.hstack([H, (X - mu) / sd]) @ w
    return (y * eta - np.logaddexp(0, eta)) / math.log(2)


def score(opps, ftr, cols_by_model, train_dates, test_dates, models):
    """Per-opportunity held-out LL (bits) for each model under leave-one-date-out
    (train_dates None) or a fixed train/test split."""
    haz, bf, y, gid = ftr
    dates = np.array([opps[g]["date"] for g in gid])
    out = {m: np.zeros(len(opps)) for m in models}
    folds = [(d, dates != d, dates == d) for d in test_dates] if train_dates is None else \
        [(None, np.isin(dates, list(train_dates)), np.isin(dates, list(test_dates)))]
    for _, tr, te in folds:
        for m in models:
            X = cols_by_model[m]
            w, mu, sd = fit(haz[tr], X[tr], y[tr])
            ll = loglik_bits(w, mu, sd, haz[te], X[te], y[te])
            np.add.at(out[m], gid[te], ll)
    return out


def cols(bf, A):
    allc = B_COLS + SLOW + FINE + FORM
    full = np.hstack([bf, A])
    return {m: full[:, [allc.index(c) for c in MODELS[m]]] for m in MODELS}


def date_gains(opps, ll, big, small, dates):
    g = ll[big] - ll[small]
    dd = np.array([o["date"] for o in opps])
    return {d: float(g[dd == d].mean()) for d in dates}


def summary(dg):
    v = np.array(list(dg.values()))
    return float(v.mean()), int((v > 0).sum())


COMPS = [("omnibus", "M3", "M0", "shift"), ("timing", "M2", "M1", "shift"), ("form", "M3", "M2", "form")]


def run(rows, nulls, seed, details, drop_near=False, label="primary"):
    dev_rows = [r for r in rows if r["tag"] in DEV]
    opps, recs, excl = build(dev_rows, drop_near)
    dates = sorted({o["date"] for o in opps})
    haz, bf, y, gid = assemble(opps)
    A = a_matrix(opps, recs)
    C = cols(bf, A)
    ll = score(opps, (haz, bf, y, gid), C, None, dates, list(MODELS))
    print(f"\n== {label}: development dates ==")
    nA = sum(len(r["a"]) for r in recs.values())
    nB = sum(1 for r in dev_rows if r["focal"])
    print(f"dates {len(dates)}, tags {len({k[0] for k in recs})}, tag-recordings {len(recs)}, "
          f"wearer codas {nB}, other-voice codas {nA}")
    print(f"eligible wearer gaps {len(opps)}, bins {len(y)}; excluded: overlapping/zero {excl['nonpos']}, "
          f"> {MAXGAP:.0f} s {excl['toolong']}")
    print("per date: gaps, mean gap s, gains (bits per wearer gap) omnibus M3-M0 | timing M2-M1 | form M3-M2 | slow M1-M0")
    dd = np.array([o["date"] for o in opps])
    gl = {c: date_gains(opps, ll, b, s, dates) for c, b, s, _ in COMPS}
    gl["slow"] = date_gains(opps, ll, "M1", "M0", dates)
    gaps = np.array([o["gap"] for o in opps])
    for d in dates:
        print(f"  {d}  {np.sum(dd == d):4d}  {gaps[dd == d].mean():5.2f}  "
              f"{gl['omnibus'][d]:+.4f} | {gl['timing'][d]:+.4f} | {gl['form'][d]:+.4f} | {gl['slow'][d]:+.4f}")
    base = {d: float(ll["M0"][dd == d].mean()) for d in dates}
    print("M0 held-out LL per gap by date: " + ", ".join(f"{d} {v:.3f}" for d, v in base.items()))
    stats = {}
    for c, b, s, _ in COMPS + [("slow", "M1", "M0", None)]:
        m, pos = summary(gl[c])
        drop = float(np.mean([v for d, v in gl[c].items() if d != LARGEST]))
        stats[c] = (m, pos, drop)
    if nulls:
        rng = np.random.default_rng(seed)
        nd = {"omnibus": [], "timing": [], "form": []}
        for i in range(nulls):
            As = a_matrix(opps, recs, "shift", rng)
            Cs = cols(bf, As)
            Cs["M0"] = C["M0"]
            lls = score(opps, (haz, bf, y, gid), Cs, None, dates, ["M1", "M2", "M3"])
            lls["M0"] = ll["M0"]
            nd["omnibus"].append(summary(date_gains(opps, lls, "M3", "M0", dates))[0])
            nd["timing"].append(summary(date_gains(opps, lls, "M2", "M1", dates))[0])
            Af = a_matrix(opps, recs, "form", rng)
            Cf = cols(bf, Af)
            llf = score(opps, (haz, bf, y, gid), {"M3": Cf["M3"]}, None, dates, ["M3"])
            llf["M2"] = ll["M2"]
            nd["form"].append(summary(date_gains(opps, llf, "M3", "M2", dates))[0])
    print("\ncomparison   statistic  dates>0  drop-2015-03-02  null95   null-share>=obs  verdict")
    verdicts = {}
    for c, b, s, _ in COMPS:
        m, pos, drop = stats[c]
        if nulls:
            arr = np.array(nd[c])
            q95 = float(np.quantile(arr, 0.95))
            share = float(np.mean(arr >= m))
        else:
            q95, share = float("nan"), float("nan")
        c1 = m > 0 and m >= MIN_GAIN
        c3 = nulls and m > q95
        if not c1 or (nulls and not c3):
            v = "fails"
        elif pos >= 5 and drop > 0 and c3:
            v = "supported (exploratory)"
        else:
            v = "inconclusive" if nulls else "no null run"
        verdicts[c] = v
        print(f"{c:9s} {b}-{s}  {m:+.4f}   {pos}/7     {drop:+.4f}        {q95:+.4f}  {share:.3f}   {v}")
    m, pos, drop = stats["slow"]
    print(f"slow (descriptive) M1-M0 {m:+.4f}, {pos}/7 dates, drop-largest {drop:+.4f}")
    if details:
        allc = B_COLS + SLOW + FINE + FORM
        print("\nM3 coefficients by held-out date (standardised features):")
        print("  date        " + " ".join(f"{c:>9s}" for c in MODELS["M3"]))
        for d in dates:
            tr = np.array([opps[g]["date"] for g in gid]) != d
            w, _, _ = fit(haz[tr], C["M3"][tr], y[tr])
            print(f"  {d}  " + " ".join(f"{x:+9.3f}" for x in w[6:]))
        g = ll["M3"] - ll["M0"]
        o = np.argsort(g)[:10]
        print("\nTen wearer gaps where M3 lost most against M0 (S19A row numbers, header = 1):")
        for i in o:
            p = opps[i]
            print(f"  {p['date']} {p['key'][0]} {p['key'][1]} rows {p['prev_row']}->{p['row']} "
                  f"gap {p['gap']:.2f} s  gain {g[i]:+.3f} bits")
    return opps, recs, ll, verdicts


def reused(rows, drop_near=False):
    dev_rows = [r for r in rows if r["tag"] in DEV]
    opps_d, recs_d, _ = build(dev_rows, drop_near)
    re_rows = [r for r in rows if r["tag"] in REUSED]
    opps_r, recs_r, excl = build(re_rows, drop_near)
    allo = opps_d + opps_r
    recs = {**recs_d, **recs_r}
    haz, bf, y, gid = assemble(allo)
    C = cols(bf, a_matrix(allo, recs))
    test = sorted({o["date"] for o in opps_r})
    ll = score(allo, (haz, bf, y, gid), C, set(DEV.values()), test, list(MODELS))
    print("\n== secondary: fitted on all 7 development dates, scored once on reused dates (not confirmation)"
          + (" | post hoc: near-start other-voice codas removed" if drop_near else "") + " ==")
    print(f"eligible wearer gaps {len(opps_r)}, bins {sum(len(o['y']) for o in opps_r)}; excluded "
          f"overlapping/zero {excl['nonpos']}, > {MAXGAP:.0f} s {excl['toolong']}")
    dd = np.array([o["date"] for o in allo])
    for c, b, s, _ in COMPS:
        g = ll[b] - ll[s]
        per = {d: float(g[dd == d].mean()) for d in test}
        v = np.array(list(per.values()))
        print(f"{c:9s} {b}-{s} mean over {len(test)} dates {v.mean():+.4f}, positive {int((v > 0).sum())}/{len(test)}: "
              + ", ".join(f"{d} ({np.sum(dd == d)}) {x:+.4f}" for d, x in per.items()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("retag")
    ap.add_argument("--nulls", type=int, default=0)
    ap.add_argument("--seed", type=int, default=866)
    ap.add_argument("--details", action="store_true")
    ap.add_argument("--sensitivity", action="store_true")
    ap.add_argument("--reused", action="store_true")
    a = ap.parse_args()
    rows = read(a.retag)
    run(rows, a.nulls, a.seed, a.details)
    if a.sensitivity:
        run(rows, a.nulls, a.seed, False, drop_near=True,
            label="sensitivity: other-voice codas starting within 0.5 s of a wearer start removed")
    if a.reused:
        reused(rows)
        if a.sensitivity:  # post hoc (not in the frozen plan): same removal on the reused dates
            reused(rows, drop_near=True)


if __name__ == "__main__":
    main()
