"""Caller identity from position on the S06 v2 vertical array (13 April 2018).

Implements experiments/array-identity-plan.md. Reads the 30 merged
five-channel WAVs of deployment 1, matches direct-path arrivals across
channels 1, 3, 4 and 5, chooses the channel-depth assignment, localizes
clicks (range, depth), links them into position tracks and tests whether
the inter-pulse interval (IPI) and received level follow position.

    python -I experiments/array_identity.py "$D" --cache "$C" [--files dev|eval|all] [--details]

D holds the WAVs with their original names; C is an external cache
directory (per-file click tables as .npz, never committed). Only
aggregate numbers are printed; --details adds per-click locators
(file, 96 kHz sample index on channel 3) and per-source rows.
"""
import argparse
import hashlib
import itertools
import math
import os
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, fftconvolve, hilbert, resample_poly, sosfiltfilt

HERE = Path(__file__).resolve().parent
FS = 96000
CH = (0, 2, 3, 4)            # file columns of channels 1, 3, 4, 5 (channel 2 is zero)
NAMES = (1, 3, 4, 5)
REF = 1                      # index of channel 3 in CH
BAND = (2000, 24000)
CAND_X = 20.0                # candidate threshold, x local median envelope
CAND_SEP = 0.020
TPL = (-0.002, 0.010)        # envelope template around the peak
SEARCH = 0.060
RHO_MIN, RHO_GAP, UNIQ = 0.80, 0.10, 0.001
WAVE = (-0.0005, 0.0010)     # waveform refinement window
REFINE = 0.0003
CLOSURE = 0.10e-3
IPI_WIN = (-0.001, 0.012)
IPI_LAGS = (0.0015, 0.0060)
IPI_R, IPI_AGREE = 0.2, 0.10e-3
C0 = 1540.0
DEPTHS = (10.0, 30.0, 50.0, 70.0, 90.0)
ADMIT = 0.05e-3
DEV = range(1, 11)
EVAL = range(11, 31)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def inputs(folder, numbers, check=True):
    want = {}
    for line in (HERE / "vertical.sha256").read_text().split("\n"):
        if line.strip():
            digest, name = line.split()
            want[int(name.split("_file")[1][:3])] = (name, digest)
    out = []
    for n in numbers:
        name, digest = want[n]
        p = Path(folder) / name
        if check and sha256(p) != digest:
            sys.exit(f"hash mismatch: {name}")
        out.append((n, p))
    return out


def parabolic(y, i):
    if 0 < i < len(y) - 1:
        a, b, c = y[i - 1], y[i], y[i + 1]
        den = a - 2 * b + c
        if den != 0:
            return i + 0.5 * (a - c) / den
    return float(i)


def ncc(seg, tpl):
    """Pearson correlation of tpl against every window of seg (valid mode)."""
    t = tpl - tpl.mean()
    L = len(t)
    cc = fftconvolve(seg, t[::-1], mode="valid")
    s1 = np.cumsum(np.concatenate([[0.0], seg]))
    s2 = np.cumsum(np.concatenate([[0.0], seg * seg]))
    m = (s1[L:] - s1[:-L]) / L
    var = (s2[L:] - s2[:-L]) / L - m * m
    den = np.sqrt(np.maximum(var, 1e-30) * L) * np.linalg.norm(t)
    return cc / den


def best_peak(rho):
    i = int(np.argmax(rho))
    w = int(UNIQ * FS)
    mask = np.ones(len(rho), bool)
    mask[max(0, i - w):i + w + 1] = False
    second = float(rho[mask].max()) if mask.any() else -1.0
    return i, float(rho[i]), second


def env_lag(env, a, b, p, centre=0.0, half=SEARCH):
    """Lag (s) of channel b relative to a for the pattern at sample p on a."""
    t0, t1 = int(TPL[0] * FS), int(TPL[1] * FS)
    tpl = env[p + t0:p + t1, a]
    lo = p + int(round(centre * FS)) - int(half * FS) + t0
    hi = p + int(round(centre * FS)) + int(half * FS) + t1
    if lo < 0 or hi > env.shape[0]:
        return None
    rho = ncc(env[lo:hi, b], tpl)
    i, r, second = best_peak(rho)
    lag = (lo - t0 + parabolic(rho, i) - p) / FS
    return lag, r, second


def wave_refine(flt, a, b, p, lag):
    w0, w1 = int(WAVE[0] * FS), int(WAVE[1] * FS)
    tpl = flt[p + w0:p + w1, a]
    q = p + int(round(lag * FS))
    k = int(REFINE * FS)
    seg = flt[q + w0 - k:q + w1 + k, b]
    rho = ncc(seg, tpl)
    i = int(np.argmax(np.abs(rho)))
    pos = parabolic(np.abs(rho), i)
    return (q - k + pos - p) / FS, float(rho[i])


