#!/usr/bin/env python3
"""Fast (<5 s) offline replay reproducing all scores from wearer-physics-rows.tsv.

Reads only the committed derived feature table (experiments/wearer-physics-rows.tsv)
and verifies all archive SHA-256 manifest formatting (64-hex entries) without
re-downloading audio or needing external datasets.
"""
from __future__ import annotations

import argparse
import csv
import math
import re
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

PHYS_COLS = ["env_coh", "wav_coh", "ipi_mad_log", "acf_peak", "d2m_db", "p0_share"]
BASE_REL_COLS = ["rel_level_db", "snr_db"]


def _flt(row: dict[str, str], key: str) -> float:
    return float(row[key]) if row[key] != "" else float("nan")


def _fit_logreg(X: np.ndarray, y: np.ndarray, reg: float = 1.0) -> tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    mu = np.mean(X, axis=0)
    sd = np.std(X, axis=0)
    sd = np.where(sd > 1e-12, sd, 1.0)
    Xs = (X - mu) / sd
    d = Xs.shape[1]

    def obj(params: np.ndarray) -> tuple[float, np.ndarray]:
        w, b = params[:d], params[d]
        z = np.clip(Xs @ w + b, -30.0, 30.0)
        p = 1.0 / (1.0 + np.exp(-z))
        nll = float(np.sum(np.logaddexp(0.0, z) - y * z) + 0.5 * reg * np.dot(w, w))
        diff = p - y
        return nll, np.append(Xs.T @ diff + reg * w, float(np.sum(diff)))

    res = minimize(obj, np.zeros(d + 1), jac=True, method="L-BFGS-B")
    return mu, sd, res.x[:d], float(res.x[d])


def _pred(model: tuple[np.ndarray, np.ndarray, np.ndarray, float], X: np.ndarray) -> np.ndarray:
    mu, sd, w, b = model
    z = np.clip(((X - mu) / sd) @ w + b, -30.0, 30.0)
    return 1.0 / (1.0 + np.exp(-z))


def _auc(y: np.ndarray, s: np.ndarray) -> float:
    y = np.asarray(y, dtype=int)
    s = np.asarray(s, dtype=np.float64)
    np_ = int(np.sum(y == 1))
    nn_ = int(np.sum(y == 0))
    if np_ == 0 or nn_ == 0:
        return float("nan")
    order = np.argsort(s, kind="mergesort")
    ranks = np.empty(len(s), dtype=np.float64)
    i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and s[order[j + 1]] == s[order[i]]:
            j += 1
        r = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = r
        i = j + 1
    return float((np.sum(ranks[y == 1]) - np_ * (np_ + 1) / 2.0) / (np_ * nn_))


def _ll_bits(y: np.ndarray, p: np.ndarray) -> float:
    p = np.clip(np.asarray(p, dtype=np.float64), 1e-6, 1.0 - 1e-6)
    y = np.asarray(y, dtype=np.float64)
    return float(-np.mean(y * np.log2(p) + (1.0 - y) * np.log2(1.0 - p)))


def _brier(y: np.ndarray, p: np.ndarray) -> float:
    return float(np.mean((np.asarray(p) - np.asarray(y)) ** 2))


def _ba(y: np.ndarray, p: np.ndarray) -> float:
    y = np.asarray(y, dtype=int)
    pred = (np.asarray(p) >= 0.5).astype(int)
    if not np.any(y == 1) or not np.any(y == 0):
        return float("nan")
    return 0.5 * (float(np.mean(pred[y == 1] == 1)) + float(np.mean(pred[y == 0] == 0)))


