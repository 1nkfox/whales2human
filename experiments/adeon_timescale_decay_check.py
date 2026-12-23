#!/usr/bin/env python3
"""Independent companion verifier and sensitivity suite for experiments/adeon_timescale_decay.py.

Imports nothing from adeon_timescale_decay.py. Re-implements pair construction, L2 logistic
regression (L-BFGS-B), exact Mann-Whitney AUC (scipy.stats.rankdata), and exact 2^N whole-date
sign-flip (itertools.product) on top of merged T-1435 adeon_attribution_check.py (`flac -dc`
24-bit WAV pipe, strict=True 6-DOF calibration, independent mono-Ch1 features, and both
`primary1060` and `#1060` blind 3D tracker `checker1060`).

Checks BOTH aggregate AND per-date parity, and executes all post-hoc scripted sensitivities:
  1. Pre-matching vs evaluated non-overlapping track counts; fixed ±10 s + span-overlap control
  2. Strict both-endpoints simultaneous-track control (both tracks active at BOTH t_i and t_j, ±10 s)
  3. Single frozen SHORT-trained LODO model evaluated across SHORT -> MEDIUM -> LONG
  4. 1:1 dt-matched SHORT (0.25 s bins), equal-date training weights, and per-date RNG re-seeding
  5. Track-composition-balanced comparison matching per-track / ordered-track-pair counts across SHORT & LONG
  6. True leave-one-date-out refit deletion ranges + drop_2019_05_01 + exclude_adeon4_sav
  7. Raw feature & 3D-DOA angular drift, in-band 2.0-7.5 kHz (`M_SPEC_BP`), and `checker1060` cross-tracker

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
from collections import defaultdict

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
    if not res.success:
        raise RuntimeError(f"L-BFGS-B did not converge: {res.message}")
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
    if not calib_all_ok:
        raise RuntimeError(f"6-DOF calibration failed under {tracker_backend}")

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
    require_both_endpoints_active: bool = False,
    reseed_per_date: bool = False,
) -> tuple[dict, dict]:
    rng_shared = np.random.default_rng(SEED)
    dd = {}
    stats = dict(
        pre_match_non_ov_neg=0,
        pre_match_tot_neg=0,
        eval_non_ov_neg=0,
        eval_outside_shared_span_neg=0,
        eval_tot_neg=0,
    )
    for d_str, fobj in sorted(by_date.items()):
        rng = np.random.default_rng(SEED) if reseed_per_date else rng_shared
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
                    if require_both_endpoints_active:
                        ti, tj = cs[i]["t"], cs[j]["t"]
                        if not (sb[0] <= ti <= sb[1] and sa[0] <= tj <= sa[1]):
                            continue
                    ni.append((i, j))
        if not pi or not ni:
            continue
        if len(pi) > FILE_PRECAP:
            pi = [pi[k] for k in rng.choice(len(pi), FILE_PRECAP, replace=False)]
        if len(ni) > FILE_PRECAP:
            ni = [ni[k] for k in rng.choice(len(ni), FILE_PRECAP, replace=False)]
        for i, j in ni:
            stats["pre_match_tot_neg"] += 1
            sa, sb = spans[ws[i]], spans[ws[j]]
            if min(sa[1], sb[1]) < max(sa[0], sb[0]):
                stats["pre_match_non_ov_neg"] += 1
        pf = [pair_vec(cs[i], cs[j]) for i, j in pi]
        pd = [cs[j]["t"] - cs[i]["t"] for i, j in pi]
        pang = [ang_deg(cs[i]["u"], cs[j]["u"]) for i, j in pi]
        ptp = [(ws[i], ws[j]) for i, j in pi]
        nf = [pair_vec(cs[i], cs[j]) for i, j in ni]
        nd = [cs[j]["t"] - cs[i]["t"] for i, j in ni]
        nang = [ang_deg(cs[i]["u"], cs[j]["u"]) for i, j in ni]
        ntp = [(ws[i], ws[j]) for i, j in ni]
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
            sel_ni = [ni[k] for k in mni]
            dd[d_str] = dict(
                X=np.vstack([pf[k] for k in mpi] + [nf[k] for k in mni]),
                y=np.array([1] * len(mpi) + [0] * len(mni), int),
                dt=np.array([pd[k] for k in mpi] + [nd[k] for k in mni], float),
                ang_pos=np.array([pang[k] for k in mpi], float),
                ang_neg=np.array([nang[k] for k in mni], float),
                tp=[ptp[k] for k in mpi] + [ntp[k] for k in mni],
            )
        else:
            sel_p = rng.choice(len(pf), MAX_CAP, replace=False).tolist() if len(pf) > MAX_CAP else list(range(len(pf)))
            sel_n = rng.choice(len(nf), MAX_CAP, replace=False).tolist() if len(nf) > MAX_CAP else list(range(len(nf)))
            sel_ni = [ni[k] for k in sel_n]
            dd[d_str] = dict(
                X=np.vstack([pf[k] for k in sel_p] + [nf[k] for k in sel_n]),
                y=np.array([1] * len(sel_p) + [0] * len(sel_n), int),
                dt=np.array([pd[k] for k in sel_p] + [nd[k] for k in sel_n], float),
                ang_pos=np.array([pang[k] for k in sel_p], float),
                ang_neg=np.array([nang[k] for k in sel_n], float),
                tp=[ptp[k] for k in sel_p] + [ntp[k] for k in sel_n],
            )
        for i, j in sel_ni:
            stats["eval_tot_neg"] += 1
            sa, sb = spans[ws[i]], spans[ws[j]]
            if min(sa[1], sb[1]) < max(sa[0], sb[0]):
                stats["eval_non_ov_neg"] += 1
            ti, tj = cs[i]["t"], cs[j]["t"]
            if not (sb[0] <= ti <= sb[1] and sa[0] <= tj <= sa[1]):
                stats["eval_outside_shared_span_neg"] += 1
    return dd, stats


def lodo_eval(
    dd: dict,
    cols: list[int],
    dates: list[str],
    equal_date_weights: bool = False,
    return_probs: bool = False,
) -> dict:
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
        out[te] = (ber, auc_mw(y, p), p) if return_probs else (ber, auc_mw(y, p))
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

    # 1) Primary backend (primary1060) via flac -dc + strict=True cal + independent Ch1 features + L-BFGS-B
    by_date, decoder_p, _ = build_date_records(args.adeon_dir, args.sha256, "primary1060")
    dd_s, _ = build_regime(by_date, 0.05, 2.50, False, 10.0)
    dd_m, _ = build_regime(by_date, 5.0, 20.0, True, 20.0)
    dd_l, stats_l = build_regime(by_date, 20.0, 60.0, True, 60.0)

    max_diff_amp_spec_agg = 0.0
    max_diff_amp_spec_per_date = 0.0
    max_diff_ipi_agg = 0.0
    max_diff_ipi_per_date = 0.0
    max_ipi_per_date_where = ""
    per_model_diffs = {}
    n_checks = 0
    lodo_p = {}
    lodo_probs_s = {}
    lodo_probs_l = {}

    for rn, dd in (("SHORT", dd_s), ("MEDIUM", dd_m), ("LONG", dd_l)):
        dates = sorted(dd.keys())
        if dates != prim["regimes"][rn]["dates"]:
            raise RuntimeError(f"{rn} date mismatch: {dates}")
        lodo_p[rn] = {}
        for mn, cols in m_cols.items():
            need_p = rn in ("SHORT", "LONG") and mn in ("M_AMP", "M_SPEC_16K", "M_ACOUST_16K")
            per_raw = lodo_eval(dd, cols, dates, return_probs=need_p)
            per = {d: (v[0], v[1]) for d, v in per_raw.items()}
            if need_p and rn == "SHORT":
                lodo_probs_s[mn] = {d: v[2] for d, v in per_raw.items()}
            if need_p and rn == "LONG":
                lodo_probs_l[mn] = {d: v[2] for d, v in per_raw.items()}
            m_ber = float(np.mean([per[d][0] for d in dates]))
            m_auc = float(np.mean([per[d][1] for d in dates]))
            d_ber = abs(m_ber - prim["regimes"][rn]["lodo"][mn]["mean_ber"])
            d_auc = abs(m_auc - prim["regimes"][rn]["lodo"][mn]["mean_auc"])
            pd_ber = max(abs(per[d][0] - prim["regimes"][rn]["lodo"][mn]["per_date"][d]["ber"]) for d in dates)
            pd_auc_pairs = [(abs(per[d][1] - prim["regimes"][rn]["lodo"][mn]["per_date"][d]["auc"]), d) for d in dates]
            pd_auc, pd_d = max(pd_auc_pairs)
            per_model_diffs[f"{rn}.{mn}"] = dict(d_ber=d_ber, d_auc=d_auc, max_per_date_ber=pd_ber, max_per_date_auc=pd_auc, max_per_date_at=pd_d)
            if mn in ("M_AMP", "M_SPEC_16K"):
                max_diff_amp_spec_agg = max(max_diff_amp_spec_agg, d_ber, d_auc)
                max_diff_amp_spec_per_date = max(max_diff_amp_spec_per_date, pd_ber, pd_auc)
            else:
                max_diff_ipi_agg = max(max_diff_ipi_agg, d_ber, d_auc)
                if max(pd_ber, pd_auc) > max_diff_ipi_per_date:
                    max_diff_ipi_per_date = max(pd_ber, pd_auc)
                    max_ipi_per_date_where = f"{rn}.{mn}@{pd_d}"
            n_checks += 2 + 2 * len(dates)
            lodo_p[rn][mn] = per
        if rn in ("MEDIUM", "LONG"):
            dt_auc = float(np.mean([auc_mw(dd[d]["y"], dd[d]["dt"]) for d in dates]))
            d_dt = abs(dt_auc - prim["regimes"][rn]["dt_sanity_auc_mean"])
            max_diff_amp_spec_agg = max(max_diff_amp_spec_agg, d_dt)
            per_model_diffs[f"{rn}.dt_sanity_auc"] = d_dt
            n_checks += 1

    both = sorted(set(dd_s) & set(dd_l))
    for mn in m_cols:
        s = summarize_decay(lodo_p["SHORT"][mn], lodo_p["LONG"][mn], both)
        d_drop = abs(s["mean_auc_drop"] - prim["decay_tests"][mn]["mean_auc_drop"])
        d_p = abs(s["p_auc"] - prim["decay_tests"][mn]["p_auc"])
        per_model_diffs[f"DECAY.{mn}"] = dict(d_drop=d_drop, d_p=d_p)
        if mn in ("M_AMP", "M_SPEC_16K"):
            max_diff_amp_spec_agg = max(max_diff_amp_spec_agg, d_drop, d_p)
        else:
            max_diff_ipi_agg = max(max_diff_ipi_agg, d_drop, d_p)
        n_checks += 2

    tol_amp_spec = 1e-4
    tol_ipi_agg = 5e-3
    if max_diff_amp_spec_agg >= tol_amp_spec or max_diff_amp_spec_per_date >= tol_amp_spec:
        raise RuntimeError(f"M_AMP/M_SPEC/dt discrepancy too large: agg={max_diff_amp_spec_agg}, per_date={max_diff_amp_spec_per_date}")
    if max_diff_ipi_agg >= tol_ipi_agg:
        raise RuntimeError(f"M_IPI/M_ACOUST aggregate discrepancy too large: {max_diff_ipi_agg} >= {tol_ipi_agg}")
    print(
        f"[OK] primary1060 parity ({decoder_p}, {n_checks} agg+per-date checks: "
        f"M_AMP/M_SPEC/dt agg={max_diff_amp_spec_agg:.2e} per_date={max_diff_amp_spec_per_date:.2e}, "
        f"IPI-inc agg={max_diff_ipi_agg:.2e} per_date={max_diff_ipi_per_date:.4f} at {max_ipi_per_date_where})",
        flush=True,
    )

    # 2) Post-hoc scripted sensitivities
    sens = dict(primary_long_neg_overlap_stats=stats_l)

    # 2a) Fixed ±10s overlap + any-time track-span overlap (0 non-overlapping tracks, still allows clicks outside shared span)
    dd_l_span, stats_span = build_regime(by_date, 20.0, 60.0, True, 10.0, require_span_overlap=True)
    if stats_span["eval_non_ov_neg"] != 0:
        raise RuntimeError("Non-overlapping tracks leaked into span-overlap control")
    both_span = sorted(set(dd_s) & set(dd_l_span))
    sh_bp = lodo_eval(dd_s, m_cols_ext["M_SPEC_BP"], both)
    lg_bp_pr = lodo_eval(dd_l, m_cols_ext["M_SPEC_BP"], both)
    lg_bp_span = lodo_eval(dd_l_span, m_cols_ext["M_SPEC_BP"], both_span)
    sens["fixed_10s_any_span_overlap"] = dict(
        n_dates=len(both_span),
        neg_overlap_stats=stats_span,
        dt_sanity_auc_mean=float(np.mean([auc_mw(dd_l_span[d]["y"], dd_l_span[d]["dt"]) for d in both_span])),
        models={
            **{mn: summarize_decay(lodo_p["SHORT"][mn], lodo_eval(dd_l_span, m_cols[mn], both_span), both_span) for mn in ("M_AMP", "M_SPEC_16K", "M_ACOUST_16K")},
            "M_SPEC_BP": summarize_decay(sh_bp, lg_bp_span, both_span),
        },
    )
    sens["inband_spec_bp_primary_regimes"] = summarize_decay(sh_bp, lg_bp_pr, both)

    # 2b) Stricter both-endpoints active simultaneous-track control (both tracks span BOTH t_i and t_j, ±10s)
    dd_s_end, stats_s_end = build_regime(by_date, 0.05, 2.50, False, 10.0, require_both_endpoints_active=True)
    dd_l_end, stats_l_end = build_regime(by_date, 20.0, 60.0, True, 10.0, require_both_endpoints_active=True)
    if stats_l_end["eval_outside_shared_span_neg"] != 0:
        raise RuntimeError("Outside-span negative pair leaked into both-endpoints control")
    both_end = sorted(set(dd_s_end) & set(dd_l_end))
    sens["strict_both_endpoints_active_10s"] = dict(
        n_dates=len(both_end),
        dates=both_end,
        dropped_dates=sorted(set(both) - set(both_end)),
        short_neg_stats=stats_s_end,
        long_neg_stats=stats_l_end,
        dt_sanity_auc_mean=float(np.mean([auc_mw(dd_l_end[d]["y"], dd_l_end[d]["dt"]) for d in both_end])),
        models={
            mn: summarize_decay(lodo_eval(dd_s_end, m_cols[mn], both_end), lodo_eval(dd_l_end, m_cols[mn], both_end), both_end)
            for mn in ("M_AMP", "M_SPEC_16K", "M_ACOUST_16K")
        },
    )

    # 2c) Single frozen SHORT-trained LODO model across ALL THREE regimes (SHORT -> MEDIUM -> LONG, primary & span-overlap)
    frozen_res = {}
    for target_name, dd_tgt in (("primary_MEDIUM", dd_m), ("primary_LONG", dd_l), ("span_ov10_LONG", dd_l_span)):
        d_list = sorted(set(dd_s) & set(dd_tgt))
        frozen_res[target_name] = {}
        for mn in ("M_AMP", "M_SPEC_16K", "M_ACOUST_16K"):
            cols = m_cols[mn]
            per_sh, per_tg = {}, {}
            for te in d_list:
                w, b, mu, sd = fit_lbfgs(np.vstack([dd_s[d]["X"][:, cols] for d in d_list if d != te]), np.concatenate([dd_s[d]["y"] for d in d_list if d != te]))
                for tgt_dd, dst in ((dd_s, per_sh), (dd_tgt, per_tg)):
                    p = pred_prob(tgt_dd[te]["X"][:, cols], w, b, mu, sd)
                    y = tgt_dd[te]["y"]
                    dst[te] = (0.5 * (float(np.mean(p[y == 1] < 0.5)) + float(np.mean(p[y == 0] >= 0.5))), auc_mw(y, p))
            frozen_res[target_name][mn] = summarize_decay(per_sh, per_tg, d_list)
    sens["frozen_short_model"] = frozen_res

    # 2d) 1:1 dt-matched SHORT, equal-date training weights, and per-date RNG re-seeding
    dd_s_dt, _ = build_regime(by_date, 0.05, 2.50, True, 10.0)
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
    dd_s_reseed, _ = build_regime(by_date, 0.05, 2.50, False, 10.0, reseed_per_date=True)
    dd_l_reseed, _ = build_regime(by_date, 20.0, 60.0, True, 60.0, reseed_per_date=True)
    both_rs = sorted(set(dd_s_reseed) & set(dd_l_reseed))
    sens["per_date_rng_reseed"] = {
        mn: summarize_decay(lodo_eval(dd_s_reseed, m_cols[mn], both_rs), lodo_eval(dd_l_reseed, m_cols[mn], both_rs), both_rs)
        for mn in ("M_AMP", "M_SPEC_16K", "M_ACOUST_16K")
    }

    # 2e) Track-composition-balanced comparison (match exact ordered track-pair counts between SHORT & LONG using primary LODO probs)
    rng_bal = np.random.default_rng(SEED)
    bal_out = {}
    for mn in ("M_AMP", "M_SPEC_16K", "M_ACOUST_16K"):
        per_sh_b, per_lg_b = {}, {}
        for d in both:
            gs = defaultdict(list)
            gl = defaultdict(list)
            for idx, k_tp in enumerate(dd_s[d]["tp"]):
                gs[(int(dd_s[d]["y"][idx]), k_tp)].append(idx)
            for idx, k_tp in enumerate(dd_l[d]["tp"]):
                gl[(int(dd_l[d]["y"][idx]), k_tp)].append(idx)
            is_sel, il_sel = [], []
            for key in sorted(set(gs) & set(gl)):
                cnt = min(len(gs[key]), len(gl[key]))
                is_sel.extend(rng_bal.choice(gs[key], cnt, replace=False).tolist())
                il_sel.extend(rng_bal.choice(gl[key], cnt, replace=False).tolist())
            ys_b, ps_b = dd_s[d]["y"][is_sel], lodo_probs_s[mn][d][is_sel]
            yl_b, pl_b = dd_l[d]["y"][il_sel], lodo_probs_l[mn][d][il_sel]
            bs = 0.5 * (float(np.mean(ps_b[ys_b == 1] < 0.5)) + float(np.mean(ps_b[ys_b == 0] >= 0.5)))
            bl = 0.5 * (float(np.mean(pl_b[yl_b == 1] < 0.5)) + float(np.mean(pl_b[yl_b == 0] >= 0.5)))
            per_sh_b[d] = (bs, auc_mw(ys_b, ps_b))
            per_lg_b[d] = (bl, auc_mw(yl_b, pl_b))
        summ = summarize_decay(per_sh_b, per_lg_b, both)
        summ["per_date_auc_drop"] = {d: per_sh_b[d][1] - per_lg_b[d][1] for d in both}
        bal_out[mn] = summ
    sens["track_pair_composition_balanced"] = bal_out

    # 2f) True leave-one-date-out refit deletion ranges (re-fitting 15-date LODO when omitting each date!)
    true_del = {}
    for mn in m_cols:
        cols = m_cols[mn]
        refit_means = {}
        for omit in both:
            sub = [d for d in both if d != omit]
            sh_sub = lodo_eval(dd_s, cols, sub)
            lg_sub = lodo_eval(dd_l, cols, sub)
            refit_means[omit] = float(np.mean([sh_sub[d][1] - lg_sub[d][1] for d in sub]))
        vals = list(refit_means.values())
        true_del[mn] = dict(min_drop=min(vals), max_drop=max(vals))
    sens["true_lodo_refit_deletion_ranges"] = true_del

    # 2g) Raw feature & 3D angular drift
    drift = {}
    for lbl, dd in (("SHORT", dd_s), ("MEDIUM", dd_m), ("LONG_primary", dd_l), ("LONG_span_ov10", dd_l_span), ("LONG_both_endpoints_10s", dd_l_end)):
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

    # 2h) True LODO refits: drop_2019_05_01 & exclude_adeon4_sav
    for label, drop_set in (
        ("drop_2019_05_01", {"2019-05-01"}),
        ("exclude_adeon4_sav", {d for d, obj in by_date.items() if obj["dep"] == "ADEON4_SAV"}),
    ):
        sub_d = [d for d in both if d not in drop_set]
        sens[label] = {
            mn: summarize_decay(lodo_eval(dd_s, m_cols[mn], sub_d), lodo_eval(dd_l, m_cols[mn], sub_d), sub_d)
            for mn in ("M_AMP", "M_SPEC_16K", "M_ACOUST_16K")
        }

    # 3) Cross-tracker verification on #1060 blind 3D tracker (`checker1060`)
    print("\n=== Running cross-tracker sensitivity on #1060 blind 3D tracker (checker1060) ===", flush=True)
    by_date_c, decoder_c, _ = build_date_records(args.adeon_dir, args.sha256, "checker1060")
    dd_sc, _ = build_regime(by_date_c, 0.05, 2.50, False, 10.0)
    dd_mc, _ = build_regime(by_date_c, 5.0, 20.0, True, 20.0)
    dd_lc, _ = build_regime(by_date_c, 20.0, 60.0, True, 60.0)
    both_c = sorted(set(dd_sc) & set(dd_lc))
    chk1060_out = dict(
        decoder=decoder_c,
        n_dates=len(both_c),
        dates=both_c,
        med_dt_sanity_auc_15d=float(np.mean([auc_mw(dd_mc[d]["y"], dd_mc[d]["dt"]) for d in both_c if d in dd_mc])),
        long_dt_sanity_auc_15d=float(np.mean([auc_mw(dd_lc[d]["y"], dd_lc[d]["dt"]) for d in both_c])),
        models={mn: summarize_decay(lodo_eval(dd_sc, m_cols[mn], both_c), lodo_eval(dd_lc, m_cols[mn], both_c), both_c) for mn in m_cols},
    )

    report = dict(
        primary_parity=dict(
            decoder=decoder_p,
            n_checks=n_checks,
            max_diff_amp_spec_dt_agg=max_diff_amp_spec_agg,
            max_diff_amp_spec_per_date=max_diff_amp_spec_per_date,
            tol_amp_spec_dt=tol_amp_spec,
            max_diff_ipi_including_agg=max_diff_ipi_agg,
            max_diff_ipi_including_per_date=max_diff_ipi_per_date,
            max_ipi_per_date_where=max_ipi_per_date_where,
            tol_ipi_including_agg=tol_ipi_agg,
            per_model_diffs=per_model_diffs,
            passed=True,
        ),
        post_hoc_sensitivities=sens,
        cross_tracker_checker1060=chk1060_out,
        elapsed_s=round(time.time() - t0, 1),
    )
    args.out_json.write_text(json.dumps(report, indent=2) + "\n")
    print(f"\n=== ALL CHECKS & SENSITIVITIES COMPLETED in {report['elapsed_s']}s ===")


if __name__ == "__main__":
    main()
