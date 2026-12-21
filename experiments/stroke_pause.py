"""Does another whale's coda delay the listener's next tail stroke?

Implements experiments/stroke-pause-plan.md. Run with NumPy and SciPy:

    python -I experiments/stroke_pause.py "$D" [--test] [--cases FILE] [--perms N]

D holds S01/, S19A/ and S06/ as listed in experiments/stroke-pause.sha256.
"""
import argparse
import bisect
import csv
import hashlib
import math
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.io import loadmat
from scipy.signal import butter, lfilter

DEV_DATES = ("2014-04-16", "2014-04-24", "2014-04-29", "2015-03-02",
             "2015-03-19", "2015-03-26", "2015-03-31")
S19A = "S19A/dswp-2014-2016-retagged-maor-2025.csv"
S01 = "S01/DominicaCodas.csv"
SEED = 20261221
TOL = Fraction(2, 1000)
HIST, NEAR, SPACE, GRID = 30, 10, 10, 10
FEATURES = ("depth", "depth_rate", "pitch_deg", "logP", "cv", "amp_deg",
            "phase", "n_codas30")
CUE_REASONS = ("tag without wearer label", "no sensor file", "cue end unknown",
               "outside sensor record", "sensor gap", "shallow", "no rhythm",
               "irregular rhythm", "weak rhythm", "rhythm already interrupted",
               "wearer calling", "coda end unknown", "duplicate in history",
               "duplicate in target", "sensor gap in outcome", "spacing")
CTRL_REASONS = ("sensor gap", "shallow", "no rhythm", "irregular rhythm",
                "weak rhythm", "rhythm already interrupted", "wearer calling",
                "coda nearby", "coda end unknown", "duplicate in history",
                "duplicate in target", "sensor gap in outcome")


# ---------------------------------------------------------------- inputs

def manifest():
    out = {}
    for line in Path(__file__).with_name("stroke-pause.sha256").read_text().splitlines():
        if line.strip():
            h, name = line.split()
            out[name] = h
    return out


def checked(root, name, hashes):
    path = root / name
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != hashes[name]:
            raise ValueError(f"Unexpected input: {name}")
    return path


def iso(s):
    d, m, y = s.strip().replace("/", "-").split("-")
    return f"{int(y):04d}-{int(m):02d}-{int(d):02d}"


def load_codas(root, hashes):
    dates = {}
    with checked(root, S01, hashes).open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            dates[r["codaNUM2018"]] = iso(r["Date"])
    rows = []
    with checked(root, S19A, hashes).open(encoding="utf-8-sig", newline="") as f:
        for line, r in enumerate(csv.DictReader(f), 2):
            n = int(r["nClicks"])
            gaps = [Fraction(r[f"ICI{j}"]) for j in range(1, min(n - 1, 40) + 1)]
            start = Fraction(r["TsTo"])
            known = n <= 40 and all(g > 0 for g in gaps)
            end = start + sum(gaps, Fraction(0)) if known else None
            focal = {"1.0": 1, "0.0": 0}.get(r["Focal"].strip())
            rows.append(dict(line=line, tag=r["Tag"][2:], rec=r["REC"], n=n,
                             gaps=gaps, start=start, end=end, focal=focal,
                             date=dates.get(r["codaNUM2018"])))
    tagdate = {}
    for t in {r["tag"] for r in rows}:
        c = Counter(r["date"] for r in rows if r["tag"] == t and r["date"])
        tagdate[t] = c.most_common(1)[0][0] if c else None
    for r in rows:
        r["tdate"] = tagdate[r["tag"]]
    return rows, tagdate


def flag_duplicates(rows):
    """Wearer rows matched on another tag of the same date flag both rows."""
    by_date = defaultdict(list)
    for r in rows:
        if r["tdate"]:
            by_date[r["tdate"]].append(r)
    flagged = set()
    for group in by_date.values():
        for a in group:
            if a["focal"] != 1:
                continue
            for b in group:
                if b["tag"] == a["tag"] or b["n"] != a["n"]:
                    continue
                if all(abs(x - y) <= TOL for x, y in zip(a["gaps"], b["gaps"])):
                    flagged.add(a["line"])
                    flagged.add(b["line"])
    return flagged


