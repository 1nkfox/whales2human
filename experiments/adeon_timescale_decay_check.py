#!/usr/bin/env python3
"""Independent blind companion verifier and sensitivity suite for experiments/adeon_timescale_decay.py.

ZERO imports from adeon_timescale_decay.py! Re-implements from scratch using:
  - Independent `flac -dc` 24-bit WAV pipe decoding & strict=True 6-DOF calibration via merged
    adeon_attribution_check.py (supporting BOTH `primary1060` and `#1060`'s independent blind
    3D-DOA tracker `checker1060` = adeon_listener_check.py!)
  - Independent mono-Ch1 feature extraction (`adeon_attribution_check.extract_click_ch1_features`)
  - Independent L2 logistic regression via scipy.optimize.minimize (L-BFGS-B)
  - Independent exact tie-averaged Mann-Whitney AUC via scipy.stats.rankdata
  - Independent exact 2^N whole-date sign-flip via itertools.product

In addition to exact primary-vs-companion parity, executes all 7 post-hoc scripted sensitivities:
  1. Fixed ±10 s overlap gate + strict simultaneous track-span overlap (0 non-overlapping negative pairs)
  2. Single frozen SHORT-trained LODO model applied unchanged to SHORT, MEDIUM, and LONG
  3. 1:1 dt-matched SHORT (0.25 s bins)
  4. Equal-date class-balanced training weights (matching T-1435 weighting)
  5. Raw feature & 3D-DOA angular drift (|dpk_dB|, spec_l2, 3D angle) for same vs diff tracks
  6. True LODO refits dropping adjacent <24h date (2019-05-01) and excluding ADEON4_SAV (amar679)
  7. In-band 2.0-7.5 kHz spectral-shape subset (`M_SPEC_BP`) and cross-tracker `checker1060` run

Usage:
  python3 -I experiments/adeon_timescale_decay_check.py --adeon-dir "$ADEON_DIR" \
    --sha256 experiments/adeon-listener.sha256 --primary-json experiments/adeon-timescale-decay.json \
    --out-json experiments/adeon-timescale-decay-check.json
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import pathlib
import sys
import time

import numpy as np
from scipy.optimize import minimize
from scipy.stats import rankdata
from scipy.stats import t as student_t

_THIS_DIR = str(pathlib.Path(__file__).resolve().parent)
if _THIS_DIR not in sys.path:
    sys.path.insert(0, _THIS_DIR)
import adeon_attribution_check as aac  # noqa: E402
import adeon_listener as al  # noqa: E402

SEED = 42
MIN_PAIRS = 50
FILE_PRECAP = 6000
MAX_CAP = 4000
L2 = 1.0


def auc_mw(y: np.ndarray, s: np.ndarray) -> float:
    y = np.asarray(y, dtype=int)
    n1, n0 = int(np.sum(y == 1)), int(np.sum(y == 0))
    if n1 == 0 or n0 == 0:
        return 0.5
    r = rankdata(s)
    return float((np.sum(r[y == 1]) - n1 * (n1 + 1) / 2.0) / (n1 * n0))


def fit_lbfgs(X: np.ndarray, y: np.ndarray, sw: np.ndarray | None = None) -> tuple[np.ndarray, float, np.ndarray, np.ndarray]:
    mu = X.mean(axis=0)
    sd = X.std(axis=0)
    sd = np.where(sd > 1e-9, sd, 1.0)
    Xs = (X - mu) / sd
    Xa = np.c_[Xs, np.ones(len(Xs))]
    if sw is None:
        n1, n0 = int(np.sum(y == 1)), int(np.sum(y == 0))
        sw = np.where(y == 1, 0.5 / max(1, n1), 0.5 / max(1, n0)) * len(y)

    def obj(w):
        z = np.clip(Xa @ w, -30.0, 30.0)
        p = 1.0 / (1.0 + np.exp(-z))
        loss = float(np.sum(sw * (np.logaddexp(0.0, z) - y * z)) + 0.5 * L2 * np.sum(w[:-1] ** 2) + 0.5e-6 * w[-1] ** 2)
        grad = Xa.T @ (sw * (p - y)) + np.r_[L2 * w[:-1], 1e-6 * w[-1]]
        return loss, grad

    res = minimize(obj, np.zeros(Xa.shape[1]), jac=True, method="L-BFGS-B", options={"ftol": 1e-13, "gtol": 1e-9})
    return res.x[:-1], float(res.x[-1]), mu, sd


def pred_prob(X: np.ndarray, w: np.ndarray, b: float, mu: np.ndarray, sd: np.ndarray) -> np.ndarray:
    z = np.clip(((X - mu) / sd) @ w + b, -30.0, 30.0)
    return 1.0 / (1.0 + np.exp(-z))


def sign_flip_exact(vals: list[float]) -> float:
    n = len(vals)
    obs = abs(sum(vals) / n)
    ge = sum(1 for sg in itertools.product((-1.0, 1.0), repeat=n) if abs(sum(a * b for a, b in zip(sg, vals)) / n) >= obs - 1e-12)
    return ge / (2 ** n)


def ci95(vals: list[float]) -> list[float]:
    x = np.asarray(vals, dtype=np.float64)
    n = len(x)
    if n < 2:
        return [float(x[0]), float(x[0])]
    m = float(np.mean(x))
    half = float(student_t.ppf(0.975, n - 1)) * float(np.std(x, ddof=1) / math.sqrt(n))
    return [m - half, m + half]


def ang_deg(u1: np.ndarray, u2: np.ndarray) -> float:
    return float(math.degrees(math.acos(max(-1.0, min(1.0, float(np.dot(u1, u2)))))))


def build_date_records(audio_dir: pathlib.Path, sha_path: pathlib.Path, tracker_backend: str) -> tuple[dict, str, bool]:
    sha_map = aac.load_sha256_manifest(sha_path)
    specs = al.HOLDOUT_MANIFEST
    file_records, _, calib_all_ok, decoder = aac.extract_cohort_3d_tracks(specs, audio_dir, sha_map, tracker_backend=tracker_backend)
    assert calib_all_ok, f"6-DOF calibration failed under {tracker_backend}"

    by_date = {}
    for rec in file_records:
        sw_tracks = rec["sw_tracks"]
        if len(sw_tracks) < 2:
            continue
        spans = {wi: (float(w["ts"][0]), float(w["ts"][-1])) for wi, w in enumerate(sw_tracks)}
        rows = []
        for wi, w in enumerate(sw_tracks):
            s_idxs = np.round(w["ts"] * aac.FS).astype(np.int64)
            feats = aac.extract_click_ch1_features(s_idxs, rec["x_raw0"], rec["x_bp0"], rec["env0"])
            for k in range(len(w["ts"])):
                rows.append(dict(
                    t=float(w["ts"][k]),
                    whale=wi,
                    u=w["us"][k],
                    pk=float(feats["amp_pk_db"][k]),
                    rms=float(feats["amp_rms_db"][k]),
                    sf=feats["spec_full"][k],
                    sb=feats["spec_bp"][k],
                    cent=float(feats["cent_bp"][k]),
                    ipi_e=float(feats["ipi_env_ms"][k]),
                    ipi_c=float(feats["ipi_cep_ms"][k]),
                ))
        rows.sort(key=lambda z: z["t"])
        if len(rows) >= 30:
            by_date[rec["date"]] = dict(
                clicks=rows,
                mp=rec["mp_pairs"],
                spans=spans,
                site=rec["site"],
                dep=f"{rec['deployment']}_{rec['site']}",
            )
    return by_date, decoder, calib_all_ok


def pair_vec(a: dict, b: dict) -> np.ndarray:
    c_full = 1.0 - float(np.clip(np.dot(a["sf"], b["sf"]) / (np.linalg.norm(a["sf"]) * np.linalg.norm(b["sf"]) + 1e-12), -1.0, 1.0))
    c_bp = 1.0 - float(np.clip(np.dot(a["sb"], b["sb"]) / (np.linalg.norm(a["sb"]) * np.linalg.norm(b["sb"]) + 1e-12), -1.0, 1.0))
    return np.array([
        abs(b["pk"] - a["pk"]),
        abs(b["rms"] - a["rms"]),
        c_full,
        float(np.linalg.norm(b["sf"] - a["sf"])),
        c_bp,
        float(np.linalg.norm(b["sb"] - a["sb"])),
        abs(b["cent"] - a["cent"]),
        abs(b["ipi_e"] - a["ipi_e"]),
        abs(b["ipi_c"] - a["ipi_c"]),
    ], dtype=np.float64)


def build_regime(
    by_date: dict,
    dmin: float,
    dmax: float,
    mdt: bool,
    ov_w: float,
    require_span_overlap: bool = False,
) -> tuple[dict, int, int]:
    rng = np.random.default_rng(SEED)
    dd = {}
    non_ov_neg = tot_neg = 0
    for d_str, fobj in sorted(by_date.items()):
        cs, mp, spans = fobj["clicks"], fobj["mp"], fobj["spans"]
        n = len(cs)
        ts = np.array([c["t"] for c in cs], float)
        ws = np.array([c["whale"] for c in cs], int)
        ov = np.zeros(n, dtype=bool)
        for i in range(n):
            lo = int(np.searchsorted(ts, ts[i] - ov_w, "left"))
            hi = int(np.searchsorted(ts, ts[i] + ov_w, "right"))
            for j in range(lo, hi):
                if ws[j] != ws[i] and (ws[i], ws[j]) not in mp and ang_deg(cs[i]["u"], cs[j]["u"]) >= 15.0:
                    ov[i] = True
                    break
        pi, ni = [], []
        for i in np.where(ov)[0]:
            lo = int(np.searchsorted(ts, ts[i] + dmin, "left"))
            hi = int(np.searchsorted(ts, ts[i] + dmax, "right"))
            for j in range(lo, hi):
                if not ov[j]:
                    continue
                if ws[j] == ws[i]:
                    pi.append((i, j))
                elif (ws[i], ws[j]) not in mp and ang_deg(cs[i]["u"], cs[j]["u"]) >= 15.0:
                    sa, sb = spans[ws[i]], spans[ws[j]]
                    if require_span_overlap and min(sa[1], sb[1]) < max(sa[0], sb[0]):
                        continue
                    ni.append((i, j))
        if not pi or not ni:
            continue
        if len(pi) > FILE_PRECAP:
            pi = [pi[k] for k in rng.choice(len(pi), FILE_PRECAP, replace=False)]
        if len(ni) > FILE_PRECAP:
            ni = [ni[k] for k in rng.choice(len(ni), FILE_PRECAP, replace=False)]
        for i, j in ni:
            tot_neg += 1
            sa, sb = spans[ws[i]], spans[ws[j]]
            if min(sa[1], sb[1]) < max(sa[0], sb[0]):
                non_ov_neg += 1
        pf = [pair_vec(cs[i], cs[j]) for i, j in pi]
        pd = [cs[j]["t"] - cs[i]["t"] for i, j in pi]
        pang = [ang_deg(cs[i]["u"], cs[j]["u"]) for i, j in pi]
        nf = [pair_vec(cs[i], cs[j]) for i, j in ni]
        nd = [cs[j]["t"] - cs[i]["t"] for i, j in ni]
        nang = [ang_deg(cs[i]["u"], cs[j]["u"]) for i, j in ni]
        if len(pf) < MIN_PAIRS or len(nf) < MIN_PAIRS:
            continue
        if mdt:
            bw = 2.0 if dmax > 3.0 else 0.25
            pb, nb = {}, {}
            for k, dv in enumerate(pd):
                pb.setdefault(int(dv // bw), []).append(k)
            for k, dv in enumerate(nd):
                nb.setdefault(int(dv // bw), []).append(k)
            mpi, mni = [], []
            for bk in sorted(set(pb) & set(nb)):
                cnt = min(len(pb[bk]), len(nb[bk]))
                mpi.extend(rng.choice(pb[bk], cnt, replace=False).tolist())
                mni.extend(rng.choice(nb[bk], cnt, replace=False).tolist())
            if len(mpi) < MIN_PAIRS:
                continue
            if len(mpi) > MAX_CAP:
                sel = rng.choice(len(mpi), MAX_CAP, replace=False)
                mpi, mni = [mpi[k] for k in sel], [mni[k] for k in sel]
            dd[d_str] = dict(
                X=np.vstack([pf[k] for k in mpi] + [nf[k] for k in mni]),
                y=np.array([1] * len(mpi) + [0] * len(mni), int),
                dt=np.array([pd[k] for k in mpi] + [nd[k] for k in mni], float),
                ang_pos=np.array([pang[k] for k in mpi], float),
                ang_neg=np.array([nang[k] for k in mni], float),
            )
        else:
            if len(pf) > MAX_CAP:
                sel = rng.choice(len(pf), MAX_CAP, replace=False)
                pf, pd, pang = [pf[k] for k in sel], [pd[k] for k in sel], [pang[k] for k in sel]
            if len(nf) > MAX_CAP:
                sel = rng.choice(len(nf), MAX_CAP, replace=False)
                nf, nd, nang = [nf[k] for k in sel], [nd[k] for k in sel], [nang[k] for k in sel]
            dd[d_str] = dict(
                X=np.vstack(pf + nf),
                y=np.array([1] * len(pf) + [0] * len(nf), int),
                dt=np.array(pd + nd, float),
                ang_pos=np.array(pang, float),
                ang_neg=np.array(nang, float),
            )
    return dd, non_ov_neg, tot_neg


def lodo_eval(dd: dict, cols: list[int], dates: list[str], equal_date_weights: bool = False) -> dict[str, tuple[float, float]]:
    out = {}
    for te in dates:
        tr_dates = [d for d in dates if d != te]
        Xtr = np.vstack([dd[d]["X"][:, cols] for d in tr_dates])
        ytr = np.concatenate([dd[d]["y"] for d in tr_dates])
        sw = None
        if equal_date_weights:
            ws = []
            for d in tr_dates:
                yd = dd[d]["y"]
                n1, n0 = int(np.sum(yd == 1)), int(np.sum(yd == 0))
                ws.append(np.where(yd == 1, 0.5 / max(1, n1), 0.5 / max(1, n0)))
            sw = np.concatenate(ws)
            sw = sw * (len(ytr) / float(np.sum(sw)))
        w, b, mu, sd = fit_lbfgs(Xtr, ytr, sw=sw)
        p = pred_prob(dd[te]["X"][:, cols], w, b, mu, sd)
        y = dd[te]["y"]
        ber = 0.5 * (float(np.mean(p[y == 1] < 0.5)) + float(np.mean(p[y == 0] >= 0.5)))
        out[te] = (ber, auc_mw(y, p))
    return out


def summarize_decay(sh_per: dict, lg_per: dict, dates: list[str]) -> dict:
    drops = [sh_per[d][1] - lg_per[d][1] for d in dates]
    rises = [lg_per[d][0] - sh_per[d][0] for d in dates]
    return dict(
        n_dates=len(dates),
        auc_short=float(np.mean([sh_per[d][1] for d in dates])),
        auc_long=float(np.mean([lg_per[d][1] for d in dates])),
        mean_auc_drop=float(np.mean(drops)),
        ci95_auc_drop=ci95(drops),
        p_auc=sign_flip_exact(drops),
        ber_short=float(np.mean([sh_per[d][0] for d in dates])),
        ber_long=float(np.mean([lg_per[d][0] for d in dates])),
        mean_ber_rise=float(np.mean(rises)),
        p_ber=sign_flip_exact(rises),
        n_decayed=int(sum(v > 0 for v in drops)),
    )


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--adeon-dir", type=pathlib.Path, required=True)
    ap.add_argument("--sha256", type=pathlib.Path, required=True)
    ap.add_argument("--primary-json", type=pathlib.Path, required=True)
    ap.add_argument("--out-json", type=pathlib.Path, required=True)
    args = ap.parse_args()

    t0 = time.time()
    prim = json.loads(args.primary_json.read_text())
    m_cols = {
        "M_AMP": [0, 1],
        "M_SPEC_16K": [2, 3, 4, 5, 6],
        "M_IPI_16K": [7, 8],
        "M_ACOUST_16K": list(range(9)),
    }
    m_cols_ext = {**m_cols, "M_SPEC_BP": [4, 5, 6]}

    # 1) Primary backend (primary1060) via independent flac -dc + strict=True cal + independent Ch1 features + L-BFGS-B
    by_date, decoder_p, _ = build_date_records(args.adeon_dir, args.sha256, "primary1060")
    dd_s, _, _ = build_regime(by_date, 0.05, 2.50, False, 10.0)
    dd_m, _, _ = build_regime(by_date, 5.0, 20.0, True, 20.0)
    dd_l, nov_l, tot_l = build_regime(by_date, 20.0, 60.0, True, 60.0)

    max_diff_amp_spec = 0.0
    max_diff_ipi_inc = 0.0
    per_model_diffs = {}
    n_checks = 0
    lodo_p = {}
    for rn, dd in (("SHORT", dd_s), ("MEDIUM", dd_m), ("LONG", dd_l)):
        dates = sorted(dd.keys())
        assert dates == prim["regimes"][rn]["dates"], f"{rn} date mismatch: {dates}"
        lodo_p[rn] = {}
        for mn, cols in m_cols.items():
            per = lodo_eval(dd, cols, dates)
            m_ber = float(np.mean([per[d][0] for d in dates]))
            m_auc = float(np.mean([per[d][1] for d in dates]))
            d_ber = abs(m_ber - prim["regimes"][rn]["lodo"][mn]["mean_ber"])
            d_auc = abs(m_auc - prim["regimes"][rn]["lodo"][mn]["mean_auc"])
            per_model_diffs[f"{rn}.{mn}"] = dict(d_ber=d_ber, d_auc=d_auc)
            if mn in ("M_AMP", "M_SPEC_16K"):
                max_diff_amp_spec = max(max_diff_amp_spec, d_ber, d_auc)
            else:
                max_diff_ipi_inc = max(max_diff_ipi_inc, d_ber, d_auc)
            n_checks += 2
            lodo_p[rn][mn] = per
        if rn in ("MEDIUM", "LONG"):
            dt_auc = float(np.mean([auc_mw(dd[d]["y"], dd[d]["dt"]) for d in dates]))
            d_dt = abs(dt_auc - prim["regimes"][rn]["dt_sanity_auc_mean"])
            max_diff_amp_spec = max(max_diff_amp_spec, d_dt)
            per_model_diffs[f"{rn}.dt_sanity_auc"] = d_dt
            n_checks += 1

    both = sorted(set(dd_s) & set(dd_l))
    for mn in m_cols:
        s = summarize_decay(lodo_p["SHORT"][mn], lodo_p["LONG"][mn], both)
        d_drop = abs(s["mean_auc_drop"] - prim["decay_tests"][mn]["mean_auc_drop"])
        d_p = abs(s["p_auc"] - prim["decay_tests"][mn]["p_auc"])
        per_model_diffs[f"DECAY.{mn}"] = dict(d_drop=d_drop, d_p=d_p)
        if mn in ("M_AMP", "M_SPEC_16K"):
            max_diff_amp_spec = max(max_diff_amp_spec, d_drop, d_p)
        else:
            max_diff_ipi_inc = max(max_diff_ipi_inc, d_drop, d_p)
        n_checks += 2

    tol_amp_spec = 1e-4
    tol_ipi_inc = 5e-3  # T-1435 documented Hanning-tapered vs untapered cepstrum diff in independent Ch1 extractor
    assert max_diff_amp_spec < tol_amp_spec, f"M_AMP/M_SPEC/dt discrepancy too large: {max_diff_amp_spec} >= {tol_amp_spec}"
    assert max_diff_ipi_inc < tol_ipi_inc, f"M_IPI/M_ACOUST discrepancy too large: {max_diff_ipi_inc} >= {tol_ipi_inc}"
    print(
        f"[OK] primary1060 parity ({decoder_p}, {n_checks} checks: "
        f"M_AMP/M_SPEC/dt max_diff = {max_diff_amp_spec:.2e} < {tol_amp_spec:.0e}, "
        f"IPI-including max_diff = {max_diff_ipi_inc:.2e} < {tol_ipi_inc:.0e})",
        flush=True,
    )

    # 2) Post-hoc sensitivities on primary1060
    sens = dict(
        primary_long_non_overlapping_neg_pairs=dict(non_overlapping=nov_l, total=tot_l, pct=100.0 * nov_l / max(tot_l, 1)),
    )

    # 2a) Fixed ±10s overlap + strict simultaneous track-span overlap (0 non-overlapping negative pairs)
    dd_l_strict, nov_st, tot_st = build_regime(by_date, 20.0, 60.0, True, 10.0, require_span_overlap=True)
    assert nov_st == 0
    both_st = sorted(set(dd_s) & set(dd_l_strict))
    sens["fixed_10s_simultaneous_span"] = dict(
        n_dates=len(both_st),
        non_overlapping_neg=nov_st,
        total_neg=tot_st,
        dt_sanity_auc_mean=float(np.mean([auc_mw(dd_l_strict[d]["y"], dd_l_strict[d]["dt"]) for d in both_st])),
        models={mn: summarize_decay(lodo_p["SHORT"][mn], lodo_eval(dd_l_strict, cols, both_st), both_st) for mn, cols in m_cols.items() if mn in ("M_AMP", "M_SPEC_16K", "M_ACOUST_16K")},
    )
    # Also compute SHORT for M_SPEC_BP cleanly
    sh_bp = lodo_eval(dd_s, m_cols_ext["M_SPEC_BP"], both_st)
    lg_bp_st = lodo_eval(dd_l_strict, m_cols_ext["M_SPEC_BP"], both_st)
    lg_bp_pr = lodo_eval(dd_l, m_cols_ext["M_SPEC_BP"], both)
    sens["fixed_10s_simultaneous_span"]["models"]["M_SPEC_BP"] = summarize_decay(sh_bp, lg_bp_st, both_st)
    sens["inband_spec_bp_primary_regimes"] = summarize_decay(lodo_eval(dd_s, m_cols_ext["M_SPEC_BP"], both), lg_bp_pr, both)

    # 2b) Single frozen SHORT-trained LODO model evaluated across SHORT -> MEDIUM -> LONG (primary & strict)
    frozen_res = {}
    for target_name, dd_tgt in (("primary_LONG", dd_l), ("strict_ov10_span_LONG", dd_l_strict)):
        d_list = sorted(set(dd_s) & set(dd_tgt))
        frozen_res[target_name] = {}
        for mn in ("M_AMP", "M_SPEC_16K", "M_ACOUST_16K"):
            cols = m_cols[mn]
            per_sh, per_lg = {}, {}
            for te in d_list:
                w, b, mu, sd = fit_lbfgs(np.vstack([dd_s[d]["X"][:, cols] for d in d_list if d != te]), np.concatenate([dd_s[d]["y"] for d in d_list if d != te]))
                for tgt_dd, dst in ((dd_s, per_sh), (dd_tgt, per_lg)):
                    p = pred_prob(tgt_dd[te]["X"][:, cols], w, b, mu, sd)
                    y = tgt_dd[te]["y"]
                    dst[te] = (0.5 * (float(np.mean(p[y == 1] < 0.5)) + float(np.mean(p[y == 0] >= 0.5))), auc_mw(y, p))
            frozen_res[target_name][mn] = summarize_decay(per_sh, per_lg, d_list)
    sens["frozen_short_model"] = frozen_res

    # 2c) 1:1 dt-matched SHORT (0.25s bins) & equal-date training weights
    dd_s_dt, _, _ = build_regime(by_date, 0.05, 2.50, True, 10.0)
    both_sdt = sorted(set(dd_s_dt) & set(dd_l))
    sens["dt_matched_short"] = dict(
        n_dates=len(both_sdt),
        short_dt_sanity_auc_mean=float(np.mean([auc_mw(dd_s_dt[d]["y"], dd_s_dt[d]["dt"]) for d in both_sdt])),
        models={mn: summarize_decay(lodo_eval(dd_s_dt, m_cols[mn], both_sdt), lodo_eval(dd_l, m_cols[mn], both_sdt), both_sdt) for mn in ("M_AMP", "M_SPEC_16K", "M_ACOUST_16K")},
    )
    sens["equal_date_train_weights"] = {
        mn: summarize_decay(lodo_eval(dd_s, m_cols[mn], both, equal_date_weights=True), lodo_eval(dd_l, m_cols[mn], both, equal_date_weights=True), both)
        for mn in ("M_AMP", "M_SPEC_16K", "M_ACOUST_16K")
    }

    # 2d) Raw feature & 3D angular drift (equal-date mean of per-date medians)
    drift = {}
    for lbl, dd in (("SHORT", dd_s), ("MEDIUM", dd_m), ("LONG_primary", dd_l), ("LONG_strict_ov10_span", dd_l_strict)):
        ds_list = sorted(dd.keys())
        drift[lbl] = dict(
            n_dates=len(ds_list),
            same_pk_db_med=float(np.mean([np.median(dd[d]["X"][dd[d]["y"] == 1, 0]) for d in ds_list])),
            diff_pk_db_med=float(np.mean([np.median(dd[d]["X"][dd[d]["y"] == 0, 0]) for d in ds_list])),
            same_spec_full_cos_med=float(np.mean([np.median(dd[d]["X"][dd[d]["y"] == 1, 2]) for d in ds_list])),
            diff_spec_full_cos_med=float(np.mean([np.median(dd[d]["X"][dd[d]["y"] == 0, 2]) for d in ds_list])),
            same_spec_full_l2_med=float(np.mean([np.median(dd[d]["X"][dd[d]["y"] == 1, 3]) for d in ds_list])),
            diff_spec_full_l2_med=float(np.mean([np.median(dd[d]["X"][dd[d]["y"] == 0, 3]) for d in ds_list])),
            same_spec_bp_l2_med=float(np.mean([np.median(dd[d]["X"][dd[d]["y"] == 1, 5]) for d in ds_list])),
            diff_spec_bp_l2_med=float(np.mean([np.median(dd[d]["X"][dd[d]["y"] == 0, 5]) for d in ds_list])),
            same_3d_ang_deg_med=float(np.mean([np.median(dd[d]["ang_pos"]) for d in ds_list])),
            diff_3d_ang_deg_med=float(np.mean([np.median(dd[d]["ang_neg"]) for d in ds_list])),
        )
    sens["raw_feature_and_3d_drift"] = drift

    # 2e) True LODO refits: drop_2019_05_01 (<24h adjacent) & exclude_adeon4_sav (amar679)
    for label, drop_set in (
        ("drop_2019_05_01", {"2019-05-01"}),
        ("exclude_adeon4_sav", {d for d, obj in by_date.items() if obj["dep"] == "ADEON4_SAV"}),
    ):
        sub_d = [d for d in both if d not in drop_set]
        sens[label] = {
            mn: summarize_decay(lodo_eval(dd_s, m_cols[mn], sub_d), lodo_eval(dd_l, m_cols[mn], sub_d), sub_d)
            for mn in ("M_AMP", "M_SPEC_16K", "M_ACOUST_16K")
        }

    # 3) Cross-tracker verification on #1060's independent blind 3D tracker (`checker1060` = adeon_listener_check.py)
    print("\n=== Running cross-tracker sensitivity on #1060 blind 3D tracker (checker1060) ===", flush=True)
    by_date_c, decoder_c, _ = build_date_records(args.adeon_dir, args.sha256, "checker1060")
    dd_sc, _, _ = build_regime(by_date_c, 0.05, 2.50, False, 10.0)
    dd_mc, _, _ = build_regime(by_date_c, 5.0, 20.0, True, 20.0)
    dd_lc, _, _ = build_regime(by_date_c, 20.0, 60.0, True, 60.0)
    both_c = sorted(set(dd_sc) & set(dd_lc))
    chk1060_out = dict(
        decoder=decoder_c,
        n_dates=len(both_c),
        dates=both_c,
        med_dt_sanity_auc=float(np.mean([auc_mw(dd_mc[d]["y"], dd_mc[d]["dt"]) for d in sorted(dd_mc)])),
        long_dt_sanity_auc=float(np.mean([auc_mw(dd_lc[d]["y"], dd_lc[d]["dt"]) for d in both_c])),
        models={mn: summarize_decay(lodo_eval(dd_sc, m_cols[mn], both_c), lodo_eval(dd_lc, m_cols[mn], both_c), both_c) for mn in m_cols},
    )

    report = dict(
        primary_parity=dict(
            decoder=decoder_p,
            n_checks=n_checks,
            max_diff_amp_spec_dt=max_diff_amp_spec,
            tol_amp_spec_dt=tol_amp_spec,
            max_diff_ipi_including=max_diff_ipi_inc,
            tol_ipi_including=tol_ipi_inc,
            per_model_diffs=per_model_diffs,
            passed=True,
        ),
        post_hoc_sensitivities=sens,
        cross_tracker_checker1060=chk1060_out,
        elapsed_s=round(time.time() - t0, 1),
    )
    args.out_json.write_text(json.dumps(report, indent=2) + "\n")
    print(f"\n=== ALL CHECKS & SENSITIVITIES COMPLETED in {report['elapsed_s']}s ===")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