def ipi_one(env, q):
    a, b = q + int(IPI_WIN[0] * FS), q + int(IPI_WIN[1] * FS)
    e = env[a:b] - np.median(env[a:b])
    ac = np.correlate(e, e, mode="full")[len(e) - 1:]
    if ac[0] <= 0:
        return None, 0.0
    ac = ac / ac[0]
    l0, l1 = int(IPI_LAGS[0] * FS), int(IPI_LAGS[1] * FS)
    k = l0 + int(np.argmax(ac[l0:l1 + 1]))
    if ac[k] < IPI_R or not (l0 < k < l1):
        return None, float(ac[k])
    return parabolic(ac, k) / FS, float(ac[k])


def load(path):
    x, fs = sf.read(str(path), dtype="float32")
    assert fs == 288000 and x.shape[1] == 5
    y = resample_poly(x[:, CH], 1, 3, axis=0).astype(np.float64)
    sos = butter(4, BAND, btype="bandpass", fs=FS, output="sos")
    y = sosfiltfilt(sos, y, axis=0)
    return y, np.abs(hilbert(y, axis=0))


def candidates(env):
    e = env[:, REF]
    n = len(e)
    block = FS  # local median over +-1 s, evaluated per 0.5 s block
    meds = {}
    out = []
    from scipy.signal import find_peaks
    pk, _ = find_peaks(e, distance=int(CAND_SEP * FS))
    for p in pk:
        b = p // (FS // 2)
        if b not in meds:
            c = b * (FS // 2) + FS // 4
            meds[b] = float(np.median(e[max(0, c - block):min(n, c + block)]))
        if e[p] >= CAND_X * meds[b]:
            out.append((p, e[p] / meds[b]))
    edge = int(0.1 * FS)
    return [(p, s) for p, s in out if edge + int((SEARCH + 0.02) * FS) < p < n - edge - int((SEARCH + 0.02) * FS)]


def process(job):
    n, path, cache, deep = job
    match = (2, 3) if deep else (0, 2, 3)          # R2 (post hoc): channels 4 and 5 only
    dst = Path(cache) / f"file{n:03d}.npz"
    if dst.exists():
        return n, str(dst)
    flt, env = load(path)
    rows, fails = [], {"weak": 0, "ambiguous": 0, "closure": 0}
    for p, snr in candidates(env):
        lags, rhos, ok = {REF: 0.0}, {}, True
        for c in match:
            r = env_lag(env, REF, c, p)
            if r is None or r[1] < RHO_MIN:
                fails["weak"] += 1
                ok = False
                break
            if r[2] > r[1] - RHO_GAP:
                fails["ambiguous"] += 1
                ok = False
                break
            lags[c], rhos[c] = r[0], r[1]
        if not ok:
            continue
        # closure among channels 1, 4, 5 (indices 0, 2, 3)
        closed = True
        for a, b in [ab for ab in ((0, 2), (0, 3), (2, 3)) if set(ab) <= set(match)]:
            pa = p + int(round(lags[a] * FS))
            r = env_lag(env, a, b, pa)
            if r is None or abs(r[0] - (lags[b] - lags[a])) > CLOSURE:
                closed = False
                break
        if not closed:
            fails["closure"] += 1
            continue
        wl, ws = np.full(4, np.nan), np.zeros(4)
        wl[REF], ws[REF] = 0.0, 1.0
        for c in match:
            wl[c], ws[c] = wave_refine(flt, REF, c, p, lags[c])
        ipis, ipr, rl = np.full(4, np.nan), np.zeros(4), np.full(4, np.nan)
        for c in (REF,) + match:
            q = p + int(round(wl[c] * FS))
            seg = flt[q - int(0.0005 * FS):q + int(0.0005 * FS) + 1, c]
            rl[c] = 20 * math.log10(max(seg.max() - seg.min(), 1e-12))
            v, r = ipi_one(env[:, c], q)
            ipr[c] = r
            if v is not None:
                ipis[c] = v
        rows.append(np.concatenate([[n, p, snr], [lags.get(c, np.nan) for c in range(4)], wl, ws,
                                    [rhos.get(c, 1.0) for c in range(4)], ipis, ipr, rl]))
    ncand = len(candidates(env))
    arr = np.array(rows) if rows else np.zeros((0, 31))
    np.savez(dst, rows=arr, ncand=ncand, weak=fails["weak"], ambiguous=fails["ambiguous"],
             closure=fails["closure"])
    return n, str(dst)


COLS = (["file", "p", "snr"] + [f"envlag{c}" for c in NAMES] + [f"lag{c}" for c in NAMES]
        + [f"wsign{c}" for c in NAMES] + [f"erho{c}" for c in NAMES] + [f"ipi{c}" for c in NAMES]
        + [f"ipir{c}" for c in NAMES] + [f"rl{c}" for c in NAMES])
IX = {k: i for i, k in enumerate(COLS)}


def gather(cache, numbers):
    rows, cov = [], []
    for n in numbers:
        z = np.load(Path(cache) / f"file{n:03d}.npz")
        rows.append(z["rows"])
        cov.append((n, int(z["ncand"]), int(z["weak"]), int(z["ambiguous"]), int(z["closure"]), len(z["rows"])))
    return np.vstack(rows), cov


# ---------------------------------------------------------------- geometry

def grid():
    r = np.geomspace(5, 8000, 48)
    z = np.concatenate([np.linspace(0, 200, 21), np.linspace(220, 2000, 30)])
    R, Z = np.meshgrid(r, z)
    return R.ravel(), Z.ravel()


GR, GZ = grid()


def fit(times, depths, c=C0, init=None, iters=12):
    """Vectorized straight-ray fit. times: (N,4) arrival times (s); depths: (N,4) or (4,).
    Returns r, z, rms residual (s). Emission time eliminated by centring."""
    times = np.asarray(times, float)
    N = times.shape[0]
    depths = np.broadcast_to(np.asarray(depths, float), (N, 4))
    c = np.broadcast_to(np.asarray(c, float), (N,))
    tc = times - times.mean(1, keepdims=True)
    if init is None:
        best = np.full(N, np.inf)
        r0, z0 = np.zeros(N), np.zeros(N)
        for s in range(0, len(GR), 256):
            gr, gz = GR[s:s + 256], GZ[s:s + 256]
            d = np.sqrt(gr[None, :, None] ** 2 + (gz[None, :, None] - depths[:, None, :]) ** 2) / c[:, None, None]
            d = d - d.mean(2, keepdims=True)
            res = ((d - tc[:, None, :]) ** 2).sum(2)
            j = res.argmin(1)
            v = res[np.arange(N), j]
            better = v < best
            best[better], r0[better], z0[better] = v[better], gr[j[better]], gz[j[better]]
    else:
        r0, z0 = init
    r, z = r0.astype(float).copy(), z0.astype(float).copy()
    for _ in range(iters):
        D = np.sqrt(r[:, None] ** 2 + (z[:, None] - depths) ** 2)
        d = D / c[:, None]
        res = (d - d.mean(1, keepdims=True)) - tc
        Jr = r[:, None] / D / c[:, None]
        Jz = (z[:, None] - depths) / D / c[:, None]
        Jr -= Jr.mean(1, keepdims=True)
        Jz -= Jz.mean(1, keepdims=True)
        a, b, e = (Jr * Jr).sum(1), (Jr * Jz).sum(1), (Jz * Jz).sum(1)
        g1, g2 = (Jr * res).sum(1), (Jz * res).sum(1)
        det = a * e - b * b + 1e-30
        lam = 1e-12
        dr = -(e * g1 - b * g2) / (det + lam)
        dz = -(a * g2 - b * g1) / (det + lam)
        r = np.clip(r + np.clip(dr, -500, 500), 0.0, 20000.0)
        z = np.clip(z + np.clip(dz, -300, 300), 0.0, 3000.0)
    D = np.sqrt(r[:, None] ** 2 + (z[:, None] - depths) ** 2)
    d = D / c[:, None]
    res = (d - d.mean(1, keepdims=True)) - tc
    return r, z, np.sqrt((res ** 2).mean(1))  # plain RMS over the four channels


OFFSETS = np.zeros(4)  # constant clock offsets (s) for channels 1, 3, 4, 5, subtracted from lags


def arrival_times(rows):
    return np.stack([rows[:, IX[f"lag{c}"]] for c in NAMES], 1) - OFFSETS[None, :]


def fit_offsets(rows, perm, starts=None):
    """Three constant offsets (channels 1, 4, 5; channel 3 fixed) minimizing the median per-click RMS."""
    from scipy.optimize import minimize
    base = np.stack([rows[:, IX[f"lag{c}"]] for c in NAMES], 1)
    dz = np.array(perm)

    def obj(o):
        off = np.array([o[0], 0.0, o[1], o[2]]) * 1e-3
        return float(np.median(fit(base - off[None, :], dz)[2])) * 1e3

    starts = starts or [tuple(v) for v in itertools.product((-10, -5, 0, 5, 10), (-4, -2, 0, 2, 4), (-4, -2, 0, 2, 4))]
    starts = sorted(starts, key=obj)[:3]
    best = None
    for st in starts:
        m = minimize(obj, st, method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-5, maxiter=400))
        if best is None or m.fun < best.fun:
            best = m
    return np.array([best.x[0], 0.0, best.x[1], best.x[2]]) * 1e-3, best.fun