def sensor_name(tag, have):
    for name in have:
        if name.startswith("S06/sw") and name[9:13] == tag:
            return name
    return None


def load_sensor(root, name, hashes):
    m = loadmat(checked(root, name, hashes), variable_names=["p", "pitch", "fs"])
    fs = Fraction(str(float(np.asarray(m["fs"]).ravel()[0])))
    return dict(p=np.asarray(m["p"], float).ravel(),
                pitch=np.asarray(m["pitch"], float).ravel(), fs=fs)


def stroke_signal(pitch, fs):
    b, a = butter(2, [0.10, 0.35], btype="band", fs=float(fs))
    x = np.where(np.isfinite(pitch), pitch, 0.0)
    return lfilter(b, a, x)


def crossings(y):
    return np.flatnonzero((y[:-1] < 0) & (y[1:] >= 0)) + 1


# ---------------------------------------------------------------- features

def floor_index(t, fs):
    return math.floor(Fraction(t) * fs)


def rhythm_state(t, s):
    """Features at moment t from samples <= floor(t*fs). Returns (reason, dict)."""
    fs, p, pitch, y, up = s["fs"], s["p"], s["pitch"], s["y"], s["up"]
    k = floor_index(t, fs)
    w30, w10 = int(HIST * fs), int(10 * fs)
    if k < w30 or k >= len(p):
        return "sensor gap", None
    seg = slice(k - w30 + 1, k + 1)
    if not (np.all(np.isfinite(p[seg])) and np.all(np.isfinite(pitch[seg]))):
        return "sensor gap", None
    if p[k] < 20:
        return "shallow", None
    lo = math.floor((Fraction(t) - HIST) * fs)
    i0, i1 = np.searchsorted(up, lo, "right"), np.searchsorted(up, k, "right")
    marks = up[i0:i1]
    if len(marks) < 4:
        return "no rhythm", None
    iv = [Fraction(int(b - a)) / fs for a, b in zip(marks[:-1], marks[1:])]
    srt = sorted(iv)
    h = len(srt) // 2
    Pq = srt[h] if len(srt) % 2 else (srt[h - 1] + srt[h]) / 2  # exact median
    P = float(Pq)
    ivf = np.array([float(x) for x in iv])
    cv = float(np.std(ivf) / np.mean(ivf))
    if not (3 <= Pq <= 10 and cv <= 0.25):
        return "irregular rhythm", None
    amp = float(np.sqrt(np.mean(y[seg] ** 2)))
    if amp < math.radians(1.0):
        return "weak rhythm", None
    cq = Fraction(int(marks[-1])) / fs
    tq = Fraction(t)
    if cq < tq - Fraction(3, 2) * Pq:
        return "rhythm already interrupted", None
    m = math.floor((tq - cq) / Pq) + 1          # smallest m >= 1 with c + m P > t, exact
    Fq = cq + m * Pq
    f = dict(k=k, P=P, F=float(Fq), Fq=Fq, Pq=Pq, depth=float(p[k]),
             depth_rate=float((p[k] - p[k - w10]) / 10),
             pitch_deg=float(np.degrees(np.mean(pitch[k - w10 + 1:k + 1]))),
             logP=math.log(P), cv=cv, amp_deg=math.degrees(amp),
             phase=float((tq - cq) / Pq))
    return None, f


def outcome(f, s):
    fs, up, p, pitch = s["fs"], s["up"], s["p"], s["pitch"]
    k, F, P = f["k"], f["F"], f["P"]
    last = math.floor((f["Fq"] + f["Pq"] / 2) * fs)
    if last >= len(p) or not (np.all(np.isfinite(p[k + 1:last + 1])) and
                              np.all(np.isfinite(pitch[k + 1:last + 1]))):
        return None, None
    j = np.searchsorted(up, k, "right")
    nxt = up[j] if j < len(up) else None
    Y = int(nxt is None or nxt > last)
    if nxt is None:
        R = 2.0
    else:
        R = min(2.0, max(-0.5, (nxt / float(fs) - F) / P))
    return Y, R


class TagRows(list):
    """Rows of one tag sorted by start, with a start index for windowing."""

    def __init__(self, rows):
        super().__init__(sorted(rows, key=lambda r: (r["start"], r["line"])))
        self.starts = [r["start"] for r in self]

    def between(self, lo, hi):
        """Rows with lo < start <= hi."""
        return self[bisect.bisect_right(self.starts, lo):bisect.bisect_right(self.starts, hi)]


