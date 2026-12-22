"""Does a heard coda forecast the tag wearer reaching the surface layer?

Scorer for experiments/heard-coda-surfacing-plan.md (frozen before this file).
Reads the S19A retagged table and S06 v2 prh files. Prints counts, scores and
locators only; no source rows are written.

    python3 -I experiments/heard_coda_surfacing.py --retag RETAG.csv --tags S06_DIR [--draws 499]
"""
import argparse
import csv
import hashlib
import math
from collections import defaultdict
from pathlib import Path

import numpy as np

RETAG_SHA = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
DATE = {
    "sw061b": "2015-03-02", "sw078a": "2015-03-19", "sw078b": "2015-03-19", "sw078c": "2015-03-19",
    "sw085a": "2015-03-26", "sw090a": "2015-03-31", "sw090b": "2015-03-31", "sw091a": "2015-04-01",
    "sw091b": "2015-04-01", "sw097a": "2015-04-07", "sw100a": "2015-04-10", "sw100b": "2015-04-10",
    "sw103a": "2016-04-12", "sw106a": "2014-04-16", "sw106b": "2014-04-16", "sw114a": "2014-04-24",
    "sw114b": "2014-04-24", "sw115b": "2016-04-24", "sw119a": "2014-04-29", "sw119b": "2014-04-29",
    "sw133a": "2016-05-12", "sw133b": "2016-05-12", "sw134a": "2016-05-13",
}
RELEASE = {"sw078a": 35600, "sw106a": 30655, "sw106b": 32175, "sw119a": 33470, "sw119b": 31620}
BOUT_GAP, STEP, CUE_WIN, HORIZON, PLACEBO = 60.0, 5, 10.0, 30.0, (30.0, 40.0)
SURF, DMIN, DMAX = 1.0, 3.0, 40.0
SEED = 20261222
FEATS = ["depth", "vspeed", "pitch", "logsurf", "own", "activity"]


def load_retag(path):
    if hashlib.sha256(Path(path).read_bytes()).hexdigest() != RETAG_SHA:
        raise SystemExit("retag table checksum mismatch")
    out = defaultdict(list)
    with open(path, newline="", encoding="utf-8-sig") as fh:
        for i, r in enumerate(csv.DictReader(fh), start=2):
            if r["Tag"] not in DATE:
                continue
            f = r["Focal"]
            out[r["Tag"]].append((float(r["TsTo"]), int(float(f)) if f not in ("", "NaN", "nan") else -1, i))
    for v in out.values():
        v.sort()
    return out


def load_prh(tagdir, tag):
    from scipy.io import loadmat
    from scipy.ndimage import median_filter
    yy = "14" if tag[2:5] in ("106", "114", "119") else "16" if tag[2:5] in ("103", "115", "133", "134") else "15"
    cands = sorted(Path(tagdir).glob(f"sw{yy}_{tag[2:]}prh*.mat"))
    if len(cands) != 1:
        return None
    d = loadmat(cands[0], squeeze_me=True, variable_names=["p", "pitch", "fs"])
    fs = float(d["fs"])
    p = np.asarray(d["p"], float).copy()
    pitch = np.degrees(np.asarray(d["pitch"], float))
    if tag in RELEASE:
        cut = int(fs * (RELEASE[tag] - 30))
        p, pitch = p[:cut], pitch[:cut]
    p[0] = p[1]
    depth = np.roll(median_filter(p, 5, mode="nearest"), 2)
    depth[:4] = np.nan
    # head-up positive: pitch sign while depth increases fastest should be negative
    w = int(60 * fs)
    v = np.nan_to_num(depth[w:] - depth[:-w], nan=-1e9)
    i = int(np.argmax(v))
    sign = 1 if np.nanmean(pitch[i:i + w]) < 0 else -1
    return {"fs": fs, "depth": depth, "pitch": sign * pitch, "file": cands[0].name,
            "sha": hashlib.sha256(cands[0].read_bytes()).hexdigest()}


def bouts(times):
    out, s, last = [], None, None
    for t in times:
        if last is None or t - last > BOUT_GAP:
            if s is not None:
                out.append((s, last))
            s = t
        last = t
    if s is not None:
        out.append((s, last))
    return out


def count_in(sorted_t, lo, hi):
    """number of times in (lo, hi]"""
    return int(np.searchsorted(sorted_t, hi, "right") - np.searchsorted(sorted_t, lo, "right"))


