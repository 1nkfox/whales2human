#!/usr/bin/env python3
"""Independent zero-shared-code companion verifier and sensitivity suite for S09 100 kHz wideband attribution.

Verifies `experiments/s09-wideband-hear.json` against the frozen protocol in
`experiments/s09-wideband-hear-plan.md` (commit 304c3147b) using independent implementations:
  - Damped Newton-Raphson / IRLS L2 logistic solver (instead of L-BFGS-B),
  - QR-decomposition orthogonal [1, f, f^2] absorption projection (instead of pinv),
  - Time-domain cross-correlation for tetrahedral TDOA (instead of FFT correlation),
  - Explicit FFT analytic signal + zero-padded FFT autocorrelation for IPI (instead of scipy.signal.hilbert / np.correlate),
  - Analytic-gradient bounded L-BFGS-B for 4-buoy 3D hyperbolic multilateration (instead of least_squares TRF),
  - `scipy.stats.rankdata` ROC-AUC and meet-in-the-middle `itertools.product` exact 2^N sign-flip test.

Also runs true leave-one-date-out deletion ranges and all 8 pre-planned sensitivities (Section 3 of plan),
including the shifted-buoy +5.0 s negative control for 4-buoy 3D multilateration.

Zero imports from `s09_wideband_hear.py` or `s09_wideband_fetch.py`.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import hashlib
import itertools
import json
import math
import pathlib
import time

import numpy as np
from scipy.optimize import minimize
from scipy.signal import find_peaks, iirfilter, sosfiltfilt
from scipy.stats import rankdata, spearmanr, t as student_t

FS = 100000
C_SND = 1474.5
SEED = 42
MIN_PAIRS = 50
PRECAP = 6000
MAX_PAIRS = 4000
REG = 1.0
PARITY_TOL = 1e-4

NON_T1030_DATES = {"2023-12-01", "2023-12-03", "2023-12-14", "2023-12-22", "2024-01-05"}
ADJACENT_DROP_DATES = {"2023-12-19", "2024-01-05"}

NFFT = 1024
FREQS = np.fft.rfftfreq(NFFT, d=1.0 / FS)
E16 = np.linspace(2000.0, 7500.0, 11)
EWB = np.linspace(2000.0, 42000.0, 17)
FC_KHZ = 0.5 * (EWB[:-1] + EWB[1:]) / 1000.0
Q_ABS, _ = np.linalg.qr(np.column_stack([np.ones_like(FC_KHZ), FC_KHZ, FC_KHZ ** 2]))
B16 = [(FREQS >= E16[k]) & (FREQS < E16[k + 1]) for k in range(10)]
BWB = [(FREQS >= EWB[k]) & (FREQS < EWB[k + 1]) for k in range(16)]
M_C16 = (FREQS >= 2000.0) & (FREQS <= 7500.0)
M_CWB = (FREQS >= 2000.0) & (FREQS <= 42000.0)
M_LF = (FREQS >= 2000.0) & (FREQS < 16000.0)
M_HF = (FREQS >= 20000.0) & (FREQS < 42000.0)
HANN = 0.5 - 0.5 * np.cos(2.0 * math.pi * np.arange(300, dtype=np.float64) / 299.0)

# Analytic signal FFT multiplier for length 2000
L_IPI = 2000
H_ANALYTIC = np.zeros(L_IPI, dtype=np.float64)
H_ANALYTIC[0] = 1.0
H_ANALYTIC[1 : L_IPI // 2] = 2.0
H_ANALYTIC[L_IPI // 2] = 1.0

COLS = {
    "M_AMP16": [0, 1],
    "M_SPEC16": [2, 3, 4],
    "M_SPEC_WB": [5, 6, 7],
    "M_SLOPE_WB": [8, 9],
    "M_RESID_WB": [10, 11],
    "M_IPI_WB": [12, 13],
}


def digest_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for blk in iter(lambda: fh.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def verify_manifest(root: pathlib.Path, sha_path: pathlib.Path) -> int:
    cnt = 0
    for raw in sha_path.read_text().splitlines():
        raw = raw.strip()
        if not raw:
            continue
        eh, rel = raw.split(None, 1)
        fp = root / rel.strip()
        if not fp.exists():
            raise FileNotFoundError(f"Missing pinned slice: {fp}")
        got = digest_file(fp)
        if got != eh.strip():
            raise RuntimeError(f"SHA-256 mismatch on {rel}: {got} != {eh}")
        cnt += 1
    return cnt


def auc_rankdata(y: np.ndarray, s: np.ndarray) -> float:
    yi = np.asarray(y, dtype=np.int64)
    sf = np.asarray(s, dtype=np.float64)
    n1 = int(np.sum(yi == 1))
    n0 = int(np.sum(yi == 0))
    if n1 == 0 or n0 == 0:
        return 0.5
    rk = rankdata(sf, method="average")
    return float((float(np.sum(rk[yi == 1])) - 0.5 * n1 * (n1 + 1)) / (n1 * n0))


def exact_signflip_mitm(vals: list[float]) -> tuple[float, str]:
    """Exact 2^N two-sided sign-flip p-value via meet-in-the-middle itertools.product."""
    arr = [float(v) for v in vals]
    n = len(arr)
    if n == 0 or n > 20:
        raise ValueError(f"Unsupported n={n}")
    obs_sum = abs(sum(arr))
    tol = obs_sum - 1e-12 * n
    mid = n // 2
    left = arr[:mid]
    right = arr[mid:]
    s_left = np.array(
        [sum(sg * v for sg, v in zip(bits, left)) for bits in itertools.product((-1.0, 1.0), repeat=len(left))],
        dtype=np.float64,
    )
    s_right = np.array(
        [sum(sg * v for sg, v in zip(bits, right)) for bits in itertools.product((-1.0, 1.0), repeat=len(right))],
        dtype=np.float64,
    )
    ge = 0
    for sl in s_left:
        ge += int(np.sum(np.abs(sl + s_right) >= tol))
    return float(ge / (1 << n)), f"exact_2^{n}"


def t_ci95(vals: list[float]) -> list[float]:
    a = np.asarray(vals, dtype=np.float64)
    n = len(a)
    m = float(np.mean(a))
    se = float(np.std(a, ddof=1) / math.sqrt(n))
    hw = float(student_t.ppf(0.975, n - 1)) * se
    return [m - hw, m + hw]


def sigmoid_stable(z: np.ndarray) -> np.ndarray:
    out = np.empty_like(z, dtype=np.float64)
    pos = z >= 0
    out[pos] = 1.0 / (1.0 + np.exp(-z[pos]))
    ez = np.exp(z[~pos])
    out[~pos] = ez / (1.0 + ez)
    return out


def fit_newton_irls(X: np.ndarray, y: np.ndarray, reg: float = REG) -> dict:
    """Strictly convex L2 logistic regression via damped Newton-Raphson / IRLS."""
    mu = np.mean(X, axis=0)
    sd = np.std(X, axis=0)
    sd = np.where(sd > 1e-9, sd, 1.0)
    Xs = (X - mu) / sd
    n, d = Xs.shape
    Xa = np.column_stack([Xs, np.ones(n, dtype=np.float64)])
    n1 = int(np.sum(y == 1))
    n0 = int(np.sum(y == 0))
    sw = np.where(y == 1, 0.5 / max(1, n1), 0.5 / max(1, n0)) * n
    reg_vec = np.r_[np.full(d, reg, dtype=np.float64), 1e-6]

    def loss_fn(w: np.ndarray) -> float:
        z = Xa @ w
        return float(np.sum(sw * (np.logaddexp(0.0, z) - y * z)) + 0.5 * np.sum(reg_vec * (w ** 2)))

    w = np.zeros(d + 1, dtype=np.float64)
    cur_loss = loss_fn(w)
    converged = False
    for _ in range(100):
        z = Xa @ w
        p = sigmoid_stable(z)
        g = Xa.T @ (sw * (p - y)) + reg_vec * w
        if float(np.max(np.abs(g))) / n < 1e-9:
            converged = True
            break
        wt = np.maximum(sw * p * (1.0 - p), 1e-12)
        H = (Xa.T * wt[None, :]) @ Xa + np.diag(reg_vec)
        step = np.linalg.solve(H, g)
        # Armijo backtracking line search
        slope = float(np.dot(g, step))
        alpha = 1.0
        while alpha > 1e-10:
            wn = w - alpha * step
            ln = loss_fn(wn)
            if ln <= cur_loss - 1e-4 * alpha * slope + 1e-12 * abs(cur_loss):
                w = wn
                cur_loss = ln
                break
            alpha *= 0.5
        else:
            raise RuntimeError("Newton-IRLS line search failed")
    if not converged:
        raise RuntimeError("Newton-IRLS failed to converge in 100 iterations")
    return dict(w=w[:-1], b=float(w[-1]), mu=mu, sd=sd)


def pred_newton(X: np.ndarray, mod: dict) -> np.ndarray:
    return sigmoid_stable(((X - mod["mu"]) / mod["sd"]) @ mod["w"] + mod["b"])


def cosine_distance(a: np.ndarray, b: np.ndarray) -> float:
    na = math.sqrt(float(np.dot(a, a)))
    nb = math.sqrt(float(np.dot(b, b)))
    if na < 1e-12 or nb < 1e-12:
        return 1.0
    c = float(np.dot(a, b)) / (na * nb)
    return 1.0 - max(-1.0, min(1.0, c))


def click_features_indep(c: int, x_raw: np.ndarray, x_16: np.ndarray, x_wb: np.ndarray) -> dict:
    w16 = x_16[c - 150 : c + 150].astype(np.float64)
    pk16 = 20.0 * math.log10(float(np.max(np.abs(w16))) + 1e-12)
    rms16 = 20.0 * math.log10(math.sqrt(float(np.mean(w16 * w16))) + 1e-12)

    wr = x_raw[c - 150 : c + 150].astype(np.float64) * HANN
    spec = np.fft.rfft(wr, n=NFFT)
    P = (spec.real ** 2 + spec.imag ** 2) + 1e-20

    sp16 = np.array([10.0 * math.log10(float(np.mean(P[m])) + 1e-20) for m in B16], dtype=np.float64)
    sp16_zm = sp16 - float(np.mean(sp16))
    cent16 = float(np.sum(FREQS[M_C16] * P[M_C16]) / (np.sum(P[M_C16]) + 1e-20)) / 1000.0

    spwb = np.array([10.0 * math.log10(float(np.mean(P[m])) + 1e-20) for m in BWB], dtype=np.float64)
    spwb_zm = spwb - float(np.mean(spwb))
    centwb = float(np.sum(FREQS[M_CWB] * P[M_CWB]) / (np.sum(P[M_CWB]) + 1e-20)) / 1000.0

    # QR orthogonal projection onto [1, f, f^2]
    sp_smooth = Q_ABS @ (Q_ABS.T @ spwb_zm)
    sp_resid = spwb_zm - sp_smooth
    hf_tilt = float(np.mean(spwb[8:]) - np.mean(spwb[:4]))
    sw_lf_hf = 10.0 * math.log10((float(np.mean(P[M_LF])) + 1e-20) / (float(np.mean(P[M_HF])) + 1e-20))

    # Independent analytic signal + FFT autocorrelation for IPI
    seg = x_wb[c - 200 : c + 1800].astype(np.float64)
    analytic = np.fft.ifft(np.fft.fft(seg) * H_ANALYTIC)
    env = np.abs(analytic)
    env = env - float(np.mean(env))
    ef = np.fft.rfft(env, n=4096)
    ac = np.fft.irfft(ef.real ** 2 + ef.imag ** 2, n=4096)[:L_IPI]
    ac = ac / (float(ac[0]) + 1e-12)
    ipi_2_9 = (200 + int(np.argmax(ac[200:900]))) / FS * 1000.0
    ipi_bull = (450 + int(np.argmax(ac[450:900]))) / FS * 1000.0

    return dict(
        pk16=pk16,
        rms16=rms16,
        sp16=sp16_zm,
        cent16=cent16,
        spwb=spwb_zm,
        centwb=centwb,
        sp_smooth=sp_smooth,
        sp_resid=sp_resid,
        hf_tilt=hf_tilt,
        sw_lf_hf=sw_lf_hf,
        ipi_2_9=ipi_2_9,
        ipi_bull=ipi_bull,
    )


def pair_vec(a: dict, b: dict) -> np.ndarray:
    return np.array(
        [
            abs(a["pk16"] - b["pk16"]),
            abs(a["rms16"] - b["rms16"]),
            float(np.linalg.norm(a["sp16"] - b["sp16"])),
            cosine_distance(a["sp16"], b["sp16"]),
            abs(a["cent16"] - b["cent16"]),
            float(np.linalg.norm(a["spwb"] - b["spwb"])),
            cosine_distance(a["spwb"], b["spwb"]),
            abs(a["centwb"] - b["centwb"]),
            float(np.linalg.norm(a["sp_smooth"] - b["sp_smooth"])),
            abs(a["hf_tilt"] - b["hf_tilt"]),
            float(np.linalg.norm(a["sp_resid"] - b["sp_resid"])),
            cosine_distance(a["sp_resid"], b["sp_resid"]),
            abs(a["ipi_2_9"] - b["ipi_2_9"]),
            abs(a["ipi_bull"] - b["ipi_bull"]),
        ],
        dtype=np.float64,
    )


def solve_3d_hyperbolic_lbfgs(p_ref: np.ndarray, p_obs: dict[str, np.ndarray], tdoas: dict[str, float]) -> tuple[np.ndarray, float]:
    """Independent 3D hyperbolic solver using bounded L-BFGS-B with analytic gradient."""
    obs = list(tdoas.keys())
    P_o = np.stack([p_obs[b] for b in obs], axis=0)
    dt_v = np.array([tdoas[b] for b in obs], dtype=np.float64)
    bounds = [
        (float(p_ref[0] - 8000.0), float(p_ref[0] + 8000.0)),
        (float(p_ref[1] - 8000.0), float(p_ref[1] + 8000.0)),
        (-450.0, -5.0),
    ]

    def obj_grad(X: np.ndarray):
        d0 = X - p_ref
        r0 = math.sqrt(float(np.dot(d0, d0)) + 1e-18)
        do = X[None, :] - P_o
        ro = np.sqrt(np.sum(do * do, axis=1) + 1e-18)
        res = (ro - r0) / C_SND - dt_v
        cost = 0.5 * float(np.sum(res * res))
        # d res_b / d X = (do_b / ro_b - d0 / r0) / C_SND
        jac = (do / ro[:, None] - d0[None, :] / r0) / C_SND
        grad = res @ jac
        return cost, grad

    best_x = None
    best_cost = float("inf")
    for ang in np.linspace(0.0, 2.0 * math.pi, 12, endpoint=False):
        for r0 in (300.0, 1000.0, 2500.0):
            x0 = np.array([p_ref[0] + r0 * math.cos(ang), p_ref[1] + r0 * math.sin(ang), -100.0], dtype=np.float64)
            sol = minimize(obj_grad, x0, jac=True, method="L-BFGS-B", bounds=bounds, options={"ftol": 1e-15, "gtol": 1e-12})
            if sol.fun < best_cost:
                best_cost = float(sol.fun)
                best_x = sol.x.copy()
    assert best_x is not None
    rms_ms = math.sqrt(2.0 * best_cost / len(obs)) * 1000.0
    return best_x, rms_ms


def detect_single_ch(x_raw: np.ndarray, sos_det, sos_16, sos_wb) -> list[dict]:
    xd = sosfiltfilt(sos_det, x_raw)
    x16 = sosfiltfilt(sos_16, x_raw)
    xwb = sosfiltfilt(sos_wb, x_raw)
    step = 50
    nb = len(xd) // step
    rms = np.sqrt(np.mean(xd[: nb * step].reshape(nb, step) ** 2, axis=1) + 1e-20)
    snr = 20.0 * np.log10((rms + 1e-12) / (float(np.median(rms)) + 1e-12))
    pks, _ = find_peaks(snr, height=13.0, distance=30)
    out = []
    nlen = len(x_raw)
    for pk in pks:
        c0 = int(pk * step)
        if c0 < 1500 or c0 + 3000 >= nlen:
            continue
        c = c0 + int(np.argmax(np.abs(xd[c0 - 250 : c0 + 250]))) - 250
        if c < 1500 or c + 3000 >= nlen:
            continue
        f = click_features_indep(c, x_raw, x16, xwb)
        f["t"] = c / FS
        f["c"] = c
        out.append(f)
    return out


def match_partners_and_3d(
    sw_clicks: list[dict],
    track_meta: dict[int, dict],
    ref_b: str,
    others: list[str],
    other_clicks: dict[str, list[dict]],
    bpos_fn,
    shift_s: float = 0.0,
) -> tuple[dict[str, list[tuple[int, dict]]], dict[int, float]]:
    partner_matches: dict[str, list[tuple[int, dict]]] = {ob: [] for ob in others}
    track_tdoas: dict[int, dict[str, float]] = defaultdict(dict)
    sw_by_w: dict[int, list[int]] = defaultdict(list)
    for idx_s, cl in enumerate(sw_clicks):
        sw_by_w[cl["whale"]].append(idx_s)

    other_ts_sorted: dict[str, tuple[np.ndarray, list[dict]]] = {}
    for ob in others:
        if shift_s == 0.0:
            clist = other_clicks[ob]
            ts_o = np.array([x["t"] for x in clist], dtype=np.float64)
        else:
            # Circularly shift partner click timestamps by +shift_s mod 240.0 s
            shifted = sorted(((x["t"] + shift_s) % 240.0, x) for x in other_clicks[ob])
            ts_o = np.array([z[0] for z in shifted], dtype=np.float64)
            clist = [z[1] for z in shifted]
        other_ts_sorted[ob] = (ts_o, clist)

    for w_id, idxs in sw_by_w.items():
        t_mid = track_meta[w_id]["t_mid"]
        p_ref = bpos_fn(ref_b, t_mid)
        for ob in others:
            p_ob = bpos_fn(ob, t_mid)
            t_o, clist = other_ts_sorted[ob]
            if p_ref is None or p_ob is None or len(t_o) == 0:
                continue
            max_d = float(np.linalg.norm(p_ob - p_ref)) / C_SND + 0.005
            diffs = []
            for idx_s in idxs:
                tr = sw_clicks[idx_s]["t"]
                lo = int(np.searchsorted(t_o, tr - max_d))
                hi = int(np.searchsorted(t_o, tr + max_d))
                for j in range(lo, hi):
                    diffs.append(float(t_o[j] - tr))
            if len(diffs) < 8:
                continue
            bins = np.arange(-max_d, max_d + 0.004, 0.004)
            if len(bins) < 2:
                continue
            hist, eh = np.histogram(diffs, bins=bins)
            bi = int(np.argmax(hist))
            mode_dt = 0.5 * (float(eh[bi]) + float(eh[bi + 1]))
            inliers = [d for d in diffs if abs(d - mode_dt) <= 0.008]
            if len(inliers) < 8:
                continue
            med_dt = float(np.median(inliers))
            track_tdoas[w_id][ob] = med_dt
            for idx_s in idxs:
                tr = sw_clicks[idx_s]["t"]
                lo = int(np.searchsorted(t_o, tr + med_dt - 0.008))
                hi = int(np.searchsorted(t_o, tr + med_dt + 0.008))
                if hi > lo:
                    best_j = min(range(lo, hi), key=lambda j: abs((float(t_o[j]) - tr) - med_dt))
                    partner_matches[ob].append((idx_s, clist[best_j]))

    track_range: dict[int, float] = {}
    if len(others) == 3:
        for w_id, tdoas in track_tdoas.items():
            if len(tdoas) != 3:
                continue
            t_mid = track_meta[w_id]["t_mid"]
            p_ref = bpos_fn(ref_b, t_mid)
            p_obs = {ob: bpos_fn(ob, t_mid) for ob in others}
            if p_ref is None or any(p is None for p in p_obs.values()):
                continue
            x_sol, rms_ms = solve_3d_hyperbolic_lbfgs(p_ref, p_obs, tdoas)
            r_ref = float(np.linalg.norm(x_sol - p_ref))
            if rms_ms <= 3.0 and r_ref <= 6000.0:
                track_range[w_id] = r_ref
    return partner_matches, track_range


def process_date_indep(d_dir: pathlib.Path, sos_det, sos_16, sos_wb) -> dict:
    meta = json.loads((d_dir / "meta.json").read_text())
    dt = meta["date"]
    ref_b = meta["ref_buoy"]
    others = meta["other_buoys"]
    arr4 = np.load(d_dir / f"Rec-{ref_b}_4ch.npy", mmap_mode="r")
    x0_raw = np.array(arr4[0], dtype=np.float32)
    bp = np.stack([sosfiltfilt(sos_det, np.array(arr4[c], dtype=np.float32)) for c in range(4)], axis=0)
    x0_16 = sosfiltfilt(sos_16, x0_raw)
    x0_wb = sosfiltfilt(sos_wb, x0_raw)

    step = 50
    nb = len(x0_raw) // step
    rms = np.sqrt(np.mean(bp[0, : nb * step].reshape(nb, step) ** 2, axis=1) + 1e-20)
    snr = 20.0 * np.log10((rms + 1e-12) / (float(np.median(rms)) + 1e-12))
    pks, _ = find_peaks(snr, height=13.0, distance=30)

    nlen = len(x0_raw)
    coh = []
    for pk in pks:
        c0 = int(pk * step)
        if c0 < 1500 or c0 + 3000 >= nlen:
            continue
        c = c0 + int(np.argmax(np.abs(bp[0, c0 - 250 : c0 + 250]))) - 250
        if c < 1500 or c + 3000 >= nlen:
            continue
        W = bp[:, c - 250 : c + 250].astype(np.float64)
        n0 = float(np.dot(W[0], W[0]))
        taus = []
        min_r = 1.0
        # Direct time-domain cross-correlation over lags [-45, +45] (independent of FFT)
        for ch in (1, 2, 3):
            xc_full = np.correlate(W[0], W[ch], mode="full")
            xc = xc_full[499 - 45 : 499 + 46]
            r = xc / (math.sqrt(n0 * float(np.dot(W[ch], W[ch]))) + 1e-12)
            bi = int(np.argmax(r))
            min_r = min(min_r, float(r[bi]))
            d_sub = (
                0.5 * (r[bi - 1] - r[bi + 1]) / (r[bi - 1] - 2.0 * r[bi] + r[bi + 1] + 1e-12)
                if 0 < bi < len(r) - 1
                else 0.0
            )
            taus.append((bi - 45 + d_sub) / FS * 1000.0)
        if min_r < 0.55:
            continue
        f = click_features_indep(c, x0_raw, x0_16, x0_wb)
        f["t"] = c / FS
        f["c"] = c
        f["tau"] = np.array(taus, dtype=np.float64)
        coh.append(f)

    tracks = []
    for idx, cl in enumerate(coh):
        best, bd = -1, 0.040
        for ti, trk in enumerate(tracks):
            if 0.0 < cl["t"] - trk["t"] <= 10.0:
                dist = float(np.linalg.norm(cl["tau"] - trk["tau"]))
                if dist < bd:
                    bd, best = dist, ti
        if best >= 0:
            tracks[best]["idxs"].append(idx)
            tracks[best]["t"] = cl["t"]
            tracks[best]["tau"] = 0.85 * tracks[best]["tau"] + 0.15 * cl["tau"]
        else:
            tracks.append({"idxs": [idx], "t": cl["t"], "tau": cl["tau"].copy()})

    sw_clicks = []
    spans: dict[int, tuple[float, float]] = {}
    track_meta: dict[int, dict] = {}
    wid = 0
    for trk in tracks:
        if len(trk["idxs"]) < 20:
            continue
        cw = [coh[i] for i in trk["idxs"]]
        tw = np.array([c["t"] for c in cw], dtype=np.float64)
        icis = np.diff(tw)
        med_ici = float(np.median(icis))
        reg_frac = float(np.mean((icis >= 0.20) & (icis <= 2.50)))
        med_lf_hf = float(np.median([c["sw_lf_hf"] for c in cw]))
        if not (0.25 <= med_ici <= 2.00 and reg_frac >= 0.50 and med_lf_hf >= 6.0):
            continue
        spans[wid] = (float(tw[0]), float(tw[-1]))
        track_meta[wid] = dict(
            n_clicks=len(cw),
            med_hf_tilt=float(np.median([c["hf_tilt"] for c in cw])),
            med_pk16=float(np.median([c["pk16"] for c in cw])),
            t_mid=float(np.median(tw)),
        )
        for c in cw:
            c["whale"] = wid
            sw_clicks.append(c)
        wid += 1
    sw_clicks.sort(key=lambda z: z["t"])

    trk_npz = np.load(d_dir / "tracks.npz")

    def bpos(b: str, t_s: float) -> np.ndarray | None:
        if f"Rec-{b}_x" not in trk_npz:
            return None
        ax = trk_npz[f"Rec-{b}_x"]
        ix = int(np.clip(round(t_s), 0, len(ax) - 1))
        p = np.array([ax[ix], trk_npz[f"Rec-{b}_y"][ix], trk_npz[f"Rec-{b}_z"][ix]], dtype=np.float64)
        return p if np.isfinite(p).all() else None

    other_clicks = {}
    for ob in others:
        xo = np.load(d_dir / f"Rec-{ob}_top.npy", mmap_mode="r")
        other_clicks[ob] = detect_single_ch(np.array(xo, dtype=np.float32), sos_det, sos_16, sos_wb)

    partner_matches, track_range = match_partners_and_3d(sw_clicks, track_meta, ref_b, others, other_clicks, bpos, shift_s=0.0)
    _, decoy_range = match_partners_and_3d(sw_clicks, track_meta, ref_b, others, other_clicks, bpos, shift_s=5.0)

    return dict(
        date=dt,
        ref_buoy=ref_b,
        other_buoys=others,
        buoys=meta["buoys"],
        n_sw_tracks=wid,
        sw_clicks=sw_clicks,
        spans=spans,
        track_meta=track_meta,
        track_range_m=track_range,
        decoy_range_m=decoy_range,
        partner_matches=partner_matches,
    )


def build_regime_indep(
    records: dict[str, dict],
    dmin: float,
    dmax: float,
    bw: float,
    match_dt: bool = True,
    strict_both_endpoints: bool = False,
    per_date_seed: bool = False,
) -> dict[str, dict]:
    shared_rng = np.random.default_rng(SEED)
    dd = {}
    for dt, rec in sorted(records.items()):
        rng = (
            np.random.default_rng(SEED + int(hashlib.sha256(dt.encode()).hexdigest()[:8], 16))
            if per_date_seed
            else shared_rng
        )
        cs = rec["sw_clicks"]
        spans = rec["spans"]
        if rec["n_sw_tracks"] < 2 or len(cs) < 30:
            continue
        n = len(cs)
        ts = np.array([c["t"] for c in cs], dtype=np.float64)
        ws = np.array([c["whale"] for c in cs], dtype=np.int64)
        taus = np.stack([c["tau"] for c in cs], axis=0)
        ov = np.zeros(n, dtype=bool)
        for i in range(n):
            lo = int(np.searchsorted(ts, ts[i] - 10.0, "left"))
            hi = int(np.searchsorted(ts, ts[i] + 10.0, "right"))
            for j in range(lo, hi):
                if ws[j] != ws[i] and float(np.linalg.norm(taus[i] - taus[j])) >= 0.080:
                    ov[i] = True
                    break
        # Precompute per-whale sorted click timestamps for strict_both_endpoints check
        w_ts: dict[int, np.ndarray] = {}
        if strict_both_endpoints:
            for w in np.unique(ws):
                w_ts[int(w)] = ts[ws == w]

        def whale_near(w: int, t_q: float) -> bool:
            tw = w_ts[w]
            ix = int(np.searchsorted(tw, t_q))
            return (ix < len(tw) and abs(tw[ix] - t_q) <= 10.0) or (ix > 0 and abs(tw[ix - 1] - t_q) <= 10.0)

        pi, ni = [], []
        for i in np.where(ov)[0]:
            lo = int(np.searchsorted(ts, ts[i] + dmin, "left"))
            hi = int(np.searchsorted(ts, ts[i] + dmax, "right"))
            for j in range(lo, hi):
                if not ov[j]:
                    continue
                if ws[j] == ws[i]:
                    pi.append((i, j))
                elif float(np.linalg.norm(taus[i] - taus[j])) >= 0.080:
                    sa, sb = spans[int(ws[i])], spans[int(ws[j])]
                    if min(sa[1], sb[1]) >= max(sa[0], sb[0]):
                        if strict_both_endpoints:
                            if not (whale_near(int(ws[j]), float(ts[i])) and whale_near(int(ws[i]), float(ts[j]))):
                                continue
                        ni.append((i, j))
        if len(pi) < MIN_PAIRS or len(ni) < MIN_PAIRS:
            continue
        if len(pi) > PRECAP:
            pi = [pi[k] for k in rng.choice(len(pi), PRECAP, replace=False)]
        if len(ni) > PRECAP:
            ni = [ni[k] for k in rng.choice(len(ni), PRECAP, replace=False)]

        if match_dt:
            pb: dict[int, list[int]] = defaultdict(list)
            nb_d: dict[int, list[int]] = defaultdict(list)
            for k, (i, j) in enumerate(pi):
                pb[int((ts[j] - ts[i]) // bw)].append(k)
            for k, (i, j) in enumerate(ni):
                nb_d[int((ts[j] - ts[i]) // bw)].append(k)
            mpi, mni = [], []
            for bk in sorted(set(pb) & set(nb_d)):
                cnt = min(len(pb[bk]), len(nb_d[bk]))
                mpi.extend(rng.choice(pb[bk], cnt, replace=False).tolist())
                mni.extend(rng.choice(nb_d[bk], cnt, replace=False).tolist())
            if len(mpi) < MIN_PAIRS:
                continue
            if len(mpi) > MAX_PAIRS:
                sel = rng.choice(len(mpi), MAX_PAIRS, replace=False)
                mpi = [mpi[k] for k in sel]
                mni = [mni[k] for k in sel]
            sel_p = [pi[k] for k in mpi]
            sel_n = [ni[k] for k in mni]
        else:
            sel_p = pi[:MAX_PAIRS] if len(pi) <= MAX_PAIRS else [pi[k] for k in rng.choice(len(pi), MAX_PAIRS, replace=False)]
            sel_n = ni[:MAX_PAIRS] if len(ni) <= MAX_PAIRS else [ni[k] for k in rng.choice(len(ni), MAX_PAIRS, replace=False)]

        pairs = sel_p + sel_n
        X = np.vstack([pair_vec(cs[i], cs[j]) for i, j in pairs])
        y = np.array([1] * len(sel_p) + [0] * len(sel_n), dtype=np.int64)
        dt_arr = np.array([ts[j] - ts[i] for i, j in pairs], dtype=np.float64)
        wh_pairs = [(int(ws[i]), int(ws[j])) for i, j in pairs]
        dd[dt] = dict(X=X, y=y, dt=dt_arr, wh_pairs=wh_pairs, n1=len(sel_p), n0=len(sel_n))
    return dd


def run_lodo_irls(dd: dict[str, dict], cols: list[int], dates: list[str]) -> tuple[dict[str, dict], dict[str, dict], dict[str, np.ndarray]]:
    per_date, mods, probs = {}, {}, {}
    for te in dates:
        tr = [d for d in dates if d != te]
        Xtr = np.vstack([dd[d]["X"][:, cols] for d in tr])
        ytr = np.concatenate([dd[d]["y"] for d in tr])
        mod = fit_newton_irls(Xtr, ytr)
        p = pred_newton(dd[te]["X"][:, cols], mod)
        y = dd[te]["y"]
        ber = 0.5 * (float(np.mean(p[y == 1] < 0.5)) + float(np.mean(p[y == 0] >= 0.5)))
        per_date[te] = dict(ber=ber, auc=auc_rankdata(y, p), n1=dd[te]["n1"], n0=dd[te]["n0"])
        mods[te] = mod
        probs[te] = p
    return per_date, mods, probs


def run_selftest() -> None:
    print("Running s09_wideband_hear_check.py --selftest ...")
    # 1) Newton-IRLS vs exact gradient optimality on synthetic ill-conditioned data
    rng = np.random.default_rng(123)
    X = np.vstack([rng.normal(0.0, 1.0, (200, 3)), rng.normal(1.5, 1.0, (200, 3))])
    X[0] = [40.0, 40.0, 40.0]
    y = np.r_[np.ones(200, dtype=int), np.zeros(200, dtype=int)]
    mod = fit_newton_irls(X, y)
    a = auc_rankdata(y, pred_newton(X, mod))
    if a < 0.85:
        raise RuntimeError(f"Newton-IRLS AUC unexpectedly low: {a}")
    print(f"  [PASS 1/4] Damped Newton-IRLS converged cleanly (AUC={a:.4f})")

    # 2) Meet-in-the-middle exact sign-flip vs brute-force itertools.product
    v10 = [0.14, 0.21, -0.03, 0.09, 0.18, 0.05, 0.11, -0.02, 0.16, 0.08]
    p_mitm, m_mitm = exact_signflip_mitm(v10)
    obs = abs(sum(v10))
    p_brute = sum(1 for sg in itertools.product((-1.0, 1.0), repeat=10) if abs(sum(a * b for a, b in zip(sg, v10))) >= obs - 1e-11) / 1024.0
    if abs(p_mitm - p_brute) > 1e-12 or m_mitm != "exact_2^10":
        raise RuntimeError(f"MITM mismatch: {p_mitm} vs {p_brute}")
    print(f"  [PASS 2/4] Meet-in-the-middle exact sign-flip matches brute force ({p_mitm:.6f})")

    # 3) QR absorption projection annihilates quadratic absorption exactly
    quad = 1.5 - 0.35 * FC_KHZ - 0.012 * (FC_KHZ ** 2)
    quad -= quad.mean()
    resid = quad - Q_ABS @ (Q_ABS.T @ quad)
    if float(np.linalg.norm(resid)) > 1e-12:
        raise RuntimeError(f"QR failed to annihilate quadratic absorption: {np.linalg.norm(resid)}")
    print("  [PASS 3/4] QR orthogonal [1, f, f^2] projection verified")

    # 4) Analytic-gradient 3D hyperbolic solver recovers exact synthetic source
    p_ref = np.array([0.0, 0.0, -19.0])
    p_obs = {"A": np.array([220.0, 10.0, -10.0]), "C": np.array([50.0, 310.0, -19.0]), "D": np.array([-180.0, 240.0, -10.0])}
    true_x = np.array([650.0, -420.0, -180.0])
    r0 = float(np.linalg.norm(true_x - p_ref))
    tdoas = {b: (float(np.linalg.norm(true_x - p)) - r0) / C_SND for b, p in p_obs.items()}
    sol_x, rms_ms = solve_3d_hyperbolic_lbfgs(p_ref, p_obs, tdoas)
    err_m = float(np.linalg.norm(sol_x - true_x))
    if err_m > 1e-2 or rms_ms > 1e-3:
        raise RuntimeError(f"3D hyperbolic solver error too large: {err_m} m, rms={rms_ms} ms")
    print(f"  [PASS 4/4] Analytic-gradient 3D hyperbolic solver exact (err={err_m:.2e} m, rms={rms_ms:.2e} ms)")
    print("ALL 4 VERIFIER SELFTESTS PASSED.")


def check_parity(name: str, got: float | None, exp: float | None, errs: list[str], tol: float = PARITY_TOL) -> None:
    if got is None and exp is None:
        return
    if got is None or exp is None or abs(got - exp) > tol:
        errs.append(f"{name}: indep={got} vs primary={exp} (tol={tol})")


def summarize_sensitivity_lodo(dd_s: dict[str, dict], dd_l: dict[str, dict], subset_dates: list[str] | None = None) -> dict:
    s_dates = sorted(dd_s.keys()) if subset_dates is None else sorted(d for d in subset_dates if d in dd_s)
    l_dates = sorted(dd_l.keys()) if subset_dates is None else sorted(d for d in subset_dates if d in dd_l)
    both = sorted(set(s_dates) & set(l_dates))
    out: dict = dict(n_short=len(s_dates), n_long=len(l_dates), n_both=len(both), dates_both=both)
    if len(s_dates) >= 2:
        out["dt_sanity_short"] = float(np.mean([auc_rankdata(dd_s[d]["y"], dd_s[d]["dt"]) for d in s_dates]))
    if len(l_dates) >= 2:
        out["dt_sanity_long"] = float(np.mean([auc_rankdata(dd_l[d]["y"], dd_l[d]["dt"]) for d in l_dates]))
    if len(both) < 2:
        return out
    res_m = {}
    for mn in ("M_AMP16", "M_SPEC16", "M_SPEC_WB", "M_SLOPE_WB", "M_RESID_WB", "M_IPI_WB"):
        pd_s, _, _ = run_lodo_irls(dd_s, COLS[mn], s_dates)
        pd_l, _, _ = run_lodo_irls(dd_l, COLS[mn], l_dates)
        drops = [pd_s[d]["auc"] - pd_l[d]["auc"] for d in both]
        p_d, pm = exact_signflip_mitm(drops)
        res_m[mn] = dict(
            auc_short=float(np.mean([pd_s[d]["auc"] for d in both])),
            auc_long=float(np.mean([pd_l[d]["auc"] for d in both])),
            mean_drop=float(np.mean(drops)),
            p_drop=p_d,
            p_method=pm,
            n_decayed=int(sum(v > 0 for v in drops)),
            n_dates=len(both),
        )
    # Also SPEC_WB - SPEC16 on LONG
    pd_wb, _, _ = run_lodo_irls(dd_l, COLS["M_SPEC_WB"], l_dates)
    pd_16, _, _ = run_lodo_irls(dd_l, COLS["M_SPEC16"], l_dates)
    diffs = [pd_wb[d]["auc"] - pd_16[d]["auc"] for d in l_dates]
    p_w, pm_w = exact_signflip_mitm(diffs)
    out["models"] = res_m
    out["wb_minus_spec16_LONG"] = dict(
        mean=float(np.mean(diffs)),
        p_date=p_w,
        p_method=pm_w,
        n_pos=int(sum(v > 0 for v in diffs)),
        n_dates=len(l_dates),
    )
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--s09-dir", type=pathlib.Path)
    ap.add_argument("--sha256", type=pathlib.Path)
    ap.add_argument("--primary-json", type=pathlib.Path)
    ap.add_argument("--out-json", type=pathlib.Path)
    args = ap.parse_args()

    if args.selftest:
        run_selftest()
        return
    if not (args.s09_dir and args.sha256 and args.primary_json and args.out_json):
        raise SystemExit("Provide --s09-dir, --sha256, --primary-json, --out-json (or --selftest).")

    t0 = time.time()
    n_pinned = verify_manifest(args.s09_dir, args.sha256)
    primary = json.loads(args.primary_json.read_text())

    sos_det = iirfilter(4, [2000.0 / (0.5 * FS), 20000.0 / (0.5 * FS)], btype="bandpass", ftype="butter", output="sos")
    sos_16 = iirfilter(4, [2000.0 / (0.5 * FS), 7500.0 / (0.5 * FS)], btype="bandpass", ftype="butter", output="sos")
    sos_wb = iirfilter(4, [2000.0 / (0.5 * FS), 45000.0 / (0.5 * FS)], btype="bandpass", ftype="butter", output="sos")

    date_dirs = sorted(p for p in args.s09_dir.iterdir() if p.is_dir() and (p / "meta.json").exists() and p.name != "2023-12-15")
    records = {}
    for d_dir in date_dirs:
        rec = process_date_indep(d_dir, sos_det, sos_16, sos_wb)
        records[rec["date"]] = rec

    dd_s = build_regime_indep(records, 0.05, 2.50, 0.25)
    dd_m = build_regime_indep(records, 5.0, 20.0, 2.0)
    dd_l = build_regime_indep(records, 20.0, 60.0, 2.0)

    # 1. Zero-shared-code parity verification against primary JSON
    parity_errors: list[str] = []
    lodo_res = {}
    lodo_mods = {}
    lodo_probs = {}
    for rname, dd in (("SHORT", dd_s), ("MEDIUM", dd_m), ("LONG", dd_l)):
        dates = sorted(dd.keys())
        p_reg = primary["regimes"][rname]
        if dates != p_reg["dates"]:
            parity_errors.append(f"{rname}.dates mismatch: {dates} vs {p_reg['dates']}")
        dt_pd = {d: auc_rankdata(dd[d]["y"], dd[d]["dt"]) for d in dates}
        dt_m = float(np.mean(list(dt_pd.values()))) if dates else None
        check_parity(f"{rname}.dt_sanity_auc_mean", dt_m, p_reg["dt_sanity_auc_mean"], parity_errors)
        for d in dates:
            check_parity(f"{rname}.dt_sanity.{d}", dt_pd[d], p_reg["dt_sanity_per_date"].get(d), parity_errors)
        lodo_res[rname], lodo_mods[rname], lodo_probs[rname] = {}, {}, {}
        if len(dates) >= 2:
            for mn, cols in COLS.items():
                pd, mods, probs = run_lodo_irls(dd, cols, dates)
                lodo_res[rname][mn] = pd
                lodo_mods[rname][mn] = mods
                lodo_probs[rname][mn] = probs
                p_m = p_reg["lodo"][mn]
                check_parity(f"{rname}.{mn}.mean_auc", float(np.mean([pd[d]["auc"] for d in dates])), p_m["mean_auc"], parity_errors)
                check_parity(f"{rname}.{mn}.mean_ber", float(np.mean([pd[d]["ber"] for d in dates])), p_m["mean_ber"], parity_errors)
                ci_a = t_ci95([pd[d]["auc"] for d in dates])
                ci_b = t_ci95([pd[d]["ber"] for d in dates])
                check_parity(f"{rname}.{mn}.ci95_auc[0]", ci_a[0], p_m["ci95_auc"][0], parity_errors)
                check_parity(f"{rname}.{mn}.ci95_auc[1]", ci_a[1], p_m["ci95_auc"][1], parity_errors)
                check_parity(f"{rname}.{mn}.ci95_ber[0]", ci_b[0], p_m["ci95_ber"][0], parity_errors)
                check_parity(f"{rname}.{mn}.ci95_ber[1]", ci_b[1], p_m["ci95_ber"][1], parity_errors)
                for d in dates:
                    check_parity(f"{rname}.{mn}.{d}.auc", pd[d]["auc"], p_m["per_date"][d]["auc"], parity_errors)
                    check_parity(f"{rname}.{mn}.{d}.ber", pd[d]["ber"], p_m["per_date"][d]["ber"], parity_errors)
                    if pd[d]["n1"] != p_m["per_date"][d]["n1"] or pd[d]["n0"] != p_m["per_date"][d]["n0"]:
                        parity_errors.append(f"{rname}.{mn}.{d}.n mismatch")

    # Verify H1, H2, H3a, H3b, H3c, H4 full parity
    both_sl = sorted(set(dd_s) & set(dd_l))
    dt_s_ok = primary["regimes"]["SHORT"]["dt_sanity_auc_mean"] is not None and 0.48 <= primary["regimes"]["SHORT"]["dt_sanity_auc_mean"] <= 0.52
    dt_l_ok = primary["regimes"]["LONG"]["dt_sanity_auc_mean"] is not None and 0.48 <= primary["regimes"]["LONG"]["dt_sanity_auc_mean"] <= 0.52
    h1_gates = {}
    if len(both_sl) >= 2:
        for mn in COLS:
            drops = [lodo_res["SHORT"][mn][d]["auc"] - lodo_res["LONG"][mn][d]["auc"] for d in both_sl]
            rises = [lodo_res["LONG"][mn][d]["ber"] - lodo_res["SHORT"][mn][d]["ber"] for d in both_sl]
            p_a, _ = exact_signflip_mitm(drops)
            p_b, _ = exact_signflip_mitm(rises)
            ci_d = t_ci95(drops)
            pm_h1 = primary["H1_transfer"]["models"][mn]
            check_parity(f"H1.{mn}.mean_auc_drop", float(np.mean(drops)), pm_h1["mean_auc_drop"], parity_errors)
            check_parity(f"H1.{mn}.ci95_auc_drop[0]", ci_d[0], pm_h1["ci95_auc_drop"][0], parity_errors)
            check_parity(f"H1.{mn}.ci95_auc_drop[1]", ci_d[1], pm_h1["ci95_auc_drop"][1], parity_errors)
            check_parity(f"H1.{mn}.p_auc", p_a, pm_h1["p_auc"], parity_errors)
            check_parity(f"H1.{mn}.mean_ber_rise", float(np.mean(rises)), pm_h1["mean_ber_rise"], parity_errors)
            check_parity(f"H1.{mn}.p_ber", p_b, pm_h1["p_ber"], parity_errors)
            g_ok = bool(len(both_sl) >= 8 and dt_s_ok and dt_l_ok and float(np.mean(drops)) >= 0.08 and p_a < 0.05)
            h1_gates[mn] = g_ok
            if g_ok != pm_h1["passed_model_gate"]:
                parity_errors.append(f"H1.{mn}.passed_model_gate mismatch")
    h1_v = "PASS_H1_TRANSFER" if (h1_gates.get("M_AMP16") and h1_gates.get("M_SPEC16")) else "FAIL_OR_UNDERPOWERED"
    if h1_v != primary["H1_transfer"]["verdict"]:
        parity_errors.append(f"H1.verdict mismatch: {h1_v} vs {primary['H1_transfer']['verdict']}")

    lg_dates = sorted(dd_l.keys())
    if len(lg_dates) >= 2 and primary.get("H2_wideband_gain"):
        wb_16 = [lodo_res["LONG"]["M_SPEC_WB"][d]["auc"] - lodo_res["LONG"]["M_SPEC16"][d]["auc"] for d in lg_dates]
        wb_sl = [lodo_res["LONG"]["M_SPEC_WB"][d]["auc"] - lodo_res["LONG"]["M_SLOPE_WB"][d]["auc"] for d in lg_dates]
        sl_rs = [lodo_res["LONG"]["M_SLOPE_WB"][d]["auc"] - lodo_res["LONG"]["M_RESID_WB"][d]["auc"] for d in lg_dates]
        for nm, vals in (("wb_minus_spec16_LONG", wb_16), ("wb_minus_slope_LONG", wb_sl), ("slope_minus_resid_LONG", sl_rs)):
            pv, _ = exact_signflip_mitm(vals)
            civ = t_ci95(vals)
            p_sub = primary["H2_wideband_gain"][nm]
            check_parity(f"H2.{nm}.mean", float(np.mean(vals)), p_sub["mean"], parity_errors)
            check_parity(f"H2.{nm}.ci95[0]", civ[0], p_sub["ci95"][0], parity_errors)
            check_parity(f"H2.{nm}.ci95[1]", civ[1], p_sub["ci95"][1], parity_errors)
            check_parity(f"H2.{nm}.p_date", pv, p_sub["p_date"], parity_errors)
        p_w16, _ = exact_signflip_mitm(wb_16)
        h2_v = "PASS_H2_WIDEBAND_GAIN" if (len(lg_dates) >= 8 and float(np.mean(wb_16)) >= 0.05 and p_w16 < 0.05) else "FAIL_OR_UNDERPOWERED"
        if h2_v != primary["H2_wideband_gain"]["verdict"]:
            parity_errors.append(f"H2.verdict mismatch: {h2_v} vs {primary['H2_wideband_gain']['verdict']}")

    # H3a parity (range vs HF_tilt & pk16)
    h3a_tilt, h3a_pk = {}, {}
    for dt, rec in sorted(records.items()):
        rmap = rec["track_range_m"]
        if len(rmap) >= 4:
            wids = sorted(rmap.keys())
            rt = float(spearmanr([rmap[w] for w in wids], [rec["track_meta"][w]["med_hf_tilt"] for w in wids]).statistic)
            rp = float(spearmanr([rmap[w] for w in wids], [rec["track_meta"][w]["med_pk16"] for w in wids]).statistic)
            if math.isfinite(rt) and math.isfinite(rp):
                h3a_tilt[dt] = rt
                h3a_pk[dt] = rp
    p_h3a_all = primary["H3_absorption_vs_voice"]["H3a_range_vs_hf_tilt"]
    if len(h3a_tilt) >= 2 and "mean" in p_h3a_all["spearman_r_vs_hf_tilt"]:
        p_rt, _ = exact_signflip_mitm(list(h3a_tilt.values()))
        p_rp, _ = exact_signflip_mitm(list(h3a_pk.values()))
        check_parity("H3a.tilt.mean", float(np.mean(list(h3a_tilt.values()))), p_h3a_all["spearman_r_vs_hf_tilt"]["mean"], parity_errors, tol=5e-3)
        check_parity("H3a.tilt.p_date", p_rt, p_h3a_all["spearman_r_vs_hf_tilt"]["p_date"], parity_errors, tol=5e-3)
        check_parity("H3a.pk.mean", float(np.mean(list(h3a_pk.values()))), p_h3a_all["spearman_r_vs_pk16"]["mean"], parity_errors, tol=5e-3)
        check_parity("H3a.pk.p_date", p_rp, p_h3a_all["spearman_r_vs_pk16"]["p_date"], parity_errors, tol=5e-3)
    h3a_v = "PASS_H3a_RANGE_SLOPE_LINK" if (len(h3a_tilt) >= 2 and float(np.mean(list(h3a_tilt.values()))) < 0.0 and exact_signflip_mitm(list(h3a_tilt.values()))[0] < 0.05) else "FAIL_OR_UNDERPOWERED"
    if h3a_v != p_h3a_all.get("verdict"):
        parity_errors.append(f"H3a.verdict mismatch: {h3a_v} vs {p_h3a_all.get('verdict')}")

    # H3b parity (range-matched vs range-separated LONG)
    p_h3b = primary["H3_absorption_vs_voice"]["H3b_range_matched_LONG"]
    for mn in COLS:
        na, fa = {}, {}
        for dt in lg_dates:
            rmap = records[dt]["track_range_m"]
            if len(rmap) < 2:
                continue
            y_d = dd_l[dt]["y"]
            p_d = lodo_probs["LONG"][mn][dt]
            wp = dd_l[dt]["wh_pairs"]
            pos_idx = [k for k in range(len(y_d)) if y_d[k] == 1 and wp[k][0] in rmap]
            near_neg = [k for k in range(len(y_d)) if y_d[k] == 0 and wp[k][0] in rmap and wp[k][1] in rmap and abs(rmap[wp[k][0]] - rmap[wp[k][1]]) <= 400.0]
            far_neg = [k for k in range(len(y_d)) if y_d[k] == 0 and wp[k][0] in rmap and wp[k][1] in rmap and abs(rmap[wp[k][0]] - rmap[wp[k][1]]) >= 800.0]
            if len(pos_idx) >= 20 and len(near_neg) >= 20:
                sel = pos_idx + near_neg
                na[dt] = auc_rankdata(y_d[sel], p_d[sel])
            if len(pos_idx) >= 20 and len(far_neg) >= 20:
                sel = pos_idx + far_neg
                fa[dt] = auc_rankdata(y_d[sel], p_d[sel])
        check_parity(f"H3b.{mn}.near", float(np.mean(list(na.values()))) if na else None, p_h3b[mn]["near_le_400m"]["mean_auc"], parity_errors, tol=5e-3)
        check_parity(f"H3b.{mn}.far", float(np.mean(list(fa.values()))) if fa else None, p_h3b[mn]["far_ge_800m"]["mean_auc"], parity_errors, tol=5e-3)
        sh_nf = sorted(set(na) & set(fa))
        if len(sh_nf) >= 2 and "mean" in p_h3b[mn]["far_minus_near_paired"]:
            fn_vals = [fa[d] - na[d] for d in sh_nf]
            p_fn, _ = exact_signflip_mitm(fn_vals)
            check_parity(f"H3b.{mn}.far_minus_near.mean", float(np.mean(fn_vals)), p_h3b[mn]["far_minus_near_paired"]["mean"], parity_errors, tol=5e-3)
            check_parity(f"H3b.{mn}.far_minus_near.p", p_fn, p_h3b[mn]["far_minus_near_paired"]["p_date"], parity_errors, tol=5e-3)

    # H3c & H4 parity + S7 alternative partner buoy single-channel evaluation
    sd_ipi, cd_ipi, sd_bull, cd_bull, sd_tilt, cd_tilt = {}, {}, {}, {}, {}, {}
    cb_sb_chk = {"same_depth": {"SHORT": defaultdict(dict), "LONG": defaultdict(dict)}, "cross_depth": {"SHORT": defaultdict(dict), "LONG": defaultdict(dict)}}
    cb_cb_chk = {"same_depth": {"SHORT": defaultdict(dict), "LONG": defaultdict(dict)}, "cross_depth": {"SHORT": defaultdict(dict), "LONG": defaultdict(dict)}}
    cb_dt_chk = {"same_depth": {"SHORT": {}, "LONG": {}}, "cross_depth": {"SHORT": {}, "LONG": {}}}
    s7_partner_sb = {"same_depth": {"SHORT": defaultdict(dict), "LONG": defaultdict(dict)}, "cross_depth": {"SHORT": defaultdict(dict), "LONG": defaultdict(dict)}}
    rng_cb = np.random.default_rng(SEED)
    for dt in sorted(records.keys()):
        rec = records[dt]
        ref_b = rec["ref_buoy"]
        d_ref = rec["buoys"][ref_b]["array_depth_m"]
        if d_ref is None:
            continue
        cs = rec["sw_clicks"]
        spans = rec["spans"]
        n_cs = len(cs)
        ov_cs = np.zeros(n_cs, dtype=bool)
        if n_cs >= 2:
            ts_a = np.array([c["t"] for c in cs], dtype=np.float64)
            ws_a = np.array([c["whale"] for c in cs], dtype=np.int64)
            taus_a = np.stack([c["tau"] for c in cs], axis=0)
            for i in range(n_cs):
                lo = int(np.searchsorted(ts_a, ts_a[i] - 10.0, "left"))
                hi = int(np.searchsorted(ts_a, ts_a[i] + 10.0, "right"))
                for j in range(lo, hi):
                    if ws_a[j] != ws_a[i] and float(np.linalg.norm(taus_a[i] - taus_a[j])) >= 0.080:
                        ov_cs[i] = True
                        break
        best_sd, best_cd = None, None
        for ob in rec["other_buoys"]:
            d_ob = rec["buoys"][ob]["array_depth_m"]
            pm = rec["partner_matches"][ob]
            if d_ob is None or len(pm) < 30:
                continue
            delta_d = abs(d_ob - d_ref)
            if delta_d <= 3.0 and (best_sd is None or len(pm) > len(rec["partner_matches"][best_sd])):
                best_sd = ob
            if delta_d >= 5.0 and (best_cd is None or len(pm) > len(rec["partner_matches"][best_cd])):
                best_cd = ob
        for tag, ob in (("same_depth", best_sd), ("cross_depth", best_cd)):
            if ob is None:
                continue
            pm = rec["partner_matches"][ob]
            r_i = float(spearmanr([cs[i]["ipi_2_9"] for i, _ in pm], [po["ipi_2_9"] for _, po in pm]).statistic)
            r_b = float(spearmanr([cs[i]["ipi_bull"] for i, _ in pm], [po["ipi_bull"] for _, po in pm]).statistic)
            r_t = float(spearmanr([cs[i]["hf_tilt"] for i, _ in pm], [po["hf_tilt"] for _, po in pm]).statistic)
            if tag == "same_depth":
                if math.isfinite(r_i): sd_ipi[dt] = r_i
                if math.isfinite(r_b): sd_bull[dt] = r_b
                if math.isfinite(r_t): sd_tilt[dt] = r_t
            else:
                if math.isfinite(r_i): cd_ipi[dt] = r_i
                if math.isfinite(r_b): cd_bull[dt] = r_b
                if math.isfinite(r_t): cd_tilt[dt] = r_t
            pm_s = sorted((z for z in pm if ov_cs[z[0]]), key=lambda z: cs[z[0]]["t"])
            if len(pm_s) < 20:
                continue
            ts_m = np.array([cs[i]["t"] for i, _ in pm_s], dtype=np.float64)
            ws_m = np.array([cs[i]["whale"] for i, _ in pm_s], dtype=np.int64)
            taus_m = np.stack([cs[i]["tau"] for i, _ in pm_s], axis=0)
            for rname, dmin, dmax, bw in (("SHORT", 0.05, 2.50, 0.25), ("LONG", 20.0, 60.0, 2.0)):
                if dt not in lodo_mods[rname].get("M_AMP16", {}):
                    continue
                pi, ni = [], []
                for ak in range(len(pm_s)):
                    lo = int(np.searchsorted(ts_m, ts_m[ak] + dmin, "left"))
                    hi = int(np.searchsorted(ts_m, ts_m[ak] + dmax, "right"))
                    for bk in range(lo, hi):
                        if ws_m[bk] == ws_m[ak]:
                            pi.append((ak, bk))
                        elif float(np.linalg.norm(taus_m[ak] - taus_m[bk])) >= 0.080:
                            sa, sb = spans[int(ws_m[ak])], spans[int(ws_m[bk])]
                            if min(sa[1], sb[1]) >= max(sa[0], sb[0]):
                                ni.append((ak, bk))
                if len(pi) < MIN_PAIRS or len(ni) < MIN_PAIRS:
                    continue
                if len(pi) > PRECAP:
                    pi = [pi[k] for k in rng_cb.choice(len(pi), PRECAP, replace=False)]
                if len(ni) > PRECAP:
                    ni = [ni[k] for k in rng_cb.choice(len(ni), PRECAP, replace=False)]
                pb_m: dict[int, list[int]] = defaultdict(list)
                nb_m: dict[int, list[int]] = defaultdict(list)
                for k, (ak, bk) in enumerate(pi):
                    pb_m[int((ts_m[bk] - ts_m[ak]) // bw)].append(k)
                for k, (ak, bk) in enumerate(ni):
                    nb_m[int((ts_m[bk] - ts_m[ak]) // bw)].append(k)
                mpi, mni = [], []
                for bk in sorted(set(pb_m) & set(nb_m)):
                    cnt = min(len(pb_m[bk]), len(nb_m[bk]))
                    mpi.extend(rng_cb.choice(pb_m[bk], cnt, replace=False).tolist())
                    mni.extend(rng_cb.choice(nb_m[bk], cnt, replace=False).tolist())
                if len(mpi) < MIN_PAIRS:
                    continue
                if len(mpi) > MAX_PAIRS:
                    sel = rng_cb.choice(len(mpi), MAX_PAIRS, replace=False)
                    mpi, mni = [mpi[k] for k in sel], [mni[k] for k in sel]
                pairs_m = [pi[k] for k in mpi] + [ni[k] for k in mni]
                y_m = np.array([1] * len(mpi) + [0] * len(mni), dtype=np.int64)
                cb_dt_chk[tag][rname][dt] = auc_rankdata(y_m, np.array([ts_m[bk] - ts_m[ak] for ak, bk in pairs_m], dtype=np.float64))
                X_sb = np.vstack([pair_vec(cs[pm_s[ak][0]], cs[pm_s[bk][0]]) for ak, bk in pairs_m])
                X_cb = np.vstack([pair_vec(cs[pm_s[ak][0]], pm_s[bk][1]) for ak, bk in pairs_m])
                X_pt = np.vstack([pair_vec(pm_s[ak][1], pm_s[bk][1]) for ak, bk in pairs_m])
                for mn, cols in COLS.items():
                    mod = lodo_mods[rname][mn][dt]
                    cb_sb_chk[tag][rname][mn][dt] = auc_rankdata(y_m, pred_newton(X_sb[:, cols], mod))
                    cb_cb_chk[tag][rname][mn][dt] = auc_rankdata(y_m, pred_newton(X_cb[:, cols], mod))
                    s7_partner_sb[tag][rname][mn][dt] = auc_rankdata(y_m, pred_newton(X_pt[:, cols], mod))

    p_h3c = primary["H3_absorption_vs_voice"]["H3c_cross_buoy_attribution"]
    for tag in ("same_depth", "cross_depth"):
        for rname in ("SHORT", "LONG"):
            dts_r = cb_dt_chk[tag][rname]
            check_parity(f"H3c.{tag}.{rname}.dt_sanity", float(np.mean(list(dts_r.values()))) if dts_r else None, p_h3c[tag][rname]["dt_sanity_auc_mean"], parity_errors)
            for mn in COLS:
                dsb = cb_sb_chk[tag][rname][mn]
                dcb = cb_cb_chk[tag][rname][mn]
                pm_c = p_h3c[tag][rname]["models"][mn]
                check_parity(f"H3c.{tag}.{rname}.{mn}.same", float(np.mean(list(dsb.values()))) if dsb else None, pm_c["same_buoy_mean_auc"], parity_errors)
                check_parity(f"H3c.{tag}.{rname}.{mn}.cross", float(np.mean(list(dcb.values()))) if dcb else None, pm_c["cross_buoy_mean_auc"], parity_errors)

    p_h4 = primary["H4_ipi_depth_trap"]
    check_parity("H4.same_depth_ipi_corr", float(np.mean(list(sd_ipi.values()))) if sd_ipi else None, p_h4["same_depth_ipi_corr"]["mean"], parity_errors)
    check_parity("H4.cross_depth_ipi_corr", float(np.mean(list(cd_ipi.values()))) if cd_ipi else None, p_h4["cross_depth_ipi_corr"]["mean"], parity_errors)
    check_parity("H4.same_depth_bull_corr", float(np.mean(list(sd_bull.values()))) if sd_bull else None, p_h4["same_depth_bull_corr"]["mean"], parity_errors)
    check_parity("H4.cross_depth_bull_corr", float(np.mean(list(cd_bull.values()))) if cd_bull else None, p_h4["cross_depth_bull_corr"]["mean"], parity_errors)
    check_parity("H4.same_depth_tilt_corr", float(np.mean(list(sd_tilt.values()))) if sd_tilt else None, p_h4["same_depth_tilt_corr"]["mean"], parity_errors)
    check_parity("H4.cross_depth_tilt_corr", float(np.mean(list(cd_tilt.values()))) if cd_tilt else None, p_h4["cross_depth_tilt_corr"]["mean"], parity_errors)
    sh_ipi = sorted(set(sd_ipi) & set(cd_ipi))
    h4_corr_ok = False
    if len(sh_ipi) >= 2:
        diff_ic = [sd_ipi[d] - cd_ipi[d] for d in sh_ipi]
        p_ic, _ = exact_signflip_mitm(diff_ic)
        check_parity("H4.corr_diff.mean", float(np.mean(diff_ic)), p_h4["same_minus_cross_depth_ipi_corr"]["mean"], parity_errors)
        check_parity("H4.corr_diff.p", p_ic, p_h4["same_minus_cross_depth_ipi_corr"]["p_date"], parity_errors)
        h4_corr_ok = bool(float(np.mean(diff_ic)) > 0.0 and p_ic < 0.05)
    h4_cd_drop_ok = False
    for tag in ("same_depth", "cross_depth"):
        sbs = cb_sb_chk[tag]["SHORT"]["M_IPI_WB"]
        cbl = cb_cb_chk[tag]["LONG"]["M_IPI_WB"]
        ds_h = sorted(set(sbs) & set(cbl))
        if len(ds_h) >= 2:
            dv = [sbs[d] - cbl[d] for d in ds_h]
            pv, _ = exact_signflip_mitm(dv)
            check_parity(f"H4.drop.{tag}.mean", float(np.mean(dv)), p_h4["ipi_same_short_minus_cross_long"][tag]["mean"], parity_errors)
            check_parity(f"H4.drop.{tag}.p", pv, p_h4["ipi_same_short_minus_cross_long"][tag]["p_date"], parity_errors)
            if tag == "cross_depth":
                h4_cd_drop_ok = bool(float(np.mean(dv)) >= 0.08 and pv < 0.05)
    h4_v = "PASS_H4_IPI_DEPTH_TRAP" if (h4_corr_ok and h4_cd_drop_ok) else "FAIL_OR_UNDERPOWERED"
    if h4_v != p_h4.get("verdict"):
        parity_errors.append(f"H4.verdict mismatch: {h4_v} vs {p_h4.get('verdict')}")

    # 2. True leave-one-date-out refit deletion ranges (primary S->L decay + H2 LONG wideband gain)
    lodo_del_ranges: dict[str, dict] = {}
    if len(both_sl) >= 3:
        for mn in ("M_AMP16", "M_SPEC16", "M_SPEC_WB", "M_SLOPE_WB", "M_RESID_WB", "M_IPI_WB"):
            vals = []
            for drop_d in both_sl:
                sub_s = [d for d in sorted(dd_s) if d != drop_d]
                sub_l = [d for d in sorted(dd_l) if d != drop_d]
                sub_b = [d for d in both_sl if d != drop_d]
                pds, _, _ = run_lodo_irls(dd_s, COLS[mn], sub_s)
                pdl, _, _ = run_lodo_irls(dd_l, COLS[mn], sub_l)
                vals.append(float(np.mean([pds[d]["auc"] - pdl[d]["auc"] for d in sub_b])))
            lodo_del_ranges[f"drop_{mn}"] = dict(min=min(vals), max=max(vals))
    if len(lg_dates) >= 3:
        vals_w = []
        for drop_d in lg_dates:
            sub_l = [d for d in lg_dates if d != drop_d]
            pwb, _, _ = run_lodo_irls(dd_l, COLS["M_SPEC_WB"], sub_l)
            p16, _, _ = run_lodo_irls(dd_l, COLS["M_SPEC16"], sub_l)
            vals_w.append(float(np.mean([pwb[d]["auc"] - p16[d]["auc"] for d in sub_l])))
        lodo_del_ranges["H2_wb_minus_spec16_LONG"] = dict(min=min(vals_w), max=max(vals_w))

    # 3. Pre-planned Sensitivities (S1..S8)
    # S1: Unmatched SHORT (match_dt=False)
    dd_s_unm = build_regime_indep(records, 0.05, 2.50, 0.25, match_dt=False)
    s1_unmatched_short = summarize_sensitivity_lodo(dd_s_unm, dd_l)

    # S2: Strict both-endpoints-active overlap
    dd_s_st = build_regime_indep(records, 0.05, 2.50, 0.25, strict_both_endpoints=True)
    dd_l_st = build_regime_indep(records, 20.0, 60.0, 2.0, strict_both_endpoints=True)
    s2_strict_both = summarize_sensitivity_lodo(dd_s_st, dd_l_st)

    # S3: Frozen SHORT model evaluated unchanged on SHORT, MEDIUM, LONG
    s3_frozen = {}
    all_three = sorted(set(dd_s) & set(dd_m) & set(dd_l))
    if len(both_sl) >= 2:
        for mn, cols in COLS.items():
            # Fit LODO models on SHORT (all dd_s dates), apply unchanged to dd_s, dd_m, dd_l
            sh_aucs, md_aucs, lg_aucs = {}, {}, {}
            for d in both_sl:
                mod = lodo_mods["SHORT"][mn][d]
                sh_aucs[d] = auc_rankdata(dd_s[d]["y"], pred_newton(dd_s[d]["X"][:, cols], mod))
                lg_aucs[d] = auc_rankdata(dd_l[d]["y"], pred_newton(dd_l[d]["X"][:, cols], mod))
                if d in dd_m:
                    md_aucs[d] = auc_rankdata(dd_m[d]["y"], pred_newton(dd_m[d]["X"][:, cols], mod))
            drops = [sh_aucs[d] - lg_aucs[d] for d in both_sl]
            p_d, pm = exact_signflip_mitm(drops)
            s3_frozen[mn] = dict(
                n_dates=len(both_sl),
                auc_short=float(np.mean([sh_aucs[d] for d in both_sl])),
                auc_medium=float(np.mean([md_aucs[d] for d in all_three])) if all_three else None,
                auc_long=float(np.mean([lg_aucs[d] for d in both_sl])),
                mean_drop=float(np.mean(drops)),
                p_drop=p_d,
                p_method=pm,
                n_decayed=int(sum(v > 0 for v in drops)),
            )

    # S4: Per-date RNG re-seeding
    dd_s_pd = build_regime_indep(records, 0.05, 2.50, 0.25, per_date_seed=True)
    dd_l_pd = build_regime_indep(records, 20.0, 60.0, 2.0, per_date_seed=True)
    s4_per_date_rng = summarize_sensitivity_lodo(dd_s_pd, dd_l_pd)

    # S5: Drop < 24 h adjacent dates (2023-12-19, 2024-01-05)
    keep_non_adj = [d for d in sorted(records.keys()) if d not in ADJACENT_DROP_DATES]
    s5_drop_adj = summarize_sensitivity_lodo(dd_s, dd_l, subset_dates=keep_non_adj)

    # S6: Non-T-1030 fresh date subset (held-out full-LODO scores + standalone LODO)
    non_t1030_sl = [d for d in both_sl if d in NON_T1030_DATES]
    non_t1030_l = [d for d in lg_dates if d in NON_T1030_DATES]
    s6_non_t1030 = dict(
        dates_sl=non_t1030_sl,
        dates_long=non_t1030_l,
        heldout_full_lodo={
            mn: dict(
                auc_short=float(np.mean([lodo_res["SHORT"][mn][d]["auc"] for d in non_t1030_sl])) if non_t1030_sl else None,
                auc_long=float(np.mean([lodo_res["LONG"][mn][d]["auc"] for d in non_t1030_sl])) if non_t1030_sl else None,
                mean_drop=float(np.mean([lodo_res["SHORT"][mn][d]["auc"] - lodo_res["LONG"][mn][d]["auc"] for d in non_t1030_sl])) if non_t1030_sl else None,
            )
            for mn in COLS
        },
        standalone_lodo=summarize_sensitivity_lodo(dd_s, dd_l, subset_dates=sorted(NON_T1030_DATES)),
    )

    # S7 summary (computed on exact same matched active-overlap pairs above!)
    s7_summary = {}
    for tag in ("same_depth", "cross_depth"):
        s7_summary[tag] = {}
        for rname in ("SHORT", "LONG"):
            s7_summary[tag][rname] = {
                mn: dict(
                    n_dates=len(s7_partner_sb[tag][rname][mn]),
                    mean_auc=float(np.mean(list(s7_partner_sb[tag][rname][mn].values()))) if s7_partner_sb[tag][rname][mn] else None,
                    per_date=s7_partner_sb[tag][rname][mn],
                )
                for mn in COLS
            }

    # S8: Shifted-buoy +5.0 s decoy negative control for 4-buoy 3D multilateration
    real_3d_total = sum(len(rec["track_range_m"]) for rec in records.values())
    decoy_3d_total = sum(len(rec["decoy_range_m"]) for rec in records.values())
    s8_decoy = dict(
        shift_s=5.0,
        real_4buoy_localized_tracks_total=real_3d_total,
        decoy_4buoy_localized_tracks_total=decoy_3d_total,
        per_date={dt: dict(real=len(rec["track_range_m"]), decoy=len(rec["decoy_range_m"])) for dt, rec in sorted(records.items())},
    )

    # Post-hoc diagnostics (explicitly labeled post-hoc; zero effect on frozen primary verdicts)
    # P1: Univariate -L2(2-42 kHz) and LODO weights on 2023-12-03 (explaining M_SPEC_WB collinearity sign flip)
    p1_univar_wb_l2_long = {
        dt: auc_rankdata(dd_l[dt]["y"], -dd_l[dt]["X"][:, COLS["M_SPEC_WB"][0]]) for dt in lg_dates
    }
    p1_univar_wb_l2_short = {
        dt: auc_rankdata(dd_s[dt]["y"], -dd_s[dt]["X"][:, COLS["M_SPEC_WB"][0]]) for dt in both_sl
    }
    p1_l2_drops = [p1_univar_wb_l2_short[d] - p1_univar_wb_l2_long[d] for d in both_sl]
    p1_l2_p, _ = exact_signflip_mitm(p1_l2_drops)
    p1_l2_vs_spec16 = [p1_univar_wb_l2_long[d] - lodo_res["LONG"]["M_SPEC16"][d]["auc"] for d in lg_dates]
    p1_l2_vs_spec16_p, _ = exact_signflip_mitm(p1_l2_vs_spec16)
    p1_1203_weights = {}
    if "2023-12-03" in lodo_mods["LONG"].get("M_SPEC_WB", {}):
        ml03 = lodo_mods["LONG"]["M_SPEC_WB"]["2023-12-03"]
        ms03 = lodo_mods["SHORT"]["M_SPEC_WB"]["2023-12-03"]
        p1_1203_weights = dict(
            long_lodo_w=[float(x) for x in ml03["w"]],
            long_lodo_b=float(ml03["b"]),
            short_lodo_w=[float(x) for x in ms03["w"]],
            short_lodo_b=float(ms03["b"]),
            long_with_short_model_auc=auc_rankdata(
                dd_l["2023-12-03"]["y"],
                pred_newton(dd_l["2023-12-03"]["X"][:, COLS["M_SPEC_WB"]], ms03),
            ),
            long_univar_aucs=[
                auc_rankdata(dd_l["2023-12-03"]["y"], -dd_l["2023-12-03"]["X"][:, col])
                for col in COLS["M_SPEC_WB"]
            ],
        )

    # P2: Paired deep-ref (~19 m) vs shallow-partner (~10 m) M_IPI_WB on exact matched clicks (from H3c / S7)
    p2_deep_vs_shallow_ipi = {}
    for rname in ("SHORT", "LONG"):
        ref_d = cb_sb_chk["cross_depth"][rname]["M_IPI_WB"]
        sh_d = s7_partner_sb["cross_depth"][rname]["M_IPI_WB"]
        cb_d = cb_cb_chk["cross_depth"][rname]["M_IPI_WB"]
        ds_p2 = sorted(set(ref_d) & set(sh_d))
        if len(ds_p2) >= 2:
            diffs_ds = [ref_d[d] - sh_d[d] for d in ds_p2]
            p_ds, pm_ds = exact_signflip_mitm(diffs_ds)
            p2_deep_vs_shallow_ipi[rname] = dict(
                n_dates=len(ds_p2),
                deep_ref_mean_auc=float(np.mean([ref_d[d] for d in ds_p2])),
                shallow_partner_mean_auc=float(np.mean([sh_d[d] for d in ds_p2])),
                cross_buoy_mean_auc=float(np.mean([cb_d[d] for d in ds_p2])),
                deep_minus_shallow_mean=float(np.mean(diffs_ds)),
                ci95=t_ci95(diffs_ds),
                n_pos=int(sum(x > 0 for x in diffs_ds)),
                p_date=p_ds,
                p_method=pm_ds,
            )

    out = dict(
        pinned_slices_verified=n_pinned,
        parity_tol=PARITY_TOL,
        parity_status="PASS" if not parity_errors else "FAIL",
        parity_errors=parity_errors,
        lodo_refit_deletion_ranges=lodo_del_ranges,
        sensitivities=dict(
            S1_unmatched_SHORT=s1_unmatched_short,
            S2_strict_both_endpoints=s2_strict_both,
            S3_frozen_SHORT_model=s3_frozen,
            S4_per_date_rng=s4_per_date_rng,
            S5_drop_adjacent_24h=s5_drop_adj,
            S6_non_T1030_subset=s6_non_t1030,
            S7_partner_buoy_single_channel=s7_summary,
            S8_shifted_buoy_5s_decoy=s8_decoy,
        ),
        post_hoc_diagnostics=dict(
            P1_univar_wb_l2=dict(
                short_mean_auc=float(np.mean([p1_univar_wb_l2_short[d] for d in both_sl])) if both_sl else None,
                long_mean_auc=float(np.mean([p1_univar_wb_l2_long[d] for d in lg_dates])) if lg_dates else None,
                mean_drop=float(np.mean(p1_l2_drops)) if p1_l2_drops else None,
                n_decayed=int(sum(x > 0 for x in p1_l2_drops)),
                p_drop=p1_l2_p,
                long_minus_spec16_mean=float(np.mean(p1_l2_vs_spec16)) if p1_l2_vs_spec16 else None,
                long_minus_spec16_p=p1_l2_vs_spec16_p,
                per_date_long=p1_univar_wb_l2_long,
                date_2023_12_03_collinearity=p1_1203_weights,
            ),
            P2_deep_vs_shallow_matched_ipi=p2_deep_vs_shallow_ipi,
        ),
        elapsed_s=round(time.time() - t0, 1),
    )
    args.out_json.write_text(json.dumps(out, indent=2) + "\n")
    print(f"VERIFIER COMPLETE in {out['elapsed_s']}s | PARITY: {out['parity_status']} ({len(parity_errors)} errors)")
    print(f"S8 Shifted-buoy +5.0 s decoy: real={real_3d_total} vs decoy={decoy_3d_total} 4-buoy 3D tracks")
    if parity_errors:
        for e in parity_errors[:20]:
            print("  PARITY ERR:", e)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
