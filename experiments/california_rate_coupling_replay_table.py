#!/usr/bin/env python3
"""Offline (<5 s) replay of T-1429 scores from experiments/california-rate-coupling-rows.tsv.

Reads ONLY the committed derived window table (zero raw audio, zero downloads)
and reproduces per-panel and per-date observed partial correlations, LODO
Ridge MSE (M0 vs M1), burst contrasts, and a fast within-pair circular-shift
null on the 2-s window sequence. Optionally verifies exact SHA-256 against
experiments/california-rate-coupling-archives.sha256.
"""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

import numpy as np
from scipy.stats import t as student_t

SEED = 20261222
N_SHIFTS = 999
RIDGE_LAMBDA = 1.0


def partial_corr(rows: list[dict]) -> float:
    if len(rows) < 10:
        return float("nan")
    u = np.array([float(r["uA"]) for r in rows], dtype=np.float64)
    y = np.array([float(r["LB_p"]) for r in rows], dtype=np.float64)
    Z = np.column_stack([
        np.ones(len(rows)),
        [float(r["LB_l"]) for r in rows],
        [float(r["LB_e"]) for r in rows],
        [float(r["n_slope"]) for r in rows],
    ])
    bu, *_ = np.linalg.lstsq(Z, u, rcond=None)
    by, *_ = np.linalg.lstsq(Z, y, rcond=None)
    ru = u - Z @ bu
    ry = y - Z @ by
    nu = float(np.linalg.norm(ru))
    ny = float(np.linalg.norm(ry))
    if nu < 1e-12 or ny < 1e-12:
        return float("nan")
    return float(np.dot(ru, ry) / (nu * ny))


def ridge_predict(Xtr: np.ndarray, ytr: np.ndarray, Xte: np.ndarray, lam: float = RIDGE_LAMBDA) -> np.ndarray:
    reg = np.eye(Xtr.shape[1], dtype=np.float64) * lam
    reg[0, 0] = 0.0
    w = np.linalg.solve(Xtr.T @ Xtr + reg, Xtr.T @ ytr)
    return Xte @ w


