"""Primary scorer for T-2434: Does another whale's within-coda tempo slope
predict the tag wearer's next coda slope?

Implements experiments/coda-contour-contagion/plan.md verbatim.
Run from repo root:
  python3 -I experiments/coda-contour-contagion/score.py --self-test
  python3 -I experiments/coda-contour-contagion/score.py --data-dir "$D"
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd

EXPECTED_SHA256 = {
    "S19A.csv": "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856",
    "DominicaCodas.csv": "53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45",
}

RIDGE_LAMBDA = 1.0
BOOT_N = 10000
SHIFT_N = 1000
SEED = 20261224


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_inputs(data_dir: Path) -> dict[str, Path]:
    paths: dict[str, Path] = {}
    for fname, expected in EXPECTED_SHA256.items():
        p = data_dir / fname
        if not p.exists():
            raise FileNotFoundError(f"Missing required input: {p}")
        got = sha256_file(p)
        if got != expected:
            raise ValueError(f"SHA-256 mismatch for {fname}: got {got}, expected {expected}")
        paths[fname] = p
    return paths


def normalize_date(raw: str) -> str:
    s = str(raw).strip()
    if "/" in s:
        d, m, y = s.split("/")
        return f"{int(y):04d}-{int(m):02d}-{int(d):02d}"
    p = s.split("-")
    if len(p[0]) == 4:
        return f"{int(p[0]):04d}-{int(p[1]):02d}-{int(p[2]):02d}"
    return f"{int(p[2]):04d}-{int(p[1]):02d}-{int(p[0]):02d}"


def compute_slope(icis: np.ndarray) -> float:
    m = len(icis)
    y = np.log(icis)
    u = np.arange(m, dtype=np.float64) / (m - 1) - 0.5
    return float(np.dot(u, y - y.mean()) / np.dot(u, u))


def ridge_fit_predict(X_tr: np.ndarray, y_tr: np.ndarray, X_te: np.ndarray, lam: float = RIDGE_LAMBDA) -> tuple[np.ndarray, np.ndarray]:
    mu = X_tr.mean(axis=0)
    sd = X_tr.std(axis=0)
    sd = np.where(sd > 1e-12, sd, 1.0)
    Z_tr = (X_tr - mu) / sd
    Z_te = (X_te - mu) / sd
    p = Z_tr.shape[1]
    A_tr = np.column_stack([np.ones(len(Z_tr)), Z_tr])
    A_te = np.column_stack([np.ones(len(Z_te)), Z_te])
    reg = np.eye(p + 1) * lam
    reg[0, 0] = 0.0  # do not penalize intercept
    beta = np.linalg.solve(A_tr.T @ A_tr + reg, A_tr.T @ y_tr)
    return A_te @ beta, beta


def exact_sign_flip_p(date_vals: np.ndarray) -> float:
    n = len(date_vals)
    if n == 0:
        return math.nan
    obs = float(date_vals.mean())
    ge = 0
    for signs in itertools.product((-1.0, 1.0), repeat=n):
        if float(np.dot(date_vals, signs) / n) >= obs - 1e-12:
            ge += 1
    return ge / (1 << n)


def bootstrap_ci(date_vals: np.ndarray, n_boot: int = BOOT_N, seed: int = SEED) -> tuple[float, float]:
    n = len(date_vals)
    if n == 0:
        return math.nan, math.nan
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, n, size=(n_boot, n))
    means = date_vals[idx].mean(axis=1)
    return float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


def eval_lodo(df: pd.DataFrame, cue_col: str = "s_A") -> dict:
    if len(df) == 0 or df["date"].nunique() < 2:
        return {"n": int(len(df)), "n_dates": int(df["date"].nunique()) if len(df) else 0, "dmse": math.nan, "rel_gain": math.nan, "p_exact": math.nan, "ci_lo": math.nan, "ci_hi": math.nan, "rel_ci_lo": math.nan, "rel_ci_hi": math.nan, "pos_beta_folds": 0, "total_folds": 0, "by_date": {}}

    base_cols = ["s_Bprev", "log_mean_ici_Bprev", "log_n_Bprev", "log_dt"]
    full_cols = base_cols + [cue_col]
    dates = sorted(df["date"].unique())

    mse0_by_d = {}
    mse1_by_d = {}
    beta_a_by_d = {}
    for d in dates:
        tr = df[df["date"] != d]
        te = df[df["date"] == d]
        y_tr = tr["s_Bnext"].to_numpy(dtype=np.float64)
        y_te = te["s_Bnext"].to_numpy(dtype=np.float64)
        p0, _ = ridge_fit_predict(tr[base_cols].to_numpy(dtype=np.float64), y_tr, te[base_cols].to_numpy(dtype=np.float64))
        p1, b1 = ridge_fit_predict(tr[full_cols].to_numpy(dtype=np.float64), y_tr, te[full_cols].to_numpy(dtype=np.float64))
        mse0_by_d[d] = float(np.mean((y_te - p0) ** 2))
        mse1_by_d[d] = float(np.mean((y_te - p1) ** 2))
        beta_a_by_d[d] = float(b1[-1])

    diffs = np.array([mse0_by_d[d] - mse1_by_d[d] for d in dates], dtype=np.float64)
    m0_arr = np.array([mse0_by_d[d] for d in dates], dtype=np.float64)
    dmse = float(diffs.mean())
    m0_mean = float(m0_arr.mean())
    rel_gain = dmse / m0_mean if m0_mean > 0 else math.nan
    p_exact = exact_sign_flip_p(diffs)
    ci_lo, ci_hi = bootstrap_ci(diffs)

    # Bootstrap CI for relative gain (resample date pairs (diff_d, m0_d))
    rng = np.random.default_rng(SEED)
    idx = rng.integers(0, len(dates), size=(BOOT_N, len(dates)))
    rel_boot = diffs[idx].mean(axis=1) / m0_arr[idx].mean(axis=1)
    rel_ci_lo, rel_ci_hi = float(np.percentile(rel_boot, 2.5)), float(np.percentile(rel_boot, 97.5))

    return {
        "n": int(len(df)),
        "n_dates": int(len(dates)),
        "mse0": m0_mean,
        "mse1": float(np.mean([mse1_by_d[d] for d in dates])),
        "dmse": dmse,
        "rel_gain": rel_gain,
        "p_exact": p_exact,
        "ci_lo": ci_lo,
        "ci_hi": ci_hi,
        "rel_ci_lo": rel_ci_lo,
        "rel_ci_hi": rel_ci_hi,
        "pos_beta_folds": int(sum(1 for v in beta_a_by_d.values() if v > 0)),
        "total_folds": int(len(dates)),
        "mean_beta_A": float(np.mean(list(beta_a_by_d.values()))),
        "by_date": {d: {"n": int((df["date"] == d).sum()), "mse0": mse0_by_d[d], "mse1": mse1_by_d[d], "dmse": mse0_by_d[d] - mse1_by_d[d], "beta_A": beta_a_by_d[d]} for d in dates},
    }


def run_shift_null(df: pd.DataFrame, obs_dmse: float, n_perm: int = SHIFT_N, seed: int = SEED) -> dict:
    rng = np.random.default_rng(seed)
    base_cols = ["s_Bprev", "log_mean_ici_Bprev", "log_n_Bprev", "log_dt"]
    dates = sorted(df["date"].unique())
    date_indices = {d: np.where(df["date"].to_numpy() == d)[0] for d in dates}

    X_base = df[base_cols].to_numpy(dtype=np.float64)
    y_all = df["s_Bnext"].to_numpy(dtype=np.float64)
    s_a_orig = df["s_A"].to_numpy(dtype=np.float64)

    # Precompute M0 errors once
    mse0_by_d = {}
    for d in dates:
        te_i = date_indices[d]
        tr_i = np.setdiff1d(np.arange(len(df)), te_i)
        p0, _ = ridge_fit_predict(X_base[tr_i], y_all[tr_i], X_base[te_i])
        mse0_by_d[d] = float(np.mean((y_all[te_i] - p0) ** 2))

    null_dmses = np.empty(n_perm, dtype=np.float64)
    for k in range(n_perm):
        s_a_perm = s_a_orig.copy()
        for d in dates:
            idx = date_indices[d]
            if len(idx) > 1:
                s_a_perm[idx] = rng.permutation(s_a_perm[idx])
        X_full = np.column_stack([X_base, s_a_perm])
        diffs = []
        for d in dates:
            te_i = date_indices[d]
            tr_i = np.setdiff1d(np.arange(len(df)), te_i)
            p1, _ = ridge_fit_predict(X_full[tr_i], y_all[tr_i], X_full[te_i])
            diffs.append(mse0_by_d[d] - float(np.mean((y_all[te_i] - p1) ** 2)))
        null_dmses[k] = float(np.mean(diffs))

    p_shift = float((np.sum(null_dmses >= obs_dmse - 1e-12) + 1) / (n_perm + 1))
    return {"median_null_dmse": float(np.median(null_dmses)), "p95_null_dmse": float(np.percentile(null_dmses, 95)), "p_shift": p_shift}


def run_analysis(data_dir: Path) -> dict:
    paths = verify_inputs(data_dir)
    s19 = pd.read_csv(paths["S19A.csv"], low_memory=False)
    dom = pd.read_csv(paths["DominicaCodas.csv"], low_memory=False)
    coda_date = {int(float(k)): normalize_date(v) for k, v in zip(dom["codaNUM2018"], dom["Date"]) if pd.notna(k)}

    tag_dates: dict[str, str] = {}
    for tag, grp in s19.groupby("Tag"):
        ds = [coda_date[int(float(c))] for c in grp["codaNUM2018"].dropna() if int(float(c)) in coda_date]
        if ds:
            tag_dates[str(tag)] = pd.Series(ds).mode().iloc[0]

    # Parse all rows with valid slope
    parsed = []
    for row_idx, r in s19.iterrows():
        tag = str(r["Tag"]).strip() if pd.notna(r["Tag"]) else ""
        if not tag or tag == "sw133b" or tag not in tag_dates:
            continue
        if pd.isna(r["TsTo"]) or pd.isna(r["Focal"]) or pd.isna(r["nClicks"]):
            continue
        n = int(r["nClicks"])
        if n < 4 or n > 40:
            continue
        m = n - 1
        icis = []
        ok = True
        for k in range(1, m + 1):
            v = r[f"ICI{k}"]
            if pd.isna(v) or float(v) <= 0.005:
                ok = False
                break
            icis.append(float(v))
        if not ok:
            continue
        arr = np.asarray(icis, dtype=np.float64)
        parsed.append({
            "row_id": int(row_idx) + 2,
            "tag": tag,
            "date": tag_dates[tag],
            "t0": float(r["TsTo"]),
            "focal": int(r["Focal"]),
            "n": n,
            "icis": arr,
            "dur": float(arr.sum()),
            "mean_ici": float(arr.mean()),
            "slope": compute_slope(arr),
            "ctype": str(r["guy_coda_type"]).strip() if pd.notna(r["guy_coda_type"]) else "",
        })

    # Flag cross-tag duplicates within the same date (same nClicks and max |ICI diff| <= 0.002 s)
    by_date_n: dict[tuple[str, int], list[int]] = {}
    for idx, p in enumerate(parsed):
        by_date_n.setdefault((p["date"], p["n"]), []).append(idx)

    is_dup = [False] * len(parsed)
    for key, idxs in by_date_n.items():
        if len(idxs) < 2:
            continue
        for i_pos in range(len(idxs)):
            i = idxs[i_pos]
            for j_pos in range(i_pos + 1, len(idxs)):
                j = idxs[j_pos]
                if parsed[i]["tag"] == parsed[j]["tag"]:
                    continue
                if np.max(np.abs(parsed[i]["icis"] - parsed[j]["icis"])) <= 0.002:
                    is_dup[i] = True
                    is_dup[j] = True

    for idx, p in enumerate(parsed):
        p["is_dup"] = is_dup[idx]

    # Build strictly causal (B_prev, A, B_next) triples per tag
    by_tag: dict[str, list[dict]] = {}
    for p in parsed:
        by_tag.setdefault(p["tag"], []).append(p)

    triples = []
    for tag, rows in sorted(by_tag.items()):
        rows.sort(key=lambda x: (x["t0"], x["row_id"]))
        f1 = [r for r in rows if r["focal"] == 1]
        f0 = [r for r in rows if r["focal"] == 0]
        for pos in range(1, len(f1)):
            bp = f1[pos - 1]
            bn = f1[pos]
            dt = bn["t0"] - bp["t0"]
            if dt <= 0.0 or dt > 20.0:
                continue
            # Most recent Focal==0 that started > bp.t0 and finished <= bn.t0
            cands = [a for a in f0 if a["t0"] > bp["t0"] and (a["t0"] + a["dur"]) <= bn["t0"]]
            if not cands:
                continue
            a = cands[-1]
            # Optional future Focal==0 starting strictly after bn finishes, within 20 s
            bn_end = bn["t0"] + bn["dur"]
            fut = [af for af in f0 if af["t0"] >= bn_end and af["t0"] <= bn["t0"] + 20.0]
            s_afut = fut[0]["slope"] if fut else math.nan
            any_dup = bp["is_dup"] or a["is_dup"] or bn["is_dup"]
            triples.append({
                "date": bp["date"],
                "tag": tag,
                "s_Bprev": bp["slope"],
                "s_A": a["slope"],
                "s_Bnext": bn["slope"],
                "s_Afut": s_afut,
                "log_mean_ici_Bprev": math.log(bp["mean_ici"]),
                "log_n_Bprev": math.log(bp["n"]),
                "log_dt": math.log(dt),
                "same_n": int(bp["n"] == bn["n"]),
                "same_type": int(bool(bp["ctype"]) and bp["ctype"] == bn["ctype"]),
                "any_dup": int(any_dup),
            })

    df_all = pd.DataFrame(triples)
    df_clean = df_all[df_all["any_dup"] == 0].reset_index(drop=True)

    primary = eval_lodo(df_clean, "s_A")
    shift_null = run_shift_null(df_clean, primary["dmse"])
    same_n = eval_lodo(df_clean[df_clean["same_n"] == 1].reset_index(drop=True), "s_A")
    same_type = eval_lodo(df_clean[df_clean["same_type"] == 1].reset_index(drop=True), "s_A")
    unscreened = eval_lodo(df_all, "s_A")

    df_fut = df_clean.dropna(subset=["s_Afut"]).reset_index(drop=True)
    fut_past = eval_lodo(df_fut, "s_A")
    fut_placebo = eval_lodo(df_fut, "s_Afut")

    lodo_drop = {}
    for d in sorted(df_clean["date"].unique()):
        sub = df_clean[df_clean["date"] != d].reset_index(drop=True)
        r = eval_lodo(sub, "s_A")
        lodo_drop[d] = {"dmse": r["dmse"], "rel_gain": r["rel_gain"], "p_exact": r["p_exact"]}

    dom_drop = lodo_drop.get("2015-03-02", {})
    supported = (
        primary["dmse"] > 0
        and primary["p_exact"] <= 0.025
        and primary["pos_beta_folds"] >= 0.8 * primary["total_folds"]
        and dom_drop.get("dmse", -1.0) > 0
        and shift_null["p_shift"] <= 0.05
        and fut_past["dmse"] > fut_placebo["dmse"]
    )
    if supported:
        verdict = "SUPPORTED_EXPLORATORY"
    elif primary["n_dates"] >= 8 and (primary["rel_ci_hi"] < 0.05 or primary["dmse"] <= 0):
        verdict = "NOT_SUPPORTED"
    else:
        verdict = "INCONCLUSIVE"

    return {
        "verdict": verdict,
        "dup_rows_flagged": int(sum(is_dup)),
        "total_triples_unscreened": int(len(df_all)),
        "total_triples_clean": int(len(df_clean)),
        "primary": primary,
        "shift_null": shift_null,
        "same_n": same_n,
        "same_type": same_type,
        "unscreened": unscreened,
        "future_matched_past": fut_past,
        "future_matched_placebo": fut_placebo,
        "leave_one_date_out": lodo_drop,
    }


def self_test() -> None:
    # Even coda -> slope 0
    assert abs(compute_slope(np.array([0.2, 0.2, 0.2, 0.2]))) < 1e-12
    # Decelerating coda (doubling each step) -> positive slope
    s_dec = compute_slope(np.array([0.1, 0.2, 0.4, 0.8]))
    assert abs(s_dec - math.log(8.0)) < 1e-9, f"Unexpected slope {s_dec}"
    # Synthetic accommodation dataset across 10 dates: B_next = 0.5*B_prev + 0.5*A + noise
    rng = np.random.default_rng(42)
    rows = []
    for d in range(10):
        for _ in range(30):
            bp = rng.normal()
            a = rng.normal()
            bn = 0.5 * bp + 0.5 * a + rng.normal(scale=0.2)
            rows.append({"date": f"2020-01-{d+1:02d}", "s_Bprev": bp, "s_A": a, "s_Bnext": bn, "log_mean_ici_Bprev": 0.0, "log_n_Bprev": math.log(5), "log_dt": 1.0})
    r = eval_lodo(pd.DataFrame(rows), "s_A")
    assert r["dmse"] > 0.15 and r["p_exact"] < 0.01 and r["pos_beta_folds"] == 10, f"Self-test failed: {r}"
    print("SELF_TEST PASS")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--data-dir", type=Path)
    ap.add_argument("--json-out", type=Path)
    args = ap.parse_args()
    if args.self_test:
        self_test()
        return
    if not args.data_dir:
        ap.error("--data-dir required")
    res = run_analysis(args.data_dir)
    if args.json_out:
        args.json_out.write_text(json.dumps(res, indent=2), encoding="utf-8")

    p = res["primary"]
    sn = res["shift_null"]
    print(f"VERDICT: {res['verdict']}")
    print(f"Rows flagged as cross-tag duplicates: {res['dup_rows_flagged']}; triples unscreened={res['total_triples_unscreened']}, clean={res['total_triples_clean']} ({p['n_dates']} dates)")
    print(
        f"Primary LODO: MSE0={p['mse0']:.6f} -> MSE1={p['mse1']:.6f}, dMSE={p['dmse']:+.6f} "
        f"(rel={p['rel_gain']*100:+.2f}%, 95% CI [{p['rel_ci_lo']*100:+.2f}%, {p['rel_ci_hi']*100:+.2f}%], exact_p={p['p_exact']:.5f}), "
        f"pos_beta={p['pos_beta_folds']}/{p['total_folds']}, mean_beta_A={p['mean_beta_A']:+.5f}"
    )
    print(f"Shift null (1000 perms): median={sn['median_null_dmse']:+.6f}, p95={sn['p95_null_dmse']:+.6f}, p_shift={sn['p_shift']:.4f}")
    for name in ("same_n", "same_type", "unscreened", "future_matched_past", "future_matched_placebo"):
        s = res[name]
        print(f"  {name:24s}: n={s['n']:3d}/{s['n_dates']:2d}d, dMSE={s['dmse']:+.6f} (rel={s['rel_gain']*100:+.2f}%, p={s['p_exact']:.4f}, pos_beta={s['pos_beta_folds']}/{s['total_folds']})")
    print("By date (clean primary):")
    for d, v in sorted(p["by_date"].items()):
        print(f"  {d} (n={v['n']:3d}): MSE0={v['mse0']:.5f}, MSE1={v['mse1']:.5f}, dMSE={v['dmse']:+.5f}, beta_A={v['beta_A']:+.5f}")


if __name__ == "__main__":
    main()