def choose_assignment(rows, details=False):
    times = arrival_times(rows)
    scores = []
    for perm in itertools.permutations(DEPTHS, 4):
        r, z, rms = fit(times, np.array(perm))
        scores.append(((rms <= ADMIT).mean(), np.median(rms), perm))
    scores.sort(key=lambda s: (-s[0], s[1]))
    return scores


def bound_violations(rows, perm, c=1545.0, slack=0.1e-3):
    t = arrival_times(rows)
    bad = np.zeros(len(t), bool)
    for i, j in itertools.combinations(range(4), 2):
        bad |= np.abs(t[:, i] - t[:, j]) > abs(perm[i] - perm[j]) / c + slack
    return bad


def localize(rows, perm, sigma, draws=200, seed=11):
    times = arrival_times(rows)
    r, z, rms = fit(times, np.array(perm))
    rng = np.random.default_rng(seed)
    N = len(times)
    R, Zs = np.zeros((draws, N)), np.zeros((draws, N))
    for k in range(draws):
        tt = times + rng.normal(0, sigma, times.shape)
        dd = np.array(perm)[None, :] + rng.normal(0, 1.0, (N, 4))
        cc = rng.uniform(1500, 1545, N)
        R[k], Zs[k], _ = fit(tt, dd, cc, init=(r, z))
    ang = np.degrees(np.arctan2(z - 50.0, r))
    A = np.degrees(np.arctan2(Zs - 50.0, R))
    q = lambda X: np.percentile(X, [5, 50, 95], axis=0)
    return dict(r=r, z=z, rms=rms, ang=ang, rq=q(R), zq=q(Zs), aq=q(A))