def _ece10(y: np.ndarray, p: np.ndarray) -> float:
    y = np.asarray(y, dtype=np.float64)
    p = np.asarray(p, dtype=np.float64)
    n = len(y)
    if n == 0:
        return float("nan")
    tot = 0.0
    for b in range(10):
        lo, hi = b / 10.0, (b + 1) / 10.0
        m = (p >= lo) & (p <= hi if b == 9 else p < hi)
        if np.any(m):
            tot += (np.sum(m) / n) * abs(float(np.mean(y[m])) - float(np.mean(p[m])))
    return float(tot)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tsv", type=Path, default=Path("experiments/wearer-physics-rows.tsv"))
    ap.add_argument("--sha", type=Path, default=Path("experiments/wearer-physics-archives.sha256"))
    args = ap.parse_args()

    # Check manifest integrity
    sha_lines = [ln.strip() for ln in args.sha.read_text(encoding="utf-8").splitlines() if ln.strip()]
    bad = [ln for ln in sha_lines if not re.fullmatch(r"[0-9a-f]{64}  \S+", ln)]
    if bad:
        raise SystemExit(f"Malformed SHA-256 lines: {bad[:3]}")
    print(f"Manifest OK: {len(sha_lines)} SHA-256 entries")

    with open(args.tsv, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    primary = [r for r in rows if r["panel"] == "tag_primary" and r["eligible"] == "1"]
    dates = sorted({r["date"] for r in primary})
    print(f"Rows total={len(rows)}, primary eligible={len(primary)}, dates={dates}")

    # Verify stored OOF predictions match fresh LODO refits from derived features
    max_diff = 0.0
    for d in dates:
        tr = [r for r in primary if r["date"] != d]
        te = [r for r in primary if r["date"] == d]
        ytr = np.array([int(r["is_wearer"]) for r in tr], dtype=int)
        for key, cols in [("m1_rel_oof_p", BASE_REL_COLS), ("m2_oof_p", PHYS_COLS), ("m3_oof_p", BASE_REL_COLS + PHYS_COLS)]:
            Xtr = np.array([[_flt(r, c) for c in cols] for r in tr])
            Xte = np.array([[_flt(r, c) for c in cols] for r in te])
            p_re = _pred(_fit_logreg(Xtr, ytr), Xte)
            p_st = np.array([_flt(r, key) for r in te])
            max_diff = max(max_diff, float(np.max(np.abs(p_re - p_st))))
    print(f"Refit OOF reproducibility max |diff|: {max_diff:.2e}")

    # Print summary table
    res = {}
    for key, label in [
        ("m0_oof_p", "M0_prior"),
        ("m1_raw_oof_p", "M1_raw"),
        ("m1_rel_oof_p", "M1_rel"),
        ("m1_clip_oof_p", "M1_clip"),
        ("m2_oof_p", "M2_phys6"),
        ("m3_oof_p", "M3_rel+phys6"),
    ]:
        aucs, bas, lls, brs, eces, ab_accs, ab_rates = [], [], [], [], [], [], []
        for d in dates:
            sub = [r for r in primary if r["date"] == d]
            y = np.array([int(r["is_wearer"]) for r in sub])
            p = np.array([_flt(r, key) for r in sub])
            aucs.append(_auc(y, p)); bas.append(_ba(y, p)); lls.append(_ll_bits(y, p))
            brs.append(_brier(y, p)); eces.append(_ece10(y, p))
            dec = (p <= 0.2) | (p >= 0.8)
            ab_rates.append(float(1.0 - np.mean(dec)))
            ab_accs.append(_ba(y[dec], p[dec]) if np.any(dec) else float("nan"))
        res[label] = (aucs, bas, lls, brs, eces, ab_accs, ab_rates)
        print(f"{label:12s} | AUC={np.mean(aucs):.4f} BA={np.mean(bas):.4f} LL={np.mean(lls):.4f} Brier={np.mean(brs):.4f} ECE={np.mean(eces):.4f} abAcc={np.nanmean(ab_accs):.4f} abRate={np.mean(ab_rates):.3f}")
        for i, d in enumerate(dates):
            print(f"    {d}: AUC={aucs[i]:.4f} BA={bas[i]:.4f} LL={lls[i]:.4f} Brier={brs[i]:.4f} ECE={eces[i]:.4f} abRate={ab_rates[i]:.3f}")

    # Univariate AUCs
    print("Univariate AUCs (equal-date mean):")
    for c in ["rel_level_db", "snr_db", "env_coh", "wav_coh", "ipi_mad_ms", "acf_peak", "d2m_db", "p0_share"]:
        vals = [_auc([int(r["is_wearer"]) for r in primary if r["date"] == d], [_flt(r, c) for r in primary if r["date"] == d]) for d in dates]
        print(f"  {c:13s}: " + "  ".join(f"{d}={v:.3f}" for d, v in zip(dates, vals)) + f"  mean={np.mean(vals):.3f}")

    # Unclipped LODO refit + stratified permutation null
    uncl = [r for r in primary if r["clipped_any"] == "0"]
    u_m1_ll, u_m3_ll, u_m1_auc, u_m2_auc, u_m3_auc = [], [], [], [], []
    m1_preds = {}
    for d in dates:
        tr = [r for r in uncl if r["date"] != d]
        te = [r for r in uncl if r["date"] == d]
        ytr = np.array([int(r["is_wearer"]) for r in tr], dtype=int)
        yte = np.array([int(r["is_wearer"]) for r in te], dtype=int)
        p1 = _pred(_fit_logreg(np.array([[_flt(r, c) for c in BASE_REL_COLS] for r in tr]), ytr), np.array([[_flt(r, c) for c in BASE_REL_COLS] for r in te]))
        p2 = _pred(_fit_logreg(np.array([[_flt(r, c) for c in PHYS_COLS] for r in tr]), ytr), np.array([[_flt(r, c) for c in PHYS_COLS] for r in te]))
        p3 = _pred(_fit_logreg(np.array([[_flt(r, c) for c in BASE_REL_COLS + PHYS_COLS] for r in tr]), ytr), np.array([[_flt(r, c) for c in BASE_REL_COLS + PHYS_COLS] for r in te]))
        m1_preds[d] = (yte, p1)
        u_m1_ll.append(_ll_bits(yte, p1)); u_m3_ll.append(_ll_bits(yte, p3))
        u_m1_auc.append(_auc(yte, p1)); u_m2_auc.append(_auc(yte, p2)); u_m3_auc.append(_auc(yte, p3))
    print(f"Unclipped (n={len(uncl)}): M1_rel AUC={np.mean(u_m1_auc):.4f} LL={np.mean(u_m1_ll):.4f} | M2 AUC={np.mean(u_m2_auc):.4f} | M3 AUC={np.mean(u_m3_auc):.4f} LL={np.mean(u_m3_ll):.4f}")

    # Permutation null (same seed as primary)
    rng = np.random.default_rng(4207)
    obs_gain = float(np.mean(u_m1_ll) - np.mean(u_m3_ll))
    strata = defaultdict(list)
    for i, r in enumerate(uncl):
        strata[(r["tag"], r["lvl_q"])].append(i)
    yu = np.array([int(r["is_wearer"]) for r in uncl], dtype=int)
    du = np.array([r["date"] for r in uncl])
    Xr = np.array([[_flt(r, c) for c in BASE_REL_COLS] for r in uncl])
    Xp = np.array([[_flt(r, c) for c in PHYS_COLS] for r in uncl])
    n_perm = 1000
    ge = 0
    for _ in range(n_perm):
        Xpp = Xp.copy()
        for idxs in strata.values():
            if len(idxs) > 1:
                Xpp[idxs] = Xp[rng.permutation(idxs)]
        Xc = np.hstack([Xr, Xpp])
        ls3 = [_ll_bits(yu[du == d], _pred(_fit_logreg(Xc[du != d], yu[du != d]), Xc[du == d])) for d in dates]
        if float(np.mean(u_m1_ll) - np.mean(ls3)) >= obs_gain:
            ge += 1
    perm_p = (ge + 1) / (n_perm + 1)
    print(f"Stratified perm null ({n_perm}): obs_dLL={obs_gain:+.4f}, p={perm_p:.4f}")

    # Level-matched +-3 dB
    def lm(pool: list[dict]) -> tuple[int, int, int, int]:
        by_f = defaultdict(list)
        for r in pool:
            by_f[r["file_stem"]].append(r)
        w2 = w1 = tot = 0
        ds = set()
        for k in sorted(by_f):
            ws = [r for r in by_f[k] if r["is_wearer"] == "1"]
            ns = [r for r in by_f[k] if r["is_wearer"] == "0"]
            cands = sorted(
                (abs(_flt(a, "rel_level_db") - _flt(b, "rel_level_db")), i, j)
                for i, a in enumerate(ws)
                for j, b in enumerate(ns)
                if abs(_flt(a, "rel_level_db") - _flt(b, "rel_level_db")) <= 3.0
            )
            uw, un = set(), set()
            for _, i, j in cands:
                if i in uw or j in un:
                    continue
                uw.add(i); un.add(j); tot += 1; ds.add(ws[i]["date"])
                w2 += int(_flt(ws[i], "m2_oof_p") > _flt(ns[j], "m2_oof_p"))
                w1 += int(_flt(ws[i], "m1_rel_oof_p") > _flt(ns[j], "m1_rel_oof_p"))
        return w2, w1, tot, len(ds)

    lm_a = lm(primary)
    lm_u = lm(uncl)
    print(f"Level-matched +-3 dB all: M2={lm_a[0]}/{lm_a[2]} vs M1_rel={lm_a[1]}/{lm_a[2]} ({lm_a[3]} dates)")
    print(f"Level-matched +-3 dB unclipped: M2={lm_u[0]}/{lm_u[2]} vs M1_rel={lm_u[1]}/{lm_u[2]} ({lm_u[3]} dates)")

    # SNR-equalized
    eq_aucs = []
    for d in dates:
        sw = [r for r in uncl if r["date"] == d and r["is_wearer"] == "1" and r["m2_eq_p"] != ""]
        sk = [r for r in uncl if r["date"] == d and r["is_wearer"] == "1" and r["m2_eq_p"] == ""]
        sn = [r for r in uncl if r["date"] == d and r["is_wearer"] == "0"]
        ys = np.array([1] * (len(sw) + len(sk)) + [0] * len(sn))
        ps = np.array([_flt(r, "m2_eq_p") for r in sw] + [_flt(r, "m2_oof_p") for r in sk] + [_flt(r, "m2_oof_p") for r in sn])
        eq_aucs.append(_auc(ys, ps))
    print(f"SNR-eq M2 AUC: " + "  ".join(f"{d}={v:.3f}" for d, v in zip(dates, eq_aucs)) + f"  mean={np.mean(eq_aucs):.4f}")

    # Placebos
    for d in dates:
        ss = [r for r in primary if r["date"] == d and r["m2_sh_p"] != ""]
        rr = [r for r in primary if r["date"] == d and r["m2_rv_p"] != ""]
        sa = _auc([int(r["is_wearer"]) for r in ss], [_flt(r, "m2_sh_p") for r in ss]) if ss else float("nan")
        ra = _auc([int(r["is_wearer"]) for r in rr], [_flt(r, "m2_rv_p") for r in rr]) if rr else float("nan")
        print(f"Placebo {d}: -30ms shift AUC={sa:.3f} (n={len(ss)}) | reversed AUC={ra:.3f} (n={len(rr)})")

    # Stranger rejection
    far_s = [r for r in primary if r["stranger_far_ipi"] == "1"]
    hi_s = [r for r in primary if r["stranger_high_ipi"] == "1"]
    fp50 = sum(1 for r in far_s if _flt(r, "m2_oof_p") >= 0.5)
    fp80 = sum(1 for r in far_s if _flt(r, "m2_oof_p") >= 0.8)
    print(f"Same-tag far-IPI (n={len(far_s)}): M2>=0.5 {fp50}/{len(far_s)}, >=0.8 {fp80}/{len(far_s)} | high-IPI (n={len(hi_s)}): {sum(1 for r in hi_s if _flt(r, 'm2_oof_p')>=0.5)}/{len(hi_s)}")
    boat = [r for r in rows if r["panel"] == "boat_stranger" and r["eligible"] == "1"]
    bdates = sorted({r["date"] for r in boat})
    bfp50 = sum(1 for r in boat if _flt(r, "m2_oof_p") >= 0.5)
    bfp80 = sum(1 for r in boat if _flt(r, "m2_oof_p") >= 0.8)
    print(f"Boat 2005 OOD (n={len(boat)}, {len(bdates)} dates): M2>=0.5 {bfp50}/{len(boat)}, >=0.8 {bfp80}/{len(boat)}")

    # Frozen gates
    m1_l = res["M1_rel"]
    m2_l = res["M2_phys6"]
    m3_l = res["M3_rel+phys6"]
    ll_drops = [m1_l[2][i] - m3_l[2][i] for i in range(len(dates))]
    auc_rises = [m3_l[0][i] - m1_l[0][i] for i in range(len(dates))]
    g1 = np.mean(m2_l[0]) >= 0.75 and min(m2_l[0]) >= 0.65 and np.mean(m2_l[1]) >= 0.65
    g2 = sum(1 for i in range(len(dates)) if ll_drops[i] >= 0.05 or auc_rises[i] >= 0.02) >= 2 and np.mean(ll_drops) > 0 and np.mean(u_m3_ll) < np.mean(u_m1_ll) and np.mean(u_m3_auc) > np.mean(u_m1_auc) and perm_p <= 0.05
    g3 = lm_a[2] >= 20 and lm_a[3] >= 2 and (lm_a[0] / lm_a[2] > 0.60) and lm_a[0] > lm_a[1]
    g4 = np.mean(eq_aucs) >= 0.65
    g5 = (np.mean(m2_l[4]) <= 0.12) or (np.nanmean(m2_l[5]) >= 0.85 and np.mean(m2_l[6]) <= 0.40)
    g6 = bool(far_s) and (fp50 / len(far_s) <= 0.25) and (fp80 / len(far_s) <= 0.10)
    fail_auc = np.mean(m2_l[0]) < 0.65
    fail_ul = (np.mean(u_m3_ll) >= np.mean(u_m1_ll)) and (lm_a[2] > 0) and (lm_a[0] / lm_a[2] <= 0.55 or lm_a[0] <= lm_a[1])
    fail_eq = np.mean(eq_aucs) < 0.55
    verdict = "SUPPORTED" if all([g1, g2, g3, g4, g5, g6]) else ("FAILED" if (fail_auc or fail_ul or fail_eq) else "INCONCLUSIVE")
    print(f"GATES: G1={g1} G2={g2} G3={g3} G4={g4} G5={g5} G6={g6} -> VERDICT={verdict}")


if __name__ == "__main__":
    main()