def coda_context(t, tag_rows, flagged, cue=None):
    """Marks available at t: wearer calling, unknown ends, duplicates, count.

    Codas last a few seconds, so rows that started more than 60 s before t
    cannot be in progress or have ended within the last 30 s."""
    t = Fraction(t)
    wearer = False
    unknown = False
    dup_hist = False
    nearby = False
    n30 = 0
    for r in tag_rows.between(t - 60, t):
        is_cue = cue is not None and r["line"] == cue["line"]
        if r["end"] is None:
            if r["start"] > t - HIST and not is_cue:
                unknown = True
            if r["line"] in flagged and r["start"] > t - HIST:
                dup_hist = True
            continue
        running = r["end"] > t
        if r["focal"] == 1 and (running or (cue is not None and r["start"] >= cue["start"])):
            wearer = True
        if r["line"] in flagged and (running or r["end"] > t - HIST):
            dup_hist = True
        if running or r["end"] > t - NEAR:
            nearby = True
        if not running and r["end"] > t - HIST and not is_cue:
            n30 += 1
    return dict(wearer=wearer, unknown=unknown, dup_hist=dup_hist,
                nearby=nearby, n30=n30)


def dup_target(t, tag_rows, flagged, horizon=15):
    t = Fraction(t)
    return any(r["line"] in flagged for r in tag_rows.between(t, t + horizon))


def evaluate(t, kind, s, tag_rows, flagged, cue=None):
    """First failing reason or the case dict. kind is 'cue' or 'control'."""
    reason, f = rhythm_state(t, s)
    if reason:
        return reason, None
    ctx = coda_context(t, tag_rows, flagged, cue)
    if ctx["wearer"]:
        return "wearer calling", None
    if kind == "control" and ctx["nearby"]:
        return "coda nearby", None
    if ctx["unknown"]:
        return "coda end unknown", None
    if ctx["dup_hist"] or (cue is not None and cue["line"] in flagged):
        return "duplicate in history", None
    if dup_target(t, tag_rows, flagged):
        return "duplicate in target", None
    Y, R = outcome(f, s)
    if Y is None:
        return "sensor gap in outcome", None
    f.update(n_codas30=ctx["n30"], Y=Y, R=R, t=float(t))
    return None, f


# ---------------------------------------------------------------- cohort

def build(root, hashes, rows, tagdate, flagged, restrict_spans=False):
    by_tag = defaultdict(list)
    for r in rows:
        by_tag[r["tag"]].append(r)
    by_tag = {t: TagRows(v) for t, v in by_tag.items()}
    cue_count = defaultdict(Counter)
    ctrl_count = defaultdict(Counter)
    cases = []
    placebo = []
    sensors = {}
    for tag in sorted(by_tag):
        tr = by_tag[tag]
        cands = [r for r in tr if r["focal"] == 0]
        if all(r["focal"] is None for r in tr):
            cue_count[tag]["tag without wearer label"] += sum(r["focal"] is None for r in tr)
            continue
        name = sensor_name(tag, hashes)
        if name is None or not (root / name).exists():
            cue_count[tag]["no sensor file"] += len(cands)
            continue
        s = load_sensor(root, name, hashes)
        s["y"] = stroke_signal(s["pitch"], s["fs"])
        s["up"] = crossings(s["y"])
        sensors[tag] = s
        date = tagdate[tag]
        last_kept = None
        for r in sorted(cands, key=lambda r: (r["end"] is None, r["end"] or 0, r["line"])):
            if r["end"] is None:
                cue_count[tag]["cue end unknown"] += 1
                continue
            t0 = r["end"]
            if floor_index(t0, s["fs"]) >= len(s["p"]):
                cue_count[tag]["outside sensor record"] += 1
                continue
            reason, f = evaluate(t0, "cue", s, tr, flagged, cue=r)
            if reason is None and last_kept is not None and t0 - last_kept < SPACE:
                reason = "spacing"
            if reason:
                cue_count[tag][reason] += 1
                continue
            last_kept = t0
            cue_count[tag]["retained"] += 1
            f.update(tag=tag, date=date, cue=1, line=r["line"], rec=r["rec"])
            cases.append(f)
            tp = r["start"] - Fraction(3, 2) * f["Pq"] - Fraction(1, 10)
            pr, pf = evaluate(tp, "placebo", s, tr, flagged)
            if pr is None and pf["Fq"] + pf["Pq"] / 2 >= r["start"]:
                pr = "placebo window overlaps cue"
            placebo.append(dict(line=r["line"], date=date, tag=tag, Y=f["Y"],
                                reason=pr, Yp=None if pr else pf["Y"]))
        spans = defaultdict(list)
        for r in tr:
            if r["end"] is not None:
                spans[r["rec"]].append((r["start"], r["end"]))
        spans = [(min(a for a, _ in v), max(b for _, b in v)) for v in spans.values()]
        nmax = math.floor((len(s["p"]) - 1) / s["fs"] / GRID)
        for j in range(nmax + 1):
            t = Fraction(GRID * j)
            reason, f = evaluate(t, "control", s, tr, flagged)
            if reason:
                ctrl_count[tag][reason] += 1
                continue
            if restrict_spans and not any(a <= t <= b for a, b in spans):
                ctrl_count[tag]["outside annotated span"] += 1
                continue
            ctrl_count[tag]["retained"] += 1
            f.update(tag=tag, date=date, cue=0, line=0, rec="")
            cases.append(f)
    return cases, placebo, cue_count, ctrl_count, sensors


