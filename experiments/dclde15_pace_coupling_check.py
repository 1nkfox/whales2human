#!/usr/bin/env python3
"""Independent zero-shared-code verifier for T-1425 (DCLDE 2015 / SDCLDE15).

Uses Python standard library only (no numpy, no scipy, no imports from the primary
scorer). Independently verifies:
  1. Full 64-char SHA-256 format and manifest coverage in archives.sha256.
  2. Derived row integrity (no missing/NaN targets, exact causal vs future alignment).
  3. Exact LODO ridge regression predictions via pure-Python Gaussian elimination.
  4. Agreement with primary JSON output within 1e-8 tolerance.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import re
from pathlib import Path

LAM = 1.0
MIN_ROWS_DATE = 10
TOL = 1e-8
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def solve_linear(A: list[list[float]], b: list[float]) -> list[float]:
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[piv] = M[piv], M[col]
        d = M[col][col]
        if abs(d) < 1e-15:
            raise ValueError("Singular matrix")
        for j in range(col, n + 1):
            M[col][j] /= d
        for r in range(n):
            if r == col:
                continue
            f = M[r][col]
            for j in range(col, n + 1):
                M[r][j] -= f * M[col][j]
    return [M[i][n] for i in range(n)]


def ridge_predict(X_tr: list[list[float]], y_tr: list[float], X_te: list[list[float]]) -> tuple[list[float], list[float]]:
    n_tr = len(y_tr)
    p = len(X_tr[0])
    mu_y = sum(y_tr) / n_tr
    mu_x = [sum(row[j] for row in X_tr) / n_tr for j in range(p)]
    sd_x = []
    for j in range(p):
        var = sum((row[j] - mu_x[j]) ** 2 for row in X_tr) / n_tr
        s = math.sqrt(var)
        sd_x.append(s if s >= 1e-12 else 1.0)
    Xs = [[(row[j] - mu_x[j]) / sd_x[j] for j in range(p)] for row in X_tr]
    Xt = [[(row[j] - mu_x[j]) / sd_x[j] for j in range(p)] for row in X_te]
    A = [[0.0] * p for _ in range(p)]
    rhs = [0.0] * p
    for i in range(p):
        A[i][i] = LAM
        for k in range(n_tr):
            rhs[i] += Xs[k][i] * (y_tr[k] - mu_y)
            for j in range(p):
                A[i][j] += Xs[k][i] * Xs[k][j]
    w = solve_linear(A, rhs)
    preds = [mu_y + sum(Xt[k][j] * w[j] for j in range(p)) for k in range(len(X_te))]
    return preds, w


def check_lodo(rows: list[dict], cue_col: str) -> dict:
    groups: dict[str, list[dict]] = {}
    for r in rows:
        groups.setdefault(r["date_utc"], []).append(r)
    dates = sorted(d for d, rs in groups.items() if len(rs) >= MIN_ROWS_DATE)
    if len(dates) < 2:
        return {"dates": len(dates), "rows": 0, "mse_base": float("nan"), "mse_full": float("nan"), "dmse": float("nan"), "pos_beta_dates": 0}
    mbs, mfs = [], []
    pos_b = 0
    tot = 0
    for td in dates:
        tr = [r for d in dates if d != td for r in groups[d]]
        te = groups[td]
        Xb_tr = [[float(r["dlog_ici_B_prev"]), float(r["log_ici_B_prev"])] for r in tr]
        Xb_te = [[float(r["dlog_ici_B_prev"]), float(r["log_ici_B_prev"])] for r in te]
        Xf_tr = [x + [float(r[cue_col])] for x, r in zip(Xb_tr, tr)]
        Xf_te = [x + [float(r[cue_col])] for x, r in zip(Xb_te, te)]
        y_tr = [float(r["dlog_ici_B_next"]) for r in tr]
        y_te = [float(r["dlog_ici_B_next"]) for r in te]
        pb, _ = ridge_predict(Xb_tr, y_tr, Xb_te)
        pf, wf = ridge_predict(Xf_tr, y_tr, Xf_te)
        mbs.append(sum((a - b) ** 2 for a, b in zip(y_te, pb)) / len(te))
        mfs.append(sum((a - b) ** 2 for a, b in zip(y_te, pf)) / len(te))
        if wf[2] > 0:
            pos_b += 1
        tot += len(te)
    mb = sum(mbs) / len(mbs)
    mf = sum(mfs) / len(mfs)
    return {"dates": len(dates), "rows": tot, "mse_base": mb, "mse_full": mf, "dmse": mb - mf, "pos_beta_dates": pos_b}


def approx_eq(a: float, b: float, label: str, errs: list[str]) -> None:
    if (not math.isfinite(a)) and (not math.isfinite(b)):
        return
    if not (math.isfinite(a) and math.isfinite(b)) or abs(a - b) > TOL:
        errs.append(f"MISMATCH {label}: check={a} primary={b}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", default="experiments/dclde15-pace-coupling-rows.tsv")
    ap.add_argument("--files", default="experiments/dclde15-pace-coupling-files.tsv")
    ap.add_argument("--sha", default="experiments/dclde15-pace-coupling-archives.sha256")
    ap.add_argument("--summary", required=True)
    args = ap.parse_args()

    errs: list[str] = []

    # 1. SHA-256 file integrity
    sha_keys = set()
    for ln, line in enumerate(Path(args.sha).read_text().splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) != 3 or not HEX64.match(parts[0]) or not parts[1].isdigit():
            errs.append(f"SHA line {ln} malformed: {line}")
        else:
            sha_keys.add(parts[2])

    with open(args.files, newline="") as f:
        files_rows = list(csv.DictReader(f, delimiter="\t"))
    for fr in files_rows:
        if fr["status"] != "abstain_short_span":
            if not HEX64.match(fr["sha256"]):
                errs.append(f"Missing/invalid sha256 in files TSV for {fr['file']}")
            if not any(k.endswith(fr["file"]) for k in sha_keys):
                errs.append(f"File {fr['file']} absent from archives.sha256")

    # 2. Row integrity & duplicate key check
    with open(args.rows, newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    seen_keys = set()
    for idx, r in enumerate(rows, 1):
        key = (r["split"], r["file"], r["seg_idx"], r["direction"], r["bin_k"])
        if key in seen_keys:
            errs.append(f"Duplicate row key at line {idx}: {key}")
        seen_keys.add(key)
        for col in ("log_ici_B_prev", "dlog_ici_B_prev", "dlog_ici_B_next", "dlog_ici_A_prev"):
            if not math.isfinite(float(r[col])):
                errs.append(f"Non-finite {col} at line {idx}")
        if int(r["has_future_cue"]) == 1:
            if r["dlog_ici_A_future"] == "" or not math.isfinite(float(r["dlog_ici_A_future"])):
                errs.append(f"Missing future cue where has_future_cue=1 at line {idx}")

    # 3. Independent LODO check vs primary JSON
    primary_json = json.loads(Path(args.summary).read_text())
    for sp, rec in primary_json.items():
        ab = [r for r in rows if r["split"] == sp and r["direction"] == "A_to_B"]
        ba = [r for r in rows if r["split"] == sp and r["direction"] == "B_to_A"]
        prim = [r for r in ab if int(r["echo_veto_6"]) == 0]
        strict = [r for r in ab if int(r["echo_veto_4"]) == 0]
        ipi = [r for r in prim if r["delta_ipi_ms"] != "" and float(r["delta_ipi_ms"]) >= 0.3]
        matched = [r for r in prim if int(r["has_future_cue"]) == 1]
        ba_nv = [r for r in ba if int(r["echo_veto_6"]) == 0]

        for name, subset, cue, expected in [
            (f"{sp}.primary", prim, "dlog_ici_A_prev", rec["primary"]),
            (f"{sp}.matched_fwd", matched, "dlog_ici_A_prev", rec["matched_fwd"]),
            (f"{sp}.matched_future", matched, "dlog_ici_A_future", rec["matched_future"]),
            (f"{sp}.no_veto", ab, "dlog_ici_A_prev", rec["no_veto"]),
            (f"{sp}.strict_veto_4", strict, "dlog_ici_A_prev", rec["strict_veto_4"]),
            (f"{sp}.ipi_sep_03ms", ipi, "dlog_ici_A_prev", rec["ipi_sep_03ms"]),
            (f"{sp}.reverse_B_to_A", ba_nv, "dlog_ici_A_prev", rec["reverse_B_to_A"]),
        ]:
            got = check_lodo(subset, cue)
            if got["dates"] != expected["dates"] or got["rows"] != expected["rows"]:
                errs.append(f"COUNT MISMATCH {name}: check=({got['dates']}d,{got['rows']}r) vs primary=({expected['dates']}d,{expected['rows']}r)")
            approx_eq(got["dmse"], expected["dmse"], f"{name}.dmse", errs)
            if "mse_base" in expected:
                approx_eq(got["mse_base"], expected["mse_base"], f"{name}.mse_base", errs)
                approx_eq(got["mse_full"], expected["mse_full"], f"{name}.mse_full", errs)
            if "pos_beta_dates" in expected and got["pos_beta_dates"] != expected["pos_beta_dates"]:
                errs.append(f"POS_BETA MISMATCH {name}: {got['pos_beta_dates']} vs {expected['pos_beta_dates']}")

        print(f"[CHECK {sp}] verified {len(ab)} A->B rows, {len(ba)} B->A rows, primary dMSE={check_lodo(prim, 'dlog_ici_A_prev')['dmse']}")

    if errs:
        print("FAILED CHECKS:")
        for e in errs:
            print(" ", e)
        return 1
    print(f"OK: verified {len(sha_keys)} SHA-256 entries, {len(files_rows)} file rows, {len(rows)} derived bin rows, all LODO scores within {TOL}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
