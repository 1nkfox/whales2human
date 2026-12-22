#!/usr/bin/env python3
"""Fast (<5 s) offline replay of T-1425 DCLDE 2015 (SDCLDE15) pace-coupling scores.

Reads only the committed derived TSV tables (no raw audio or network access required).
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path

import numpy as np

RIDGE_LAMBDA = 1.0
MIN_ROWS_PER_DATE = 10
N_BOOT = 2000
SEED = 20261222


def fit_ridge_std(X_tr: np.ndarray, y_tr: np.ndarray, X_te: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    mu_y = float(np.mean(y_tr))
    mu_x = np.mean(X_tr, axis=0)
    sd_x = np.std(X_tr, axis=0)
    sd_x = np.where(sd_x < 1e-12, 1.0, sd_x)
    Xs = (X_tr - mu_x) / sd_x
    Xt = (X_te - mu_x) / sd_x
    w = np.linalg.solve(Xs.T @ Xs + RIDGE_LAMBDA * np.eye(Xs.shape[1]), Xs.T @ (y_tr - mu_y))
    return mu_y + Xt @ w, w


def lodo_score(rows: list[dict], cue_col: str) -> dict:
    by_date: dict[str, list[dict]] = {}
    for r in rows:
        by_date.setdefault(r["date_utc"], []).append(r)
    dates = sorted(d for d, rs in by_date.items() if len(rs) >= MIN_ROWS_PER_DATE)
    if len(dates) < 2:
        return {"dates": len(dates), "rows": 0, "mse_base": float("nan"), "mse_full": float("nan"), "dmse": float("nan"), "rel": float("nan"), "pos_beta": 0, "by_date": {}}
    per_date = {}
    pos_beta = 0
    total = 0
    for td in dates:
        tr = [r for d in dates if d != td for r in by_date[d]]
        te = by_date[td]
        Xb_tr = np.array([[float(r["dlog_ici_B_prev"]), float(r["log_ici_B_prev"])] for r in tr])
        Xb_te = np.array([[float(r["dlog_ici_B_prev"]), float(r["log_ici_B_prev"])] for r in te])
        Xf_tr = np.array([[float(r["dlog_ici_B_prev"]), float(r["log_ici_B_prev"]), float(r[cue_col])] for r in tr])
        Xf_te = np.array([[float(r["dlog_ici_B_prev"]), float(r["log_ici_B_prev"]), float(r[cue_col])] for r in te])
        y_tr = np.array([float(r["dlog_ici_B_next"]) for r in tr])
        y_te = np.array([float(r["dlog_ici_B_next"]) for r in te])
        pb, _ = fit_ridge_std(Xb_tr, y_tr, Xb_te)
        pf, wf = fit_ridge_std(Xf_tr, y_tr, Xf_te)
        mb = float(np.mean((y_te - pb) ** 2))
        mf = float(np.mean((y_te - pf) ** 2))
        if wf[2] > 0:
            pos_beta += 1
        per_date[td] = {"n": len(te), "site": te[0]["site"], "mse_base": mb, "mse_full": mf, "dmse": mb - mf, "beta_cue": float(wf[2])}
        total += len(te)
    mb_all = float(np.mean([v["mse_base"] for v in per_date.values()]))
    mf_all = float(np.mean([v["mse_full"] for v in per_date.values()]))
    dmse = mb_all - mf_all
    return {"dates": len(dates), "rows": total, "mse_base": mb_all, "mse_full": mf_all, "dmse": dmse, "rel": dmse / mb_all if mb_all > 0 else float("nan"), "pos_beta": pos_beta, "by_date": per_date}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", default="experiments/dclde15-pace-coupling-rows.tsv")
    ap.add_argument("--json-out", default="")
    args = ap.parse_args()

    with open(args.rows, newline="") as f:
        all_rows = list(csv.DictReader(f, delimiter="\t"))

    report = {}
    for split in ("DEV", "EVAL"):
        ab = [r for r in all_rows if r["split"] == split and r["direction"] == "A_to_B"]
        ba = [r for r in all_rows if r["split"] == split and r["direction"] == "B_to_A"]
        prim = [r for r in ab if int(r["echo_veto_6"]) == 0]
        strict = [r for r in ab if int(r["echo_veto_4"]) == 0]
        ipi = [r for r in prim if r["delta_ipi_ms"] != "" and float(r["delta_ipi_ms"]) >= 0.3]
        matched = [r for r in prim if int(r["has_future_cue"]) == 1]
        ba_nv = [r for r in ba if int(r["echo_veto_6"]) == 0]

        s_prim = lodo_score(prim, "dlog_ici_A_prev")
        s_fwd = lodo_score(matched, "dlog_ici_A_prev")
        s_fut = lodo_score(matched, "dlog_ici_A_future")
        s_noveto = lodo_score(ab, "dlog_ici_A_prev")
        s_strict = lodo_score(strict, "dlog_ici_A_prev")
        s_ipi = lodo_score(ipi, "dlog_ici_A_prev")
        s_ba = lodo_score(ba_nv, "dlog_ici_A_prev")

        dom_date, dom_drop = "", float("nan")
        ci95 = [float("nan"), float("nan")]
        if s_prim["by_date"]:
            dom_date = max(s_prim["by_date"], key=lambda d: s_prim["by_date"][d]["n"])
            rem = [v["dmse"] for d, v in s_prim["by_date"].items() if d != dom_date]
            if rem:
                dom_drop = float(np.mean(rem))
            rng = np.random.default_rng(SEED)
            vals = np.array([v["dmse"] for v in s_prim["by_date"].values()])
            boots = np.mean(vals[rng.integers(0, len(vals), size=(N_BOOT, len(vals)))], axis=1)
            ci95 = [float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))]

        report[split] = {
            "primary": s_prim,
            "matched_fwd": {k: v for k, v in s_fwd.items() if k != "by_date"},
            "matched_future": {k: v for k, v in s_fut.items() if k != "by_date"},
            "dom_date": dom_date,
            "dom_drop_dmse": dom_drop,
            "boot_ci95": ci95,
            "no_veto": {k: v for k, v in s_noveto.items() if k != "by_date"},
            "strict_veto_4": {k: v for k, v in s_strict.items() if k != "by_date"},
            "ipi_sep_03ms": {k: v for k, v in s_ipi.items() if k != "by_date"},
            "reverse_B_to_A": {k: v for k, v in s_ba.items() if k != "by_date"},
        }
        print(f"=== {split} OFFLINE REPLAY ===")
        print(f"  Primary (A->B, echo_veto_6=0): dates={s_prim['dates']} rows={s_prim['rows']} MSE_base={s_prim['mse_base']:.6f} MSE_full={s_prim['mse_full']:.6f} dMSE={s_prim['dmse']:.6f} rel={s_prim['rel']:.4f} pos_beta={s_prim['pos_beta']}/{s_prim['dates']}")
        print(f"  Matched future placebo: fwd_dMSE={s_fwd['dmse']:.6f} vs future_dMSE={s_fut['dmse']:.6f} (n={s_fwd['rows']}, dates={s_fwd['dates']})")
        print(f"  Dominant-date drop ({dom_date}): dMSE={dom_drop:.6f} | boot_ci95=[{ci95[0]:.6f}, {ci95[1]:.6f}]")
        print(f"  Sensitivities: no_veto={s_noveto['dmse']:.6f} ({s_noveto['dates']}d/{s_noveto['rows']}r) | strict4={s_strict['dmse']:.6f} ({s_strict['dates']}d/{s_strict['rows']}r) | ipi>=0.3={s_ipi['dmse']:.6f} ({s_ipi['dates']}d/{s_ipi['rows']}r) | B->A={s_ba['dmse']:.6f} ({s_ba['dates']}d/{s_ba['rows']}r)")
        for d, v in sorted(s_prim["by_date"].items()):
            print(f"    {d} ({v['site']}): n={v['n']} base={v['mse_base']:.6f} full={v['mse_full']:.6f} dMSE={v['dmse']:+.6f} beta={v['beta_cue']:+.6f}")

    if args.json_out:
        Path(args.json_out).write_text(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