# ---------------------------------------------------------------- model

def standardize(Xtr, Xte):
    mu = Xtr.mean(0)
    sd = Xtr.std(0)
    sd[sd == 0] = 1
    return (Xtr - mu) / sd, (Xte - mu) / sd


def ridge_logistic(X, y, lam=1.0):
    n, d = X.shape
    Z = np.hstack([np.ones((n, 1)), X])
    w = np.zeros(d + 1)
    pen = np.full(d + 1, lam)
    pen[0] = 0
    for _ in range(200):
        q = 1 / (1 + np.exp(-(Z @ w)))
        g = Z.T @ (q - y) + pen * w
        H = (Z * (q * (1 - q))[:, None]).T @ Z + np.diag(pen)
        step = np.linalg.solve(H, g)
        w -= step
        if np.max(np.abs(step)) < 1e-10:
            break
    return w


def predict(w, X):
    return 1 / (1 + np.exp(-(w[0] + X @ w[1:])))


def matrix(cases, cue_col):
    X = np.array([[c[f] for f in FEATURES] for c in cases], float)
    if cue_col:
        X = np.hstack([X, np.array([[c["cue"]] for c in cases], float)])
    return X


def lodo(cases, dates, cue=None):
    """Leave-one-date-out gains. cue: optional override of the cue column."""
    cue_vals = np.array([c["cue"] for c in cases], float) if cue is None else cue
    Xb = matrix(cases, False)
    Xc = np.hstack([Xb, cue_vals[:, None]])
    y = np.array([c["Y"] for c in cases], float)
    d = np.array([c["date"] for c in cases])
    out = {}
    for dt in dates:
        te = d == dt
        tr = np.isin(d, [x for x in dates if x != dt])
        if not te.any() or cue_vals[te].sum() == 0:
            continue
        a, b = standardize(Xb[tr], Xb[te])
        wb = ridge_logistic(a, y[tr])
        pb = predict(wb, b)
        a, b = standardize(Xc[tr], Xc[te])
        wc = ridge_logistic(a, y[tr])
        pc = predict(wc, b)
        isc = cue_vals[te] == 1
        out[dt] = dict(gain=float(np.mean((pb - y[te]) ** 2) - np.mean((pc - y[te]) ** 2)),
                       coef=float(wc[-1]), excess=float(np.mean(y[te][isc] - pb[isc])),
                       n=int(te.sum()), cues=int(isc.sum()))
    return out