def click_ipi(rows):
    v = np.stack([rows[:, IX[f"ipi{c}"]] for c in NAMES], 1)
    med = np.nanmedian(np.where(np.isfinite(v), v, np.nan), 1)
    agree = (np.abs(v - med[:, None]) <= IPI_AGREE).sum(1)
    return np.where(agree >= 3, med, np.nan), v, med


def tracks(t, ang, z, localized):
    order = np.argsort(t)
    lab = -np.ones(len(t), int)
    last = []  # (time, angle, depth, localized)
    for i in order:
        best, bd = -1, 1e9
        for k, (tl, al, zl, ll) in enumerate(last):
            if t[i] - tl > 5.0 or abs(ang[i] - al) > 2.0:
                continue
            if localized[i] and ll and abs(z[i] - zl) > 30.0:
                continue
            if abs(ang[i] - al) < bd:
                best, bd = k, abs(ang[i] - al)
        if best < 0:
            last.append((t[i], ang[i], z[i], localized[i]))
            lab[i] = len(last) - 1
        else:
            last[best] = (t[i], ang[i], z[i] if localized[i] else last[best][2], localized[i] or last[best][3])
            lab[i] = best
    return lab


def mannwhitney(a, b):
    from scipy.stats import mannwhitneyu
    return float(mannwhitneyu(a, b, alternative="two-sided").pvalue)