def build_points(tag, codas, rec):
    fs, dep, pit = rec["fs"], rec["depth"], rec["pitch"]
    n = len(dep)
    tend = n / fs
    allt = np.array([c[0] for c in codas])
    heard = np.array([c[0] for c in codas if c[1] == 0])
    own = np.array([c[0] for c in codas if c[1] == 1])
    # index of last surface sample at or before each index
    surf_idx = np.where(np.nan_to_num(dep, nan=99) <= SURF, np.arange(n), -1)
    last_surf = np.maximum.accumulate(surf_idx)
    pts, bl = [], bouts(allt)
    for (a, b) in bl:
        t = math.ceil((a + CUE_WIN) / STEP) * STEP
        while t <= b:
            i = int(math.floor(fs * t))
            i5 = int(math.floor(fs * (t - 5)))
            j = int(math.floor(fs * (t + HORIZON)))
            if i5 >= 4 and j < n and t + HORIZON <= tend:
                d0 = dep[i5:i + 1]
                if np.isfinite(d0).all() and DMIN <= dep[i] <= DMAX and (d0 > SURF).all():
                    fut = dep[i + 1:j + 1]
                    pw = pit[int(math.floor(fs * (t - 2))):i + 1]
                    if np.isfinite(fut).all() and np.isfinite(pw).all():
                        ls = last_surf[i]
                        since = 600.0 if ls < 0 else min(600.0, (i - ls) / fs)
                        f_def = t + PLACEBO[1] <= b
                        pts.append({
                            "tag": tag, "date": DATE[tag], "t": float(t), "bout": (a, b),
                            "y": int((fut <= SURF).any()),
                            "depth": float(dep[i]), "vspeed": float((dep[i] - dep[i5]) / 5.0),
                            "pitch": float(np.mean(pw)), "logsurf": math.log1p(since),
                            "own": int(count_in(own, t - CUE_WIN, t) > 0),
                            "activity": count_in(allt, t - 60, t),
                            "H": int(count_in(heard, t - CUE_WIN, t) > 0),
                            "F": (int(count_in(heard, t + PLACEBO[0], t + PLACEBO[1]) > 0) if f_def else -1),
                        })
            t += STEP
    return pts, bl, heard, own


def fit(X, y, ridge=1e-3, iters=30):
    mu, sd = X.mean(0), X.std(0)
    sd[sd == 0] = 1
    Z = np.column_stack([np.ones(len(X)), (X - mu) / sd])
    w = np.zeros(Z.shape[1])
    R = ridge * np.eye(Z.shape[1])
    R[0, 0] = 0
    for _ in range(iters):
        p = 1 / (1 + np.exp(-np.clip(Z @ w, -30, 30)))
        g = Z.T @ (p - y) + R @ w
        Hm = (Z * (p * (1 - p))[:, None]).T @ Z + R
        step = np.linalg.solve(Hm, g)
        w -= step
        if np.abs(step).max() < 1e-9:
            break
    return mu, sd, w


def predict(m, X):
    mu, sd, w = m
    Z = np.column_stack([np.ones(len(X)), (X - mu) / sd])
    return 1 / (1 + np.exp(-np.clip(Z @ w, -30, 30)))


def lodo(pts, cue_key, dates=None, keep=None):
    """Leave-one-date-out Brier for baseline and baseline+cue. Returns per-date dicts."""
    if keep is not None:
        pts = [p for p in pts if keep(p)]
    y = np.array([p["y"] for p in pts], float)
    Xb = np.array([[p[f] for f in FEATS] for p in pts], float)
    c = np.array([p[cue_key] for p in pts], float)
    Xc = np.column_stack([Xb, c])
    d = np.array([p["date"] for p in pts])
    res = {}
    for date in sorted(set(d)) if dates is None else dates:
        te, tr = d == date, d != date
        if not te.any() or tr.sum() == 0:
            continue
        mb, mc = fit(Xb[tr], y[tr]), fit(Xc[tr], y[tr])
        pb, pc = predict(mb, Xb[te]), predict(mc, Xc[te])
        res[date] = {"n": int(te.sum()), "cue": int(c[te].sum()), "y": int(y[te].sum()),
                     "bb": float(np.mean((pb - y[te]) ** 2)), "bc": float(np.mean((pc - y[te]) ** 2)),
                     "coef": float(mc[2][-1])}
    return res


def scored(res):
    return {k: v for k, v in res.items() if v["cue"] >= 5 and 0 < v["y"] < v["n"]}


def summary(res):
    s = scored(res)
    if not s:
        return math.nan, 0, 0
    g = [v["bb"] - v["bc"] for v in s.values()]
    return float(np.mean(g)), sum(x > 0 for x in g), len(g)