def transfer(cases, train_dates, test_dates):
    Xb, Xc = matrix(cases, False), matrix(cases, True)
    y = np.array([c["Y"] for c in cases], float)
    d = np.array([c["date"] for c in cases])
    cue = np.array([c["cue"] for c in cases])
    tr = np.isin(d, train_dates)
    out = {}
    for dt in test_dates:
        te = d == dt
        if not te.any() or cue[te].sum() == 0:
            continue
        a, b = standardize(Xb[tr], Xb[te])
        pb = predict(ridge_logistic(a, y[tr]), b)
        a, b = standardize(Xc[tr], Xc[te])
        pc = predict(ridge_logistic(a, y[tr]), b)
        isc = cue[te] == 1
        out[dt] = dict(gain=float(np.mean((pb - y[te]) ** 2) - np.mean((pc - y[te]) ** 2)),
                       excess=float(np.mean(y[te][isc] - pb[isc])), n=int(te.sum()),
                       cues=int(isc.sum()))
    return out


def mh_rd(cases):
    num = den = 0.0
    for tag in sorted({c["tag"] for c in cases}):
        g = [c for c in cases if c["tag"] == tag]
        n1 = sum(c["cue"] for c in g)
        n0 = len(g) - n1
        if n1 == 0 or n0 == 0:
            continue
        a = sum(c["Y"] for c in g if c["cue"])
        b = sum(c["Y"] for c in g if not c["cue"])
        N = n1 + n0
        num += (a * n0 - b * n1) / N
        den += n1 * n0 / N
    return num / den if den else float("nan")


def bootstrap_mh(cases, draws=2000, seed=SEED):
    rng = np.random.default_rng(seed)
    dates = sorted({c["date"] for c in cases})
    by = {d: [c for c in cases if c["date"] == d] for d in dates}
    vals = []
    for _ in range(draws):
        pick = rng.choice(len(dates), len(dates), replace=True)
        sample = []
        for i, j in enumerate(pick):
            for c in by[dates[j]]:
                sample.append(dict(c, tag=f"{i}:{c['tag']}"))
        v = mh_rd(sample)
        if not math.isnan(v):
            vals.append(v)
    return float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))


def permutation(cases, dates, observed, n, seed=SEED):
    rng = np.random.default_rng(seed)
    tags = np.array([c["tag"] for c in cases])
    cue = np.array([c["cue"] for c in cases], float)
    idx = {t: np.flatnonzero(tags == t) for t in sorted(set(tags))}
    hits = 0
    for _ in range(n):
        perm = cue.copy()
        for ix in idx.values():
            perm[ix] = cue[rng.permutation(ix)]
        g = lodo(cases, dates, perm)
        if np.mean([v["gain"] for v in g.values()]) >= observed:
            hits += 1
    return hits / n


def verdict(cases, dates, perms, quiet=False):
    per = Counter(c["date"] for c in cases if c["cue"])
    enough = [d for d in dates if per[d] >= 5]
    if len(enough) < 3:
        return "evidence gap", {}
    folds = lodo(cases, dates)
    gain = float(np.mean([v["gain"] for v in folds.values()]))
    pos = sum(v["gain"] > 0 for v in folds.values())
    coef_all = all(v["coef"] > 0 for v in folds.values())
    rd = mh_rd(cases)
    dom = max(dates, key=lambda d: per[d])
    rest = [d for d in dates if d != dom]
    dfolds = lodo([c for c in cases if c["date"] != dom], rest)
    dgain = float(np.mean([v["gain"] for v in dfolds.values()])) if dfolds else float("nan")
    dcoef = all(v["coef"] > 0 for v in dfolds.values()) if dfolds else False
    if gain <= 0 or rd <= 0:
        v = "fails"
        p = None
    else:
        p = permutation(cases, dates, gain, perms) if perms else 0.0
        ok = (pos > len(folds) / 2 and coef_all and p <= 0.05 and dgain > 0 and dcoef)
        v = "supported" if ok else "inconclusive"
    return v, dict(folds=folds, gain=gain, pos=pos, coef_all=coef_all, rd=rd,
                   dom=dom, dfolds=dfolds, dgain=dgain, dcoef=dcoef, p=p)


# ---------------------------------------------------------------- tests

def synthetic(beta, seed):
    rng = np.random.default_rng(seed)
    cases = []
    for di in range(6):
        for ti in range(2):
            for i in range(400):
                f = {k: float(rng.normal()) for k in FEATURES}
                cue = int(rng.random() < 0.15)
                z = -1.5 + 0.5 * f["depth"] + beta * cue
                f.update(cue=cue, Y=int(rng.random() < 1 / (1 + math.exp(-z))),
                         date=f"d{di}", tag=f"d{di}t{ti}")
                cases.append(f)
    return cases