def auc(pos, neg):
    pos, neg = np.asarray(pos), np.asarray(neg)
    if len(pos) == 0 or len(neg) == 0:
        return float("nan")
    s = sum(((p > neg).sum() + 0.5 * (p == neg).sum()) for p in pos)
    return float(s / (len(pos) * len(neg)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--cache", required=True)
    ap.add_argument("--files", default="all", choices=["dev", "eval", "all"])
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--no-hash", action="store_true")
    ap.add_argument("--details", action="store_true")
    ap.add_argument("--frozen-ipi", action="store_true", help="also report R1 with the original 3-of-4 IPI rule")
    ap.add_argument("--explore", action="store_true", help="exploratory pairs: 0.5-2 ms apart, and >= 5 valid IPIs")
    ap.add_argument("--dump", default=None, help="write click locators of R1 sources (CSV, outside the repository)")
    ap.add_argument("--deep-only", action="store_true", help="R2 post hoc: match channels 4 and 5 only (use a separate cache)")
    ap.add_argument("--assignment", default=None, help="comma list of depths for channels 1,3,4,5 (skip choice)")
    ap.add_argument("--offsets", default=None, help="fixed offsets in ms for channels 1,4,5 (skip fitting)")
    a = ap.parse_args()
    global DUMP
    if a.dump:
        DUMP = []
    os.makedirs(a.cache, exist_ok=True)
    nums = {"dev": list(DEV), "eval": list(EVAL), "all": list(DEV) + list(EVAL)}[a.files]
    files = inputs(a.folder, nums, check=not a.no_hash)
    print(f"inputs {len(files)} files, SHA-256 {'skipped' if a.no_hash else 'ok'}", flush=True)
    with Pool(a.jobs) as pool:
        for n, _ in pool.imap_unordered(process, [(n, str(p), a.cache, a.deep_only) for n, p in files]):
            pass
    dev_n = [n for n in nums if n in DEV]
    ev_n = [n for n in nums if n in EVAL]
    results = {}
    for label, group in (("dev", dev_n), ("eval", ev_n)):
        if not group:
            continue
        rows, cov = gather(a.cache, group)
        c = np.array([x[1:] for x in cov]).sum(0)
        print(f"[{label}] files {len(group)} candidates {c[0]} weak {c[1]} ambiguous {c[2]} closure-fail {c[3]} quality {c[4]}")
        results[label] = rows
    if a.deep_only:
        global RAW
        RAW = (4, 5)
        print("R2 (post hoc, after evaluation): channels 3, 4, 5 only; identity from the lags of 4 and 5")
        for label, rows in results.items():
            report_lag(label, rows, a.details, tag="R2")
            report_lag(label, rows, False, sep=(0.5e-3, SEP_MIN), tag="R2 close")
        write_dump(a.dump)
        return
    # ---- channel depths (development only)
    if a.assignment:
        perm = tuple(float(v) for v in a.assignment.split(","))
    else:
        sc = choose_assignment(results["dev"])
        print("[dev] assignment ranking (admitted fraction, median rms ms, depths for ch1,3,4,5):")
        for s in sc[:6]:
            print(f"   {s[0]:.3f} {1000 * s[1]:.4f} {s[2]}")
        perm = sc[0][2]
    print("fixed assignment ch1,3,4,5 =", perm)
    for label, rows in results.items():
        r, z, rms = fit(arrival_times(rows), np.array(perm))
        bad = bound_violations(rows, perm)
        print(f"[{label}] admitted {(rms <= ADMIT).sum()}/{len(rms)} ({(rms <= ADMIT).mean():.3f}); "
              f"median rms {1000 * np.median(rms):.4f} ms; bound violations at 1545 m/s + 0.1 ms: {bad.sum()}")
        if label == "eval" and not a.assignment:
            sc = choose_assignment(rows)
            print(f"[eval] best assignment on evaluation: {sc[0][2]} admitted {sc[0][0]:.3f}; "
                  f"fixed one ranks {1 + [s[2] for s in sc].index(perm)}")
    if a.offsets:
        o = [float(v) for v in a.offsets.split(",")]
        OFFSETS[:] = np.array([o[0], 0.0, o[1], o[2]]) * 1e-3
    elif "dev" in results:
        adm0 = (fit(arrival_times(results["dev"]), np.array(perm))[2] <= ADMIT).mean()
        if adm0 < 0.5:
            off, val = fit_offsets(results["dev"], perm)
            OFFSETS[:] = off
            print(f"[dev] admitted {adm0:.3f} < 0.5: fitted offsets ch1,ch4,ch5 = "
                  f"{1000 * off[0]:+.4f}, {1000 * off[2]:+.4f}, {1000 * off[3]:+.4f} ms (median rms {val:.4f} ms)")
    if OFFSETS.any():
        for label, rows in results.items():
            r, z, rms = fit(arrival_times(rows), np.array(perm))
            print(f"[{label}] with offsets: admitted {(rms <= ADMIT).sum()}/{len(rms)} ({(rms <= ADMIT).mean():.3f}); "
                  f"median rms {1000 * np.median(rms):.4f} ms")
    dev_rms = fit(arrival_times(results["dev"]), np.array(perm))[2] if "dev" in results else None
    sigma = max(0.02e-3, float(np.sqrt(np.mean(dev_rms[dev_rms <= ADMIT] ** 2)))) if dev_rms is not None else 0.02e-3
    print(f"bootstrap lag sigma {1000 * sigma:.4f} ms")
    for label, rows in results.items():
        report(label, rows, perm, sigma, a.details)
        report_lag(label, rows, a.details)
        if a.explore:
            report_lag(label, rows, False, sep=(0.5e-3, SEP_MIN), tag="EXPLORATORY close")
            report_lag(label, rows, False, min_n=5, tag="EXPLORATORY n>=5")
        if a.frozen_ipi:
            print(f"[{label}] sensitivity: frozen IPI rule (3 of 4 channels)")
            report_lag(label, rows, False, frozen_ipi=True)
    write_dump(a.dump)


def write_dump(path):
    if not path:
        return
    import csv
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(DUMP[0]))
        w.writeheader()
        w.writerows(DUMP)
    with open(path.replace(".csv", "-pairs.csv"), "w") as f:
        f.write("a,b,overlap,echo,kind\n" + "".join(f"{x},{y},{o:.1f},{int(e)},{k}\n" for x, y, o, e, k in PAIRS))
    print(f"dumped {len(DUMP)} source clicks and {len(PAIRS)} simultaneous pairs")


def report(label, rows, perm, sigma, details):
    L = localize(rows, perm, sigma)
    adm = L["rms"] <= ADMIT
    zw = L["zq"][2] - L["zq"][0]
    loc = adm & (zw <= 100)
    t = (rows[:, IX["file"]] - 1) * 60 + rows[:, IX["p"]] / FS
    print(f"[{label}] localized (admitted, depth 5-95% width <= 100 m): {loc.sum()}/{len(rows)}")
    if adm.any():
        print(f"[{label}] admitted clicks: median depth {np.median(L['z'][adm]):.0f} m, range {np.median(L['r'][adm]):.0f} m, "
              f"median depth CI width {np.median(zw[adm]):.0f} m, angle CI width {np.median((L['aq'][2] - L['aq'][0])[adm]):.2f} deg")
    keep = adm
    lab = -np.ones(len(rows), int)
    lab[keep] = tracks(t[keep], L["ang"][keep], L["z"][keep], loc[keep])
    ipi, per, med = click_ipi(rows)
    rl = rows[:, IX["rl3"]]
    slant = np.sqrt(L["r"] ** 2 + (L["z"] - perm[1]) ** 2)
    rcl = rl + 20 * np.log10(np.maximum(slant, 1.0))
    srcs = [k for k in np.unique(lab[lab >= 0]) if (lab == k).sum() >= 10]
    print(f"[{label}] clicks with channel-invariant IPI: {np.isfinite(ipi).sum()}/{len(rows)}; "
          f"admitted {np.isfinite(ipi[adm]).sum()}/{adm.sum()}; tracks {len(np.unique(lab[lab >= 0]))}, sources (>=10 clicks) {len(srcs)}")
    info = {}
    for k in srcs:
        m = lab == k
        info[k] = dict(t0=t[m].min(), t1=t[m].max(), n=m.sum(), ang=np.median(L["ang"][m]), angsd=np.std(L["ang"][m]),
                       z=np.median(L["z"][m]), r=np.median(L["r"][m]), nloc=loc[m].sum(),
                       ipi=np.nanmedian(ipi[m]) if np.isfinite(ipi[m]).any() else np.nan, nipi=np.isfinite(ipi[m]).sum(),
                       ipiqr=np.subtract(*np.nanpercentile(ipi[m], [75, 25])) if np.isfinite(ipi[m]).sum() >= 4 else np.nan,
                       rl=np.median(rl[m]))
        if details:
            s = info[k]
            print(f"  source {label}-{k}: t {s['t0']:.1f}-{s['t1']:.1f} s n {s['n']} angle {s['ang']:.1f}+-{s['angsd']:.2f} "
                  f"depth {s['z']:.0f} range {s['r']:.0f} localized {s['nloc']} IPI {1000 * s['ipi']:.3f} ms (n {s['nipi']}, IQR "
                  f"{1000 * s['ipiqr']:.3f}) RL {s['rl']:.1f}")
    pairs = []
    for i, j in itertools.combinations(srcs, 2):
        ov = min(info[i]["t1"], info[j]["t1"]) - max(info[i]["t0"], info[j]["t0"])
        if ov >= 10:
            pairs.append((i, j, ov))
    print(f"[{label}] simultaneous source pairs (overlap >= 10 s): {len(pairs)}")
    rng = np.random.default_rng(7)
    for i, j, ov in pairs:
        mi, mj = (lab == i) & np.isfinite(ipi), (lab == j) & np.isfinite(ipi)
        line = (f"  pair {label}-{i}/{j} overlap {ov:.0f} s angle {info[i]['ang']:.1f} vs {info[j]['ang']:.1f} "
                f"(sd {info[i]['angsd']:.2f}/{info[j]['angsd']:.2f})")
        a_i, a_j = (lab == i), (lab == j)
        line += (f" | AUC RL {auc(rl[a_i], rl[a_j]):.3f} 1/range {auc(-slant[a_i], -slant[a_j]):.3f} "
                 f"range-corrected {auc(rcl[a_i], rcl[a_j]):.3f}")
        if mi.sum() >= 10 and mj.sum() >= 10:
            d = np.median(ipi[mi]) - np.median(ipi[mj])
            p = mannwhitney(ipi[mi], ipi[mj])
            idx = np.flatnonzero(mi | mj)
            labs = lab[idx]
            bins = (t[idx] // 10).astype(int)
            obs = abs(d)
            cnt = 0
            for _ in range(2000):
                perm_l = labs.copy()
                for b in np.unique(bins):
                    w = np.flatnonzero(bins == b)
                    perm_l[w] = rng.permutation(perm_l[w])
                x, y = ipi[idx][perm_l == i], ipi[idx][perm_l == j]
                if len(x) and len(y) and abs(np.median(x) - np.median(y)) >= obs:
                    cnt += 1
            line += (f" | IPI {1000 * np.median(ipi[mi]):.3f} vs {1000 * np.median(ipi[mj]):.3f} ms (n {mi.sum()}/{mj.sum()}) "
                     f"diff {1000 * d:+.3f} MW p {p:.2g} perm p {(cnt + 1) / 2001:.4f}")
        else:
            line += f" | IPI n {mi.sum()}/{mj.sum()} (<10)"
        print(line)
    if details:
        for k in np.flatnonzero(adm)[:0]:
            pass


# ---------------------------------------------------------------- revision R1: geometry-free identity

DUMP, PAIRS = None, []
LINK_GAP, LINK_LAG = 15.0, 0.6e-3
SAME, DIFF = 1.0e-3, 3.0e-3
SEP_MIN = 2.0e-3


def click_ipi_deep(rows):
    """R1: channel-invariant IPI from channels 3, 4 and 5 (at least two within 0.10 ms of their median)."""
    v = np.stack([rows[:, IX[f"ipi{c}"]] for c in (3, 4, 5)], 1)
    with np.errstate(all="ignore"):
        med = np.nanmedian(np.where(np.isfinite(v), v, np.nan), 1)
    agree = (np.abs(v - med[:, None]) <= IPI_AGREE).sum(1)
    return np.where(agree >= 2, med, np.nan)


RAW = (1, 4, 5)


def raw_lags(rows):
    return np.stack([rows[:, IX[f"lag{c}"]] for c in RAW], 1)  # lags relative to channel 3 (s)


def tracks_lag(t, L):
    order = np.argsort(t)
    lab = -np.ones(len(t), int)
    last = []
    for i in order:
        best, bd = -1, 1e9
        for k, (tl, ll) in enumerate(last):
            if t[i] - tl > LINK_GAP:
                continue
            d = np.abs(L[i] - ll)
            if d.max() <= LINK_LAG and np.linalg.norm(d) < bd:
                best, bd = k, np.linalg.norm(d)
        if best < 0:
            last.append((t[i], L[i]))
            lab[i] = len(last) - 1
        else:
            last[best] = (t[i], L[i])
            lab[i] = best
    return lab


def echo_suspect(ti, tj):
    """True if clicks of one track follow the other's at a near-constant delay (< 0.2 s)."""
    for a, b in ((ti, tj), (tj, ti)):
        k = np.searchsorted(a, b) - 1
        ok = k >= 0
        d = b[ok] - a[k[ok]]
        d = d[d < 0.2]
        if len(d) >= 0.5 * len(b) and len(d) >= 5 and np.subtract(*np.percentile(d, [75, 25])) < 0.002:
            return True
    return False


def report_lag(label, rows, details, seed=7, frozen_ipi=False, sep=(SEP_MIN, 1.0), min_n=10, tag="R1"):
    t = (rows[:, IX["file"]] - 1) * 60 + rows[:, IX["p"]] / FS
    L = raw_lags(rows)
    lab = tracks_lag(t, L)
    ipi = click_ipi(rows)[0] if frozen_ipi else click_ipi_deep(rows)
    rl = rows[:, IX["rl3"]]
    srcs = [k for k in np.unique(lab) if (lab == k).sum() >= 10]
    insrc = np.isin(lab, srcs)
    print(f"[{label}] {tag} lag-vector tracks {len(np.unique(lab))}, sources (>=10 clicks) {len(srcs)} holding {insrc.sum()}/{len(rows)} clicks; "
          f"channel-invariant IPI on {np.isfinite(ipi[insrc]).sum()} of them")
    info = {}
    for k in srcs:
        m = lab == k
        info[k] = dict(t0=t[m].min(), t1=t[m].max(), n=int(m.sum()), lag=np.median(L[m], 0), sd=L[m].std(0),
                       ipi=np.nanmedian(ipi[m]) if np.isfinite(ipi[m]).any() else np.nan, nipi=int(np.isfinite(ipi[m]).sum()),
                       ipiqr=np.subtract(*np.nanpercentile(ipi[m], [75, 25])) if np.isfinite(ipi[m]).sum() >= 4 else np.nan,
                       rl=np.median(rl[m]), times=np.sort(t[m]))
        if details:
            s = info[k]
            print(f"  source {label}-{k}: t {s['t0']:.1f}-{s['t1']:.1f} s n {s['n']} lags ch{'/'.join(str(c) for c in RAW)} "
                  f"{'/'.join(f'{1000 * v:.2f}' for v in s['lag'])} ms (sd {1000 * s['sd'].max():.2f}) "
                  f"IPI {1000 * s['ipi']:.3f} (n {s['nipi']}, IQR {1000 * s['ipiqr']:.3f}) RL {s['rl']:.1f}")
    # collinearity: two sources with the same lags on two channels must agree on the third for any straight array
    viol = {0: 0, 1: 0, 2: 0}
    worst = None
    for i, j in (itertools.combinations(srcs, 2) if L.shape[1] == 3 else []):
        d = np.abs(info[i]["lag"] - info[j]["lag"])
        for c in range(3):
            o = [x for x in range(3) if x != c]
            if (d[o] <= SAME).all() and d[c] >= DIFF:
                viol[c] += 1
                if worst is None or d[c] > worst[0]:
                    worst = (d[c], c, i, j)
    print(f"[{label}] source pairs equal (<=1 ms) on two channels but >=3 ms apart on the third: "
          f"ch1 {viol[0]}, ch4 {viol[1]}, ch5 {viol[2]}")
    if worst:
        d, c, i, j = worst
        print(f"   largest: ch{(1, 4, 5)[c]} differs by {1000 * d:.2f} ms between sources {i} (t {info[i]['t0']:.1f}-{info[i]['t1']:.1f}) "
              f"and {j} (t {info[j]['t0']:.1f}-{info[j]['t1']:.1f})")
    pairs = []
    for i, j in itertools.combinations(srcs, 2):
        ov = min(info[i]["t1"], info[j]["t1"]) - max(info[i]["t0"], info[j]["t0"])
        if ov >= 10:
            if sep[0] <= np.abs(info[i]["lag"] - info[j]["lag"]).max() < sep[1]:
                pairs.append((i, j, ov, echo_suspect(info[i]["times"], info[j]["times"])))
    print(f"[{label}] {tag} simultaneous source pairs (overlap >= 10 s, lag separation {1000 * sep[0]:.1f}-{1000 * sep[1]:.0f} ms): "
          f"{len(pairs)}, echo-suspect {sum(p[3] for p in pairs)}")
    rng = np.random.default_rng(seed)
    if DUMP is not None and (tag.startswith("EXPLORATORY close") or tag == "R2 close"):
        for i, j, ov, echo in pairs:
            PAIRS.append((f"{label}-{i}", f"{label}-{j}", ov, echo, "close"))
    if DUMP is not None and tag in ("R1", "R2") and not frozen_ipi:
        for k in np.flatnonzero(np.isin(lab, srcs)):
            DUMP.append(dict(source=f"{label}-{lab[k]}", file=int(rows[k, IX["file"]]), p=int(rows[k, IX["p"]]), t=f"{t[k]:.4f}",
                             lag1=f"{rows[k, IX['lag1']]:.7f}", lag4=f"{rows[k, IX['lag4']]:.7f}", lag5=f"{rows[k, IX['lag5']]:.7f}",
                             ipi="" if not np.isfinite(ipi[k]) else f"{ipi[k]:.7f}", rl3=f"{rl[k]:.2f}"))
        for i, j, ov, echo in pairs:
            PAIRS.append((f"{label}-{i}", f"{label}-{j}", ov, echo, "primary"))
    out = []
    for i, j, ov, echo in pairs:
        a_i, a_j = lab == i, lab == j
        mi, mj = a_i & np.isfinite(ipi), a_j & np.isfinite(ipi)
        sep = np.abs(info[i]["lag"] - info[j]["lag"]).max()
        line = f"  pair {label}-{i}/{j} overlap {ov:.0f} s lag separation {1000 * sep:.2f} ms echo {int(echo)} | AUC RL {auc(rl[a_i], rl[a_j]):.3f}"
        res = dict(i=i, j=j, echo=echo, sep=sep, n=(int(mi.sum()), int(mj.sum())))
        if mi.sum() >= min_n and mj.sum() >= min_n:
            d = np.median(ipi[mi]) - np.median(ipi[mj])
            p = mannwhitney(ipi[mi], ipi[mj])
            idx = np.flatnonzero(mi | mj)
            labs, bins, x_ipi = lab[idx], (t[idx] // 10).astype(int), ipi[idx]
            cnt = 0
            for _ in range(2000):
                pl = labs.copy()
                for b in np.unique(bins):
                    w = np.flatnonzero(bins == b)
                    pl[w] = rng.permutation(pl[w])
                x, y = x_ipi[pl == i], x_ipi[pl == j]
                if len(x) and len(y) and abs(np.median(x) - np.median(y)) >= abs(d):
                    cnt += 1
            pp = (cnt + 1) / 2001
            iqr = max(info[i]["ipiqr"], info[j]["ipiqr"])
            res.update(d=d, p=p, pp=pp, iqr=iqr, auc_ipi=auc(ipi[mi], ipi[mj]))
            line += (f" AUC IPI {res['auc_ipi']:.3f} | IPI {1000 * np.median(ipi[mi]):.3f} vs {1000 * np.median(ipi[mj]):.3f} ms "
                     f"(n {mi.sum()}/{mj.sum()}, IQR max {1000 * iqr:.3f}) diff {1000 * d:+.3f} MW p {p:.2g} perm p {pp:.4f}")
        else:
            line += f" | IPI n {mi.sum()}/{mj.sum()} (<{min_n})"
        out.append(res)
        print(line)
    elig = [r for r in out if "d" in r and not r["echo"]]
    sup = [r for r in elig if abs(r["d"]) >= 0.15e-3 and r["p"] < 0.01 and r["pp"] < 0.05 and r["iqr"] <= 0.15e-3]
    neg = elig and all(abs(r["d"]) < 0.10e-3 for r in elig)
    verdict = "supported" if sup else ("not separated" if neg else ("no eligible pair" if not elig else "inconclusive"))
    print(f"[{label}] {tag} IPI-follows-position: eligible pairs {len(elig)}, meeting support rule {len(sup)} -> {verdict}")
    return lab, info, out


if __name__ == "__main__":
    main()