def rotate_heard(pts, cover, heard, rng):
    """Rotate heard-coda times circularly over each tag's concatenated covered time."""
    out = {}
    for tag, iv in cover.items():
        L = sum(b - a for a, b in iv)
        h = heard[tag]
        if L <= 120 or not len(h):
            out[tag] = h
            continue
        starts = np.cumsum([0] + [b - a for a, b in iv])
        u = []
        for t in h:
            for k, (a, b) in enumerate(iv):
                if a <= t <= b:
                    u.append(starts[k] + t - a)
                    break
        s = rng.uniform(60, L - 60)
        new = []
        for x in (np.array(u) + s) % L:
            k = min(int(np.searchsorted(starts, x, "right") - 1), len(iv) - 1)
            new.append(iv[k][0] + x - starts[k])
        out[tag] = np.sort(np.array(new))
    return out


def posthoc(pts, rf, common, heard):
    """Post hoc (written after the frozen result).

    P1. Sign of the placebo coefficient per date and surfacing rate by F.
    P2. A past placebo: heard start in (t-40, t-30] (inside the bout), replacing H.
    P3. Reverse reading: does a surfacing in (t, t+30] go with more heard codas in
        (t+30, t+40]? Shares of F=1 by outcome, per date (descriptive only).
    """
    print("\n## POST HOC P1: placebo coefficient sign (standardized) per primary scored date")
    for d in common:
        q = [p for p in pts if p["date"] == d and p["F"] >= 0]
        f1 = [p["y"] for p in q if p["F"] == 1]
        f0 = [p["y"] for p in q if p["F"] == 0]
        print(f"{d}: F coef {rf[d]['coef']:+.3f}  surfacing F=1 {sum(f1)}/{len(f1)}  F=0 {sum(f0)}/{len(f0)}")
    print("\n## POST HOC P2: past placebo, heard start in (t-40, t-30] inside the bout")
    for p in pts:
        ok = p["t"] - 40 >= p["bout"][0]
        p["P"] = int(count_in(heard[p["tag"]], p["t"] - 40, p["t"] - 30) > 0) if ok else -1
    keep = lambda p: p["P"] >= 0
    rp, rh = lodo(pts, "P", keep=keep), lodo(pts, "H", keep=keep)
    cm = [d for d in common if d in rp]
    for d in cm:
        print(f"{d}: n={rp[d]['n']} P+={rp[d]['cue']} gainP={rp[d]['bb'] - rp[d]['bc']:+.6f} "
              f"gainH={rh[d]['bb'] - rh[d]['bc']:+.6f}")
    if cm:
        print(f"mean over these dates: past placebo {np.mean([rp[d]['bb'] - rp[d]['bc'] for d in cm]):+.6f}, "
              f"cue {np.mean([rh[d]['bb'] - rh[d]['bc'] for d in cm]):+.6f}")
    print("\n## POST HOC P3: share of points with a heard start in (t+30, t+40], by outcome")
    for d in common:
        q = [p for p in pts if p["date"] == d and p["F"] >= 0]
        a1 = [p["F"] for p in q if p["y"] == 1]
        a0 = [p["F"] for p in q if p["y"] == 0]
        print(f"{d}: after surfacing {sum(a1)}/{len(a1)}  without {sum(a0)}/{len(a0)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--retag", required=True)
    ap.add_argument("--tags", required=True)
    ap.add_argument("--draws", type=int, default=499)
    ap.add_argument("--posthoc", action="store_true",
                    help="post hoc, added after the frozen NOT SUPPORTED result: placebo direction, "
                         "a past-window placebo and the surfacing-to-later-coda reading")
    a = ap.parse_args()
    codas = load_retag(a.retag)
    pts, cover, heard, ownt = [], {}, {}, {}
    print("## Inputs and eligibility")
    for tag in sorted(DATE):
        c = codas.get(tag, [])
        nf0, nf1 = sum(x[1] == 0 for x in c), sum(x[1] == 1 for x in c)
        if nf0 == 0 or nf1 == 0:
            print(f"{tag}: excluded (Focal 0 = {nf0}, Focal 1 = {nf1})")
            continue
        rec = load_prh(a.tags, tag)
        if rec is None:
            print(f"{tag}: excluded (no unique prh file)")
            continue
        p, bl, h, o = build_points(tag, c, rec)
        pts += p
        cover[tag], heard[tag], ownt[tag] = bl, h, o
        print(f"{tag} {DATE[tag]} {rec['file']} sha256={rec['sha']} codas={len(c)} (heard {nf0}, own {nf1}) "
              f"bouts={len(bl)} points={len(p)} cue+={sum(x['H'] for x in p)} surfacing={sum(x['y'] for x in p)}")
    print(f"total points {len(pts)}, cue-positive {sum(p['H'] for p in pts)}, surfacing {sum(p['y'] for p in pts)}")

    print("\n## Descriptive surfacing rate by cue (per date; not the test)")
    for date in sorted({p["date"] for p in pts}):
        q = [p for p in pts if p["date"] == date]
        h1 = [p["y"] for p in q if p["H"]]
        h0 = [p["y"] for p in q if not p["H"]]
        print(f"{date}: H=1 {sum(h1)}/{len(h1)}  H=0 {sum(h0)}/{len(h0)}")

    print("\n## Primary: leave-one-date-out Brier (gain = baseline - cue; + favours cue)")
    res = lodo(pts, "H")
    sc = scored(res)
    for date, v in res.items():
        mark = "scored" if date in sc else "not scored"
        print(f"{date}: n={v['n']} cue+={v['cue']} y={v['y']} base={v['bb']:.6f} cue={v['bc']:.6f} "
              f"gain={v['bb'] - v['bc']:+.6f} H coef(std)={v['coef']:+.3f} [{mark}]")
    G, npos, nd = summary(res)
    print(f"equal-date gain {G:+.6f}; positive on {npos}/{nd} scored dates")

    print("\n## Rotation null")
    rng = np.random.default_rng(SEED)
    null = []
    for k in range(a.draws):
        rh = rotate_heard(pts, cover, heard, rng)
        for p in pts:
            p["Hr"] = int(count_in(rh[p["tag"]], p["t"] - CUE_WIN, p["t"]) > 0)
        r = lodo(pts, "Hr", dates=list(sc))
        g = [r[d]["bb"] - r[d]["bc"] for d in sc if d in r]
        null.append(float(np.mean(g)))
    null = np.array(null)
    pval = (1 + int((null >= G).sum())) / (1 + len(null))
    print(f"draws={len(null)} null mean {null.mean():+.6f} 95th pct {np.percentile(null, 95):+.6f} p={pval:.3f}")

    print("\n## Placebo future cue (points with the placebo window inside the bout)")
    keep = lambda p: p["F"] >= 0
    rf = lodo(pts, "F", keep=keep)
    rh = lodo(pts, "H", keep=keep)
    common = [d for d in sc if d in rf and d in rh]
    gf = float(np.mean([rf[d]["bb"] - rf[d]["bc"] for d in common])) if common else math.nan
    gh = float(np.mean([rh[d]["bb"] - rh[d]["bc"] for d in common])) if common else math.nan
    for d in common:
        print(f"{d}: n={rf[d]['n']} F+={rf[d]['cue']} gainF={rf[d]['bb'] - rf[d]['bc']:+.6f} "
              f"H+={rh[d]['cue']} gainH={rh[d]['bb'] - rh[d]['bc']:+.6f}")
    print(f"on the primary scored dates: placebo gain {gf:+.6f}; cue gain on the same points {gh:+.6f}")

    print("\n## Date deletion (refit without the date)")
    for d in sc:
        r = lodo([p for p in pts if p["date"] != d], "H")
        g, pn, n = summary(r)
        print(f"without {d} (cue+ share {sc[d]['cue'] / sum(v['cue'] for v in sc.values()):.2f}): gain {g:+.6f} ({pn}/{n})")

    print("\n## Interleaving sensitivity: drop heard codas within 2 s of a wearer coda")
    for p in pts:
        h = heard[p["tag"]]
        o = ownt[p["tag"]]
        hs = [x for x in h if not (len(o) and np.min(np.abs(o - x)) <= 2.0)]
        p["Hi"] = int(any(p["t"] - CUE_WIN < x <= p["t"] for x in hs))
    ri = lodo(pts, "Hi")
    gi, pi, ni = summary(ri)
    print(f"gain {gi:+.6f}; positive on {pi}/{ni} scored dates")

    if a.posthoc:
        posthoc(pts, rf, common, heard)

    print("\n## Verdict (plan rule)")
    if nd < 3:
        v = "INCONCLUSIVE (fewer than three scored dates)"
    elif G >= 0.002 and npos >= math.ceil(2 * nd / 3) and pval <= 0.05 and gf < G / 2:
        v = "SUPPORTED (exploratory)"
    elif G <= 0 or pval > 0.20:
        v = "NOT SUPPORTED"
    else:
        v = "INCONCLUSIVE"
    print(v)


if __name__ == "__main__":
    main()