def self_test(root, hashes, rows, flagged):
    # floor indexing
    for fs in (Fraction(10), Fraction(25, 2)):
        for k in (0, 7, 12345):
            assert floor_index((k + Fraction(999, 1000)) / fs, fs) == k
            assert floor_index(Fraction(k) / fs, fs) == k
    # no look-ahead on a real tag, selection path included
    tag = "090b"
    tr = TagRows([r for r in rows if r["tag"] == tag])
    s = load_sensor(root, sensor_name(tag, hashes), hashes)
    s["y"] = stroke_signal(s["pitch"], s["fs"])
    s["up"] = crossings(s["y"])
    rng = np.random.default_rng(1)
    moments = [(r["end"], "cue", r) for r in tr if r["focal"] == 0 and r["end"]][:60]
    moments += [(Fraction(GRID * j), "control", None) for j in range(600, 3300, 37)]
    checked_n = 0
    for t, kind, cue in moments:
        k = floor_index(t, s["fs"])
        if k + 2 >= len(s["p"]):
            continue
        r1, f1 = rhythm_state(t, s)
        c1 = coda_context(t, tr, flagged, cue)
        s2 = dict(s)
        p2, q2 = s["p"].copy(), s["pitch"].copy()
        p2[k + 1:] = rng.normal(0, 500, len(p2) - k - 1)
        q2[k + 1:] = rng.normal(0, 3, len(q2) - k - 1)
        s2.update(p=p2, pitch=q2)
        s2["y"] = stroke_signal(q2, s["fs"])
        s2["up"] = crossings(s2["y"])
        fake = dict(line=-1, tag=tag, rec="x", n=5, gaps=[], start=t + Fraction(1, 100),
                    end=t + 1, focal=1, date=None, tdate=None)
        tr2 = TagRows(list(tr) + [fake])
        r2, f2 = rhythm_state(t, s2)
        c2 = coda_context(t, tr2, flagged | {-1}, cue)
        assert r1 == r2, (t, r1, r2)
        assert c1 == c2, (t, c1, c2)
        if f1:
            for key in FEATURES[:-1] + ("k", "P", "F"):
                assert f1[key] == f2[key], (t, key)
        # eligibility up to the outcome step is unchanged
        e1 = evaluate(t, kind, s, tr, flagged, cue)[0]
        e2 = evaluate(t, kind, s2, tr, flagged, cue)[0]
        pre = set(CTRL_REASONS[:-2]) | {"spacing"}
        if e1 in pre or e2 in pre:
            assert e1 == e2, (t, e1, e2)
        checked_n += 1
    # duplicate-flagged cue rejected regardless of windows
    cue = next(r for r in tr if r["focal"] == 0 and r["end"])
    reason, _ = evaluate(cue["end"], "cue", s, tr, flagged | {cue["line"]}, cue=cue)
    assert reason is not None
    if rhythm_state(cue["end"], s)[0] is None:
        assert reason in ("duplicate in history", "wearer calling", "coda end unknown")
    # synthetic direction tests
    dates = [f"d{i}" for i in range(6)]
    fwd, _ = verdict(synthetic(1.5, 3), dates, 200)
    rev, _ = verdict(synthetic(-1.5, 4), dates, 0)
    assert fwd == "supported", fwd
    assert rev != "supported", rev
    print(f"self-test passed: {checked_n} moments unchanged after overwriting samples "
          f"after t and adding a later coda; forward synthetic {fwd}, reverse {rev}")


# ---------------------------------------------------------------- report

def report_counts(title, counts, reasons):
    print(f"\n{title}")
    total = Counter()
    for tag in sorted(counts):
        c = counts[tag]
        total.update(c)
        print(f"  {tag}: candidates {sum(c.values())}, retained {c['retained']}, " +
              ", ".join(f"{r} {c[r]}" for r in reasons if c[r]))
    extra = [r for r in total if r not in reasons and r != "retained"]
    print(f"  total candidates {sum(total.values())} = retained {total['retained']} + " +
          " + ".join(f"{r} {total[r]}" for r in list(reasons) + extra if total[r]))
    return total


def direction(c):
    if c["depth_rate"] > 0.3:
        return "descending"
    if c["depth_rate"] < -0.3:
        return "ascending"
    return "level"