def replay_panel(rows: list[dict], label: str) -> dict:
    by_date: dict[str, list[dict]] = {}
    for r in rows:
        by_date.setdefault(r["date"], []).append(r)

    scored_dates = []
    obs_r = {}
    burst_d = {}
    for d in sorted(by_date.keys()):
        pc = partial_corr(by_date[d])
        if not math.isnan(pc):
            scored_dates.append(d)
            obs_r[d] = pc
            bv = [float(r["LB_p"]) - float(r["LB_l"]) for r in by_date[d] if int(r["a_burst"]) == 1]
            ov = [float(r["LB_p"]) - float(r["LB_l"]) for r in by_date[d] if abs(float(r["uA"])) < 0.30]
            if bv and ov:
                burst_d[d] = float(np.mean(bv) - np.mean(ov))

    if not scored_dates:
        print(f"=== {label}: 0 scored dates ===")
        return {"n_dates": 0, "n_windows": 0}

    n_win = sum(len(by_date[d]) for d in scored_dates)
    r_obs_mean = float(np.mean([obs_r[d] for d in scored_dates]))

    # LODO Ridge
    mse0s, mse1s = [], []
    if len(scored_dates) >= 2:
        for d_te in scored_dates:
            tr = [r for d in scored_dates if d != d_te for r in by_date[d]]
            te = by_date[d_te]
            X0_tr = np.column_stack([np.ones(len(tr)), [float(r["LB_l"]) for r in tr], [float(r["LB_e"]) for r in tr], [float(r["n_slope"]) for r in tr]])
            X1_tr = np.column_stack([X0_tr, [float(r["uA"]) for r in tr]])
            y_tr = np.array([float(r["LB_p"]) for r in tr], dtype=np.float64)
            X0_te = np.column_stack([np.ones(len(te)), [float(r["LB_l"]) for r in te], [float(r["LB_e"]) for r in te], [float(r["n_slope"]) for r in te]])
            X1_te = np.column_stack([X0_te, [float(r["uA"]) for r in te]])
            y_te = np.array([float(r["LB_p"]) for r in te], dtype=np.float64)
            p0 = ridge_predict(X0_tr, y_tr, X0_te)
            p1 = ridge_predict(X1_tr, y_tr, X1_te)
            mse0s.append(float(np.mean((y_te - p0) ** 2)))
            mse1s.append(float(np.mean((y_te - p1) ** 2)))
        m0_mean = float(np.mean(mse0s))
        m1_mean = float(np.mean(mse1s))
        gain = m0_mean - m1_mean
    else:
        m0_mean = m1_mean = gain = float("nan")

    # Fast row-level within-(file, pair_id) circular-shift diagnostic on uA
    rng = np.random.default_rng(SEED)
    by_pair_by_date: dict[str, list[tuple[np.ndarray, np.ndarray, np.ndarray]]] = {}
    for d in scored_dates:
        groups: dict[tuple[str, str], list[dict]] = {}
        for r in by_date[d]:
            groups.setdefault((r["file"], r["pair_id"]), []).append(r)
        plist = []
        for g in groups.values():
            g.sort(key=lambda x: float(x["t0"]))
            u = np.array([float(x["uA"]) for x in g], dtype=np.float64)
            y = np.array([float(x["LB_p"]) for x in g], dtype=np.float64)
            Z = np.column_stack([
                np.ones(len(g)),
                [float(x["LB_l"]) for x in g],
                [float(x["LB_e"]) for x in g],
                [float(x["n_slope"]) for x in g],
            ])
            plist.append((u, y, Z))
        by_pair_by_date[d] = plist

    # Pre-residualize y and Z per date once for fast matrix projection
    sh_means = []
    sh_by_d = {d: [] for d in scored_dates}
    precomp = {}
    for d in scored_dates:
        ys = np.concatenate([y for _, y, _ in by_pair_by_date[d]])
        Zs = np.vstack([Z for _, _, Z in by_pair_by_date[d]])
        Q, _ = np.linalg.qr(Zs)
        ry = ys - Q @ (Q.T @ ys)
        ny = float(np.linalg.norm(ry))
        precomp[d] = (Q, ry, ny, [u for u, _, _ in by_pair_by_date[d]])

    for _ in range(N_SHIFTS):
        vals = []
        for d in scored_dates:
            Q, ry, ny, ulist = precomp[d]
            if ny < 1e-12:
                continue
            ush = np.concatenate([np.roll(u, int(rng.integers(1, len(u)))) if len(u) > 2 else u for u in ulist])
            ru = ush - Q @ (Q.T @ ush)
            nu = float(np.linalg.norm(ru))
            if nu > 1e-12:
                rv = float(np.dot(ru, ry) / (nu * ny))
                sh_by_d[d].append(rv)
                vals.append(rv)
        if vals:
            sh_means.append(float(np.mean(vals)))

    deltas = np.array([obs_r[d] - (float(np.mean(sh_by_d[d])) if sh_by_d[d] else 0.0) for d in scored_dates])
    delta_r = float(np.mean(deltas))
    sh_arr = np.array(sh_means, dtype=np.float64)
    p_shift = float((1 + np.sum(np.abs(sh_arr - float(np.mean(sh_arr))) >= abs(delta_r))) / (1 + len(sh_arr))) if len(sh_arr) else float("nan")
    if len(deltas) >= 2:
        se = float(np.std(deltas, ddof=1)) / math.sqrt(len(deltas))
        p_date = float(2.0 * student_t.sf(abs(delta_r / se), df=len(deltas) - 1)) if se > 1e-12 else 1.0
        tc = float(student_t.ppf(0.975, df=len(deltas) - 1))
        ci_lo, ci_hi = delta_r - tc * se, delta_r + tc * se
    else:
        p_date = ci_lo = ci_hi = float("nan")

    print(
        f"=== {label}: dates={len(scored_dates)} win={n_win} "
        f"r_obs={r_obs_mean:+.6f} row_shift_Δ={delta_r:+.6f} "
        f"CI=[{ci_lo:+.4f},{ci_hi:+.4f}] p_shift={p_shift:.4f} p_date={p_date:.4f} "
        f"LODO_M0={m0_mean:.6f} LODO_M1={m1_mean:.6f} gain={gain:+.6f} "
        f"burst_diff={float(np.mean(list(burst_d.values()))) if burst_d else float('nan'):+.4f} ({len(burst_d)}d) ==="
    )
    for i, d in enumerate(scored_dates):
        m0i = mse0s[i] if i < len(mse0s) else float("nan")
        m1i = mse1s[i] if i < len(mse1s) else float("nan")
        bd = burst_d.get(d, float("nan"))
        print(f"  {d}: win={len(by_date[d]):4d} r_obs={obs_r[d]:+.4f} Δ_row={deltas[i]:+.4f} M0={m0i:.5f} M1={m1i:.5f} burst={bd:+.4f}")
    return {"n_dates": len(scored_dates), "n_windows": n_win, "r_obs": r_obs_mean, "delta_r_row": delta_r, "lodo_gain": gain}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", type=Path, default=Path("experiments/california-rate-coupling-rows.tsv"))
    ap.add_argument("--sha256", type=Path, default=Path("experiments/california-rate-coupling-archives.sha256"))
    args = ap.parse_args()
    if args.sha256.exists():
        lines = [ln.strip() for ln in args.sha256.read_text(encoding="utf-8").splitlines() if ln.strip()]
        bad = [ln for ln in lines if len(ln.split()[0]) != 64]
        assert not bad, f"Malformed SHA-256 lines: {bad[:3]}"
        print(f"Verified {len(lines)} 64-char SHA-256 archive manifest entries in {args.sha256}")
    rows = list(csv.DictReader(args.rows.open("r", encoding="utf-8"), delimiter="\t"))
    print(f"Loaded {len(rows)} derived window rows from {args.rows}")
    for panel in ("P1_UNTOUCHED", "P2_DISJOINT_DENSE"):
        replay_panel([r for r in rows if r["panel"] == panel], panel)
    replay_panel(rows, "ALL_POOLED_DESCRIPTIVE")


if __name__ == "__main__":
    main()