def details(cases):
    """Post hoc, after scoring: case list and rates by vertical direction."""
    print("\nDETAILS (post hoc, not part of the verdict)")
    print("  tag date S19A_line t0_s depth_m rate_m_s pitch_deg P_s phase codas30 Y R")
    for c in cases:
        if c["cue"]:
            print(f"  {c['tag']} {c['date']} {c['line']} {c['t']:.4f} {c['depth']:.1f} "
                  f"{c['depth_rate']:+.2f} {c['pitch_deg']:+.1f} {c['P']:.2f} {c['phase']:.2f} "
                  f"{c['n_codas30']} {c['Y']} {c['R']:+.2f}")
    for label, group in (("development", [c for c in cases if c["date"] in DEV_DATES]),
                         ("later", [c for c in cases if c["date"] not in DEV_DATES])):
        for dname in ("descending", "level", "ascending"):
            g = [c for c in group if direction(c) == dname]
            cu = [c["Y"] for c in g if c["cue"]]
            co = [c["Y"] for c in g if not c["cue"]]
            print(f"  {label} {dname} (rate >0.3 / |rate|<=0.3 / < -0.3 m/s): cues delayed "
                  f"{sum(cu)}/{len(cu)}, controls {sum(co)}/{len(co)} = "
                  f"{(sum(co) / len(co)) if co else float('nan'):.3f}")
    dev = [c for c in cases if c["date"] in DEV_DATES]
    top = Counter(c["tag"] for c in dev if c["cue"]).most_common(1)[0][0]
    rest = [c for c in dev if c["tag"] != top]
    cu = [c["Y"] for c in rest if c["cue"]]
    co = [c["Y"] for c in rest if not c["cue"]]
    print(f"  development without tag {top}: cues delayed {sum(cu)}/{len(cu)}, "
          f"controls {sum(co)}/{len(co)} = {sum(co) / len(co):.4f}")
    tags = sorted({c["tag"] for c in cases if c["cue"]})
    for tag in tags:
        t = sorted(c["t"] for c in cases if c["cue"] and c["tag"] == tag)
        groups = [[t[0]]]
        for x in t[1:]:
            (groups[-1].append(x) if x - groups[-1][-1] <= 600 else groups.append([x]))
        dly = [sum(c["Y"] for c in cases if c["cue"] and c["tag"] == tag and g[0] <= c["t"] <= g[-1])
               for g in groups]
        print(f"  {tag}: {len(t)} cues in {len(groups)} episodes (gaps > 600 s); delayed per episode "
              + " ".join(f"{d}/{len(g)}" for d, g in zip(dly, groups)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--perms", type=int, default=1000)
    ap.add_argument("--cases")
    ap.add_argument("--details", action="store_true",
                    help="post hoc: list retained cues and delay rates by vertical direction")
    args = ap.parse_args()
    root = Path(args.root)
    hashes = manifest()
    rows, tagdate = load_codas(root, hashes)
    flagged = flag_duplicates(rows)
    if args.test:
        self_test(root, hashes, rows, flagged)
        return
    print("tag dates (S01 Date):", ", ".join(f"{t} {d}" for t, d in sorted(tagdate.items())))
    print(f"cross-view duplicate flags: {len(flagged)} rows")
    cases, placebo, cc, kc, _ = build(root, hashes, rows, tagdate, flagged)
    tc = report_counts("Cue candidates (non-wearer codas)", cc, CUE_REASONS)
    kt = report_counts("Control candidates (10 s grid)", kc, CTRL_REASONS)
    print(f"duplicate blocks: cues history {tc['duplicate in history']}, target "
          f"{tc['duplicate in target']}; controls history {kt['duplicate in history']}, "
          f"target {kt['duplicate in target']}")
    if args.cases:
        with open(args.cases, "w", newline="") as f:
            w = csv.writer(f, delimiter="\t")
            w.writerow(["tag", "date", "cue", "line", "t", "Y", "R"] + list(FEATURES))
            for c in cases:
                w.writerow([c["tag"], c["date"], c["cue"], c["line"], f"{c['t']:.4f}",
                            c["Y"], f"{c['R']:.6f}"] + [f"{c[x]:.9f}" for x in FEATURES])
    dev = [c for c in cases if c["date"] in DEV_DATES]
    later = [c for c in cases if c["date"] not in DEV_DATES]
    if args.details:
        details(cases)
    print("\nPer date (development first): cues, controls, delayed share cue / control")
    for d in sorted({c["date"] for c in cases}, key=lambda d: (d not in DEV_DATES, d)):
        g = [c for c in cases if c["date"] == d]
        cu = [c["Y"] for c in g if c["cue"]]
        co = [c["Y"] for c in g if not c["cue"]]
        tags = ",".join(sorted({c["tag"] for c in g}))
        print(f"  {d} [{tags}] cues {len(cu)} controls {len(co)} "
              f"delayed {sum(cu)}/{len(cu)} = {np.mean(cu) if cu else float('nan'):.3f} vs "
              f"{sum(co)}/{len(co)} = {np.mean(co) if co else float('nan'):.3f}")
    v, res = verdict(dev, list(DEV_DATES), args.perms)
    print(f"\nPRIMARY (development dates) verdict: {v}")
    if res:
        for d, x in res["folds"].items():
            print(f"  fold {d}: rows {x['n']} cues {x['cues']} Brier gain {x['gain']:+.9f} "
                  f"cue coef {x['coef']:+.4f} excess delays {x['excess']:+.4f}")
        print(f"  mean gain {res['gain']:+.10f}; positive {res['pos']}/{len(res['folds'])}; "
              f"cue coef > 0 in every fold: {res['coef_all']}")
        lo, hi = bootstrap_mh(dev)
        print(f"  MH risk difference (by tag) {res['rd']:+.4f}, date bootstrap 95% [{lo:+.4f}, {hi:+.4f}]")
        print(f"  dominant date {res['dom']} dropped and refit: mean gain {res['dgain']:+.10f}, "
              f"coef > 0 every fold {res['dcoef']}")
        for d, x in res["dfolds"].items():
            print(f"    fold {d}: gain {x['gain']:+.6f} coef {x['coef']:+.4f}")
        print(f"  permutation p: {res['p'] if res['p'] is not None else 'not run (gate already failed)'}")
    # secondary
    print("\nSECONDARY (not part of the verdict)")
    tr = transfer(cases, list(DEV_DATES), sorted({c['date'] for c in later}))
    for d, x in tr.items():
        print(f"  later {d}: rows {x['n']} cues {x['cues']} gain {x['gain']:+.9f} excess {x['excess']:+.4f}")
    if tr:
        print(f"  later dates mean gain {np.mean([x['gain'] for x in tr.values()]):+.10f}, "
              f"positive {sum(x['gain'] > 0 for x in tr.values())}/{len(tr)}, "
              f"MH RD {mh_rd(later):+.4f}")
    pc = Counter(p["reason"] or "scored" for p in placebo)
    sc = [p for p in placebo if p["reason"] is None and p["date"] in DEV_DATES]
    print(f"  pre-coda placebo (all dates): {dict(pc)}")
    if sc:
        a = sum(p["Y"] for p in sc)
        b = sum(p["Yp"] for p in sc)
        both = Counter((p["Y"], p["Yp"]) for p in sc)
        print(f"  development placebo pairs {len(sc)}: delayed at cue {a}, before coda {b}; "
              f"discordant cue-only {both[(1, 0)]}, before-only {both[(0, 1)]}")
    print("  mean capped residual R (stroke time minus forecast, cycles), development:")
    for lab, val in (("cues", 1), ("controls", 0)):
        r = [c["R"] for c in dev if c["cue"] == val]
        print(f"    {lab}: n {len(r)} mean {np.mean(r):+.4f} median {np.median(r):+.4f}")
    cases2, _, _, kc2, _ = build(root, hashes, rows, tagdate, flagged, restrict_spans=True)
    dev2 = [c for c in cases2 if c["date"] in DEV_DATES]
    f2 = lodo(dev2, list(DEV_DATES))
    print(f"  controls inside annotated REC spans only: controls "
          f"{sum(1 for c in dev2 if not c['cue'])}, mean gain "
          f"{np.mean([x['gain'] for x in f2.values()]):+.7f} "
          f"({sum(x['gain'] > 0 for x in f2.values())}/{len(f2)} positive), MH RD {mh_rd(dev2):+.4f}")


if __name__ == "__main__":
    main()
