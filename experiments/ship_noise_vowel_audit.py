"""Exploratory measurement, confounding, and data-integrity audit of S82R
ship-noise labels (URN), S58B coda vowels (a/i), and S06 hydrostatic depth.

Implements experiments/ship-noise-vowel-depth-plan.md.
Requires Python 3.11+, numpy, and scipy (parses Results.xlsx via stdlib
zipfile + xml.etree.ElementTree; no third-party Excel package needed).
"""
import argparse
import csv
import datetime
import hashlib
import json
import math
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.io import loadmat
from scipy.optimize import minimize
from scipy.stats import fisher_exact, mannwhitneyu, norm, spearmanr

RESULTS_XLSX_SHA256 = "eafc86ec9aa42ecdfee20407cf0fd3b76e8719639d92e3a7e447365044d7bd29"
CODASP_URN_SHA256 = "7da160c79c1ce76984fddc12e499163bdbf60920612a7372ff4cb4943219f55a"

PAIRED_ACOUSTIC_OFFSETS = [
    ("2014-04-29", "sw119a", "sw119b", -1870.161),
    ("2015-03-19", "sw078a", "sw078c", -2466.838),
    ("2015-03-31", "sw090a", "sw090b", -1449.714),
    ("2015-04-01", "sw091a", "sw091b", -2000.201),
    ("2016-05-12", "sw133a", "sw133b",  -109.238),
]


def verify_sha256(path: Path, expected: str, label: str) -> None:
    got = hashlib.sha256(path.read_bytes()).hexdigest()
    if got != expected:
        raise ValueError(f"SHA-256 mismatch for {label} ({path.name}): got {got}, expected {expected}")


def load_results_xlsx(path: Path):
    verify_sha256(path, RESULTS_XLSX_SHA256, "Results.xlsx")
    with zipfile.ZipFile(path) as z:
        ns = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
        ss = [
            "".join(t.text or "" for t in si.findall(".//s:t", ns))
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("s:si", ns)
        ]
        rows = ET.fromstring(z.read("xl/worksheets/sheet1.xml")).findall(".//s:sheetData/s:row", ns)

    def parse_row(r):
        out = {}
        for c in r.findall("s:c", ns):
            col = "".join(ch for ch in c.attrib["r"] if ch.isalpha())
            t = c.attrib.get("t")
            v = c.find("s:v", ns)
            if v is not None:
                out[col] = ss[int(v.text)] if t == "s" else v.text
        return out

    hdr = parse_row(rows[0])
    inv = {h: col for col, h in hdr.items()}
    records = []
    for row_idx, r in enumerate(rows[1:], start=2):
        raw = parse_row(r)
        tag = raw.get(inv["Tag"], "")
        tsto_s = raw.get(inv["TsTo"], "")
        if not tag or not tsto_s:
            continue
        dt_serial = raw.get(inv["Date"], "")
        dt = (
            (datetime.date(1899, 12, 30) + datetime.timedelta(days=int(float(dt_serial)))).isoformat()
            if dt_serial
            else ""
        )
        cnum_raw = raw.get(inv["codaNUM2018"], "")
        cnum = str(int(float(cnum_raw))) if cnum_raw else ""
        ton_raw = raw.get(inv["TagOnTime"], "")
        ton_s = float(ton_raw) * 86400.0 if ton_raw and ton_raw not in ("-", "#NUM!") else None
        records.append(
            {
                "row": row_idx,
                "cnum": cnum,
                "tag": tag,
                "date": dt,
                "name": raw.get(inv["Name"], ""),
                "bout": raw.get(inv["Bout"], ""),
                "whale": raw.get(inv["Whale"], ""),
                "focal": raw.get(inv["Focal"], ""),
                "urn": raw.get(inv["URN"], ""),
                "tsto": float(tsto_s),
                "dur": float(raw[inv["Duration"]]),
                "nc": int(float(raw[inv["nClicks"]])),
                "ton_s": ton_s,
                "tplus": raw.get(inv["Tag on + TsTo"], ""),
            }
        )
    return records


def load_codasp_urn(path: Path):
    verify_sha256(path, CODASP_URN_SHA256, "codasp_w_urn.csv")
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_s06_cache(s06_dir: Path, by_tag: dict):
    cache = {}
    fs_audit = {}
    for tag, rs in sorted(by_tag.items()):
        yr = rs[0]["date"][2:4]
        cands = sorted(s06_dir.glob(f"sw{yr}_{tag[2:]}prh*.mat"))
        if not cands:
            continue
        m = loadmat(cands[0])
        fs = float(m["fs"].flat[0])
        p_arr = m["p"].flatten().astype(float)
        dp = np.gradient(p_arr, 1.0 / fs)
        cache[tag] = (fs, p_arr, dp, cands[0].name)
        fs_audit[cands[0].name] = fs
    return cache, fs_audit


def get_kin(cache: dict, tag: str, tsto: float):
    if tag not in cache:
        return None, None, None
    fs, p_arr, dp, _ = cache[tag]
    idx = int(round(tsto * fs))
    if 0 <= idx < len(p_arr) and np.isfinite(p_arr[idx]) and np.isfinite(dp[idx]):
        return float(p_arr[idx]), float(abs(dp[idx])), float(dp[idx])
    return None, None, None


def fit_logit(X: np.ndarray, y: np.ndarray, l2: float = 1e-4):
    X = np.asarray(X, float)
    y = np.asarray(y, float)
    reg = np.ones(X.shape[1]) * l2
    reg[0] = 0.0

    def nll(b):
        z = np.clip(X @ b, -30.0, 30.0)
        return float(np.sum(np.logaddexp(0.0, z) - y * z) + 0.5 * np.sum(reg * b * b))

    def grad(b):
        z = np.clip(X @ b, -30.0, 30.0)
        p = 1.0 / (1.0 + np.exp(-z))
        return X.T @ (p - y) + reg * b

    res = minimize(nll, np.zeros(X.shape[1]), jac=grad, method="BFGS")
    b = res.x
    p = 1.0 / (1.0 + np.exp(-np.clip(X @ b, -30.0, 30.0)))
    H = (X.T * (p * (1.0 - p))) @ X + np.diag(reg)
    cov = np.linalg.inv(H)
    se = np.sqrt(np.maximum(np.diag(cov), 1e-18))
    z = b / se
    pval = 2.0 * norm.sf(np.abs(z))
    acc = float(np.mean((p >= 0.5) == y))
    ll = float(-np.sum(np.logaddexp(0.0, np.clip(X @ b, -30.0, 30.0)) - y * np.clip(X @ b, -30.0, 30.0)))
    return b, se, z, pval, acc, ll


def build_design(rows_in: list, mode: str, ycol: str = "handv"):
    y = np.array([1.0 if r[ycol] == "a" else 0.0 for r in rows_in], float)
    urn = np.array([1.0 if r["URN"] == "1" else 0.0 for r in rows_in], float)
    dep = np.array([max(0.0, r["depth"]) for r in rows_in], float)
    ldep = np.log1p(dep / 10.0)
    absv = np.array([r["abs_v"] for r in rows_in], float)
    sv = np.array([r["signed_v"] for r in rows_in], float)
    if mode == "m1":
        return np.column_stack([np.ones(len(y)), urn]), y, ["const", "URN"]
    if mode == "m2":
        return np.column_stack([np.ones(len(y)), urn, ldep, absv]), y, ["const", "URN", "log_depth", "abs_v"]
    if mode == "m2_depth_only":
        return np.column_stack([np.ones(len(y)), ldep]), y, ["const", "log_depth"]
    if mode == "m3":
        tags = sorted(set(r["tag"] for r in rows_in))
        cols = [np.ones(len(y)), urn, ldep, dep / 100.0, absv, sv]
        names = ["const", "URN", "log_depth", "depth_100m", "abs_v", "signed_v"]
        for t in tags[1:]:
            cols.append(np.array([1.0 if r["tag"] == t else 0.0 for r in rows_in], float))
            names.append(f"tag_{t}")
        return np.column_stack(cols), y, names
    raise ValueError(mode)


def cluster_bootstrap_logit(rows_in: list, mode: str, cluster_key, ycol: str, reps: int, seed: int):
    rng = np.random.default_rng(seed)
    groups = defaultdict(list)
    for r in rows_in:
        groups[cluster_key(r)].append(r)
    keys = sorted(groups)
    b_urn, b_dep = [], []
    for _ in range(reps):
        samp_keys = [keys[i] for i in rng.integers(0, len(keys), len(keys))]
        samp = [r for k in samp_keys for r in groups[k]]
        X, y, _ = build_design(samp, mode=mode, ycol=ycol)
        b, _, _, _, _, _ = fit_logit(X, y, l2=1e-3 if mode == "m3" else 1e-4)
        b_urn.append(float(b[1]))
        b_dep.append(float(b[2]))
    bu = np.array(b_urn)
    bd = np.array(b_dep)
    p_urn = float(2.0 * min(np.mean(bu <= 0.0), np.mean(bu >= 0.0)))
    return {
        "n_clusters": len(keys),
        "reps": reps,
        "beta_urn_med": float(np.median(bu)),
        "beta_urn_ci95": [float(np.percentile(bu, 2.5)), float(np.percentile(bu, 97.5))],
        "p_boot_urn": p_urn,
        "beta_logdepth_med": float(np.median(bd)),
        "beta_logdepth_ci95": [float(np.percentile(bd, 2.5)), float(np.percentile(bd, 97.5))],
    }


def cohen_kappa(n00: int, n01: int, n10: int, n11: int) -> float:
    tot = n00 + n01 + n10 + n11
    if tot == 0:
        return float("nan")
    po = (n00 + n11) / tot
    pe = ((n00 + n01) * (n00 + n10) + (n10 + n11) * (n01 + n11)) / (tot * tot)
    return (po - pe) / (1.0 - pe) if (1.0 - pe) > 0 else float("nan")


def main():
    ap = argparse.ArgumentParser(description="Audit S82R ship-noise (URN), S58B vowels, and S06 depth.")
    ap.add_argument("--results-xlsx", required=True, type=Path, help="Path to S82R Results.xlsx")
    ap.add_argument("--codasp-urn", required=True, type=Path, help="Path to S82R codasp_w_urn.csv")
    ap.add_argument("--s06", required=True, type=Path, help="Directory with S06 v2 .mat files")
    ap.add_argument("--boot-reps", type=int, default=1000, help="Bootstrap replicates (default 1000)")
    ap.add_argument("--json-out", type=Path, default=None, help="Optional JSON summary output path")
    args = ap.parse_args()

    x_rows = load_results_xlsx(args.results_xlsx)
    c_rows = load_codasp_urn(args.codasp_urn)
    by_tag = defaultdict(list)
    by_cnum = {}
    for r in x_rows:
        by_tag[r["tag"]].append(r)
        if r["cnum"]:
            by_cnum[r["cnum"]] = r

    s06_cache, fs_audit = load_s06_cache(args.s06, by_tag)

    joined = []
    for r in c_rows:
        cnum = r["codanum"].strip()
        if cnum not in by_cnum:
            continue
        x = by_cnum[cnum]
        dep, abs_v, signed_v = get_kin(s06_cache, x["tag"], x["tsto"])
        if dep is None:
            continue
        joined.append({**r, **x, "depth": dep, "abs_v": abs_v, "signed_v": signed_v})

    out = {"inputs": {"x_tagged_rows": len(x_rows), "codasp_urn_rows": len(c_rows), "joined_with_s06": len(joined), "s06_fs": fs_audit}}
    print(f"Loaded S82R Results.xlsx ({len(x_rows)} tagged rows), codasp_w_urn.csv ({len(c_rows)} rows), joined with S06: {len(joined)}")

    # --- CHECK 1: HYDROSTATIC DEPTH VS VOWEL ---
    print("\n=== CHECK 1: HYDROSTATIC DEPTH VS VOWELS (S58B + S06) ===")
    all_handv = [r for r in joined if r["handv"] in ("a", "i")]
    sub = [r for r in joined if r["handv"] in ("a", "i") and r["URN"] in ("0", "1")]
    sub_auto = [r for r in joined if r["autovbycoda"] in ("a", "i") and r["URN"] in ("0", "1")]

    a_all = [r for r in sub if r["handv"] == "a"]
    i_all = [r for r in sub if r["handv"] == "i"]
    p_dep_ai = float(mannwhitneyu([r["depth"] for r in a_all], [r["depth"] for r in i_all]).pvalue)
    p_vel_ai = float(mannwhitneyu([r["abs_v"] for r in a_all], [r["abs_v"] for r in i_all]).pvalue)
    X_do, y_do, _ = build_design(sub, "m2_depth_only", "handv")
    _, _, _, _, acc_do, _ = fit_logit(X_do, y_do)
    print(f"handv (URN 0/1, n={len(sub)}, a={len(a_all)}, i={len(i_all)}):")
    print(f"  a: med depth={np.median([r['depth'] for r in a_all]):.1f}m, med |v|={np.median([r['abs_v'] for r in a_all]):.3f} m/s")
    print(f"  i: med depth={np.median([r['depth'] for r in i_all]):.1f}m, med |v|={np.median([r['abs_v'] for r in i_all]):.3f} m/s")
    print(f"  MW p(depth)={p_dep_ai:.3e}, MW p(|v|)={p_vel_ai:.3e}, depth-only logistic acc={acc_do:.3f}")

    # Depth bins
    bins = [(0, 10), (10, 20), (20, 40), (40, 80), (80, 150), (150, 400)]
    bin_stats = []
    print("Fine depth bins (handv):")
    for lo, hi in bins:
        s = [r for r in sub if lo <= r["depth"] < hi]
        u0 = [r for r in s if r["URN"] == "0"]
        u1 = [r for r in s if r["URN"] == "1"]
        a0 = sum(r["handv"] == "a" for r in u0)
        a1 = sum(r["handv"] == "a" for r in u1)
        p0 = 100.0 * a0 / len(u0) if u0 else float("nan")
        p1 = 100.0 * a1 / len(u1) if u1 else float("nan")
        bin_stats.append({"bin": f"{lo}-{hi}m", "u0_a": a0, "u0_n": len(u0), "u0_pct": p0, "u1_a": a1, "u1_n": len(u1), "u1_pct": p1})
        print(f"  {lo:3d}-{hi:3d}m: URN=0 {a0:3d}/{len(u0):3d} ({p0:5.1f}% a) | URN=1 {a1:3d}/{len(u1):3d} ({p1:5.1f}% a)")

    # Descent vs Ascent vs Level symmetry
    phase_stats = {}
    print("Descent / Ascent / Level symmetry (handv, URN 0/1):")
    for pname, pred in [
        ("descending", lambda r: r["signed_v"] > 0.3),
        ("ascending", lambda r: r["signed_v"] < -0.3),
        ("level", lambda r: abs(r["signed_v"]) <= 0.3),
    ]:
        ps = [r for r in sub if pred(r)]
        sh = [r for r in ps if r["depth"] < 20.0]
        dp = [r for r in ps if r["depth"] >= 40.0]
        ash = sum(r["handv"] == "a" for r in sh)
        adp = sum(r["handv"] == "a" for r in dp)
        phase_stats[pname] = {
            "sh_a": ash, "sh_n": len(sh), "sh_pct": 100.0 * ash / len(sh),
            "dp_a": adp, "dp_n": len(dp), "dp_pct": 100.0 * adp / len(dp),
        }
        print(f"  {pname:<12}: <20m {ash:3d}/{len(sh):3d} ({100.0*ash/len(sh):5.1f}% a) -> >=40m {adp:3d}/{len(dp):3d} ({100.0*adp/len(dp):5.1f}% a)")

    # Within-whale depth switch (all handv and URN=0 only)
    by_t_all = defaultdict(list)
    for r in all_handv:
        by_t_all[r["tag"]].append(r)
    within_all, within_u0 = [], []
    print("Within-whale depth switch (<20m -> >=40m):")
    for tag in sorted(by_t_all):
        sh = [r for r in by_t_all[tag] if r["depth"] < 20.0]
        dp = [r for r in by_t_all[tag] if r["depth"] >= 40.0]
        if len(sh) >= 5 and len(dp) >= 5:
            p_sh = 100.0 * np.mean([r["handv"] == "a" for r in sh])
            p_dp = 100.0 * np.mean([r["handv"] == "a" for r in dp])
            within_all.append({"tag": tag, "name": sh[0]["name"], "sh_a": sum(r["handv"]=="a" for r in sh), "sh_n": len(sh), "sh_pct": p_sh, "dp_a": sum(r["handv"]=="a" for r in dp), "dp_n": len(dp), "dp_pct": p_dp})
            print(f"  ALL   {tag} ({sh[0]['name']:<7}): <20m {sum(r['handv']=='a' for r in sh):3d}/{len(sh):3d} ({p_sh:5.1f}%) -> >=40m {sum(r['handv']=='a' for r in dp):3d}/{len(dp):3d} ({p_dp:5.1f}%)")
        sh0 = [r for r in sh if r["URN"] == "0"]
        dp0 = [r for r in dp if r["URN"] == "0"]
        if len(sh0) >= 5 and len(dp0) >= 5:
            p_sh0 = 100.0 * np.mean([r["handv"] == "a" for r in sh0])
            p_dp0 = 100.0 * np.mean([r["handv"] == "a" for r in dp0])
            within_u0.append({"tag": tag, "name": sh0[0]["name"], "sh_a": sum(r["handv"]=="a" for r in sh0), "sh_n": len(sh0), "sh_pct": p_sh0, "dp_a": sum(r["handv"]=="a" for r in dp0), "dp_n": len(dp0), "dp_pct": p_dp0})
    print(f"  Summary: ALL higher deep={sum(x['dp_pct']>x['sh_pct'] for x in within_all)}/{len(within_all)}; URN=0 only higher deep={sum(x['dp_pct']>x['sh_pct'] for x in within_u0)}/{len(within_u0)}")

    # Deep 'i' counterexamples
    deep_all = [r for r in sub if r["depth"] >= 40.0]
    deep_i = [r for r in deep_all if r["handv"] == "i"]
    deep_i_counts = Counter((r["tag"], r["bout"], r["URN"]) for r in deep_i)
    print(f"  Deep (>=40m) counterexamples: {len(deep_i)}/{len(deep_all)} 'i' codas; top clusters: {deep_i_counts.most_common(5)}")

    # --- CHECK 2: URN CONFOUNDING & SIMPSON'S PARADOX ---
    print("\n=== CHECK 2: URN DEPTH/SPEED CONFOUNDING & LOGISTIC CONTROLS ===")
    foc_x = []
    for r in x_rows:
        if r["focal"] == "1" and r["urn"] in ("0", "1"):
            dep, abs_v, _ = get_kin(s06_cache, r["tag"], r["tsto"])
            if dep is not None:
                foc_x.append({**r, "depth": dep, "abs_v": abs_v})
    fx0 = [r for r in foc_x if r["urn"] == "0"]
    fx1 = [r for r in foc_x if r["urn"] == "1"]
    p_urn_dep = float(mannwhitneyu([r["depth"] for r in fx0], [r["depth"] for r in fx1]).pvalue)
    p_urn_vel = float(mannwhitneyu([r["abs_v"] for r in fx0], [r["abs_v"] for r in fx1]).pvalue)
    print(f"All focal S82R+S06 (n={len(foc_x)}): URN=0 (n={len(fx0)}) med_d={np.median([r['depth'] for r in fx0]):.1f}m, med_|v|={np.median([r['abs_v'] for r in fx0]):.3f} m/s | URN=1 (n={len(fx1)}) med_d={np.median([r['depth'] for r in fx1]):.1f}m, med_|v|={np.median([r['abs_v'] for r in fx1]):.3f} m/s | p_d={p_urn_dep:.3e}, p_|v|={p_urn_vel:.3e}")

    # Stratified Fisher tests
    strata_out = {}
    for lbl, rows_s in [
        ("all_handv", sub),
        ("shallow_lt25m", [r for r in sub if r["depth"] < 25.0]),
        ("mid_25_100m", [r for r in sub if 25.0 <= r["depth"] < 100.0]),
        ("deep_ge100m", [r for r in sub if r["depth"] >= 100.0]),
        ("slow_lt0.4", [r for r in sub if r["abs_v"] < 0.4]),
        ("fast_ge0.8", [r for r in sub if r["abs_v"] >= 0.8]),
    ]:
        u0 = [r for r in rows_s if r["URN"] == "0"]
        u1 = [r for r in rows_s if r["URN"] == "1"]
        a0 = sum(r["handv"] == "a" for r in u0)
        a1 = sum(r["handv"] == "a" for r in u1)
        p0 = 100.0 * a0 / len(u0)
        p1 = 100.0 * a1 / len(u1)
        _, fp = fisher_exact([[a1, len(u1) - a1], [a0, len(u0) - a0]])
        strata_out[lbl] = {"u0_a": a0, "u0_n": len(u0), "u0_pct": p0, "u1_a": a1, "u1_n": len(u1), "u1_pct": p1, "diff_pp": p1 - p0, "fisher_p": float(fp)}
        print(f"  {lbl:<16}: U0 {a0:3d}/{len(u0):3d} ({p0:5.1f}%) | U1 {a1:3d}/{len(u1):3d} ({p1:5.1f}%) | diff={p1-p0:+5.1f}pp | Fisher p={fp:.3e}")

    # Logistic regressions + bootstraps
    logit_out = {}
    for ycol, rows_y in [("handv", sub), ("autovbycoda", sub_auto)]:
        logit_out[ycol] = {}
        for mode in ("m1", "m2", "m3"):
            X, y, names = build_design(rows_y, mode, ycol)
            b, se, z, pval, acc, ll = fit_logit(X, y, l2=1e-3 if mode == "m3" else 1e-4)
            entry = {
                "n": len(y), "acc": acc, "loglik": ll,
                "beta_urn": float(b[1]), "se_urn": float(se[1]), "z_urn": float(z[1]), "p_urn": float(pval[1]),
            }
            if mode != "m1":
                entry.update({"beta_logdepth": float(b[2]), "z_logdepth": float(z[2]), "p_logdepth": float(pval[2])})
            logit_out[ycol][mode] = entry
            print(f"  Logit {ycol:<11} {mode}: acc={acc:.3f}, beta_URN={b[1]:+.3f} (z={z[1]:+.2f}, p={pval[1]:.3e})" + (f", z_logdepth={z[2]:+.2f}" if mode != "m1" else ""))

    boot_date_m2 = cluster_bootstrap_logit(sub, "m2", lambda r: r["date"], "handv", args.boot_reps, seed=42)
    boot_bout_m2 = cluster_bootstrap_logit(sub, "m2", lambda r: (r["tag"], r["bout"]), "handv", args.boot_reps, seed=43)
    boot_bout_m3_h = cluster_bootstrap_logit(sub, "m3", lambda r: (r["tag"], r["bout"]), "handv", args.boot_reps, seed=44)
    boot_bout_m3_a = cluster_bootstrap_logit(sub_auto, "m3", lambda r: (r["tag"], r["bout"]), "autovbycoda", args.boot_reps, seed=45)
    print(f"  Date-cluster boot M2 (handv, {args.boot_reps} reps): beta_URN={boot_date_m2['beta_urn_med']:+.3f} CI95={boot_date_m2['beta_urn_ci95']} p={boot_date_m2['p_boot_urn']:.3f} | beta_logdepth CI95={boot_date_m2['beta_logdepth_ci95']}")
    print(f"  Bout-cluster boot M2 (handv, {args.boot_reps} reps): beta_URN={boot_bout_m2['beta_urn_med']:+.3f} CI95={boot_bout_m2['beta_urn_ci95']} p={boot_bout_m2['p_boot_urn']:.3f}")
    print(f"  Bout-cluster boot M3 (handv, {args.boot_reps} reps): beta_URN={boot_bout_m3_h['beta_urn_med']:+.3f} CI95={boot_bout_m3_h['beta_urn_ci95']} p={boot_bout_m3_h['p_boot_urn']:.3f} | beta_logdepth CI95={boot_bout_m3_h['beta_logdepth_ci95']}")
    print(f"  Bout-cluster boot M3 (autov, {args.boot_reps} reps): beta_URN={boot_bout_m3_a['beta_urn_med']:+.3f} CI95={boot_bout_m3_a['beta_urn_ci95']} p={boot_bout_m3_a['p_boot_urn']:.3f}")

    # Pure bout-level test
    by_bout = defaultdict(list)
    for r in sub:
        by_bout[(r["tag"], r["bout"])].append(r)
    pure_bouts = []
    for (tag, bt), rs in sorted(by_bout.items()):
        urns = set(r["URN"] for r in rs)
        if len(urns) != 1:
            continue
        pure_bouts.append({
            "tag": tag, "bout": bt, "urn": int(next(iter(urns))), "n": len(rs),
            "a_frac": float(np.mean([r["handv"] == "a" for r in rs])),
            "med_depth": float(np.median([r["depth"] for r in rs])),
            "med_v": float(np.median([r["abs_v"] for r in rs])),
            "med_dur": float(np.median([r["dur"] for r in rs])),
        })
    pb0 = [b for b in pure_bouts if b["urn"] == 0]
    pb1 = [b for b in pure_bouts if b["urn"] == 1]
    pb_sh0 = [b for b in pb0 if b["med_depth"] < 25.0]
    pb_sh1 = [b for b in pb1 if b["med_depth"] < 25.0]
    pb_dp0 = [b for b in pb0 if b["med_depth"] >= 25.0]
    pb_dp1 = [b for b in pb1 if b["med_depth"] >= 25.0]
    bout_out = {
        "n_pure_u0": len(pb0), "n_pure_u1": len(pb1),
        "unadj_p_a": float(mannwhitneyu([b["a_frac"] for b in pb0], [b["a_frac"] for b in pb1]).pvalue),
        "unadj_p_depth": float(mannwhitneyu([b["med_depth"] for b in pb0], [b["med_depth"] for b in pb1]).pvalue),
        "shallow_u0_n": len(pb_sh0), "shallow_u0_mean_a": float(np.mean([b["a_frac"] for b in pb_sh0])),
        "shallow_u1_n": len(pb_sh1), "shallow_u1_mean_a": float(np.mean([b["a_frac"] for b in pb_sh1])),
        "shallow_p_a": float(mannwhitneyu([b["a_frac"] for b in pb_sh0], [b["a_frac"] for b in pb_sh1]).pvalue),
        "deep_u0_n": len(pb_dp0), "deep_u0_mean_a": float(np.mean([b["a_frac"] for b in pb_dp0])),
        "deep_u1_n": len(pb_dp1), "deep_u1_mean_a": float(np.mean([b["a_frac"] for b in pb_dp1])),
        "deep_p_a": float(mannwhitneyu([b["a_frac"] for b in pb_dp0], [b["a_frac"] for b in pb_dp1]).pvalue),
    }
    print(f"  Pure bouts (n0={len(pb0)}, n1={len(pb1)}): unadj p(a)={bout_out['unadj_p_a']:.3e}, shallow(<25m) p(a)={bout_out['shallow_p_a']:.3f}, deep(>=25m) p(a)={bout_out['deep_p_a']:.3f}")

    # Duration by codatype + dialogue reply rate
    dur_out = {}
    for ctype in ("1+1+3", "5R1", "5R3"):
        s = [r for r in joined if r["codatype"] == ctype and r["URN"] in ("0", "1")]
        u0 = [r for r in s if r["URN"] == "0"]
        u1 = [r for r in s if r["URN"] == "1"]
        entry = {
            "n0": len(u0), "med0": float(np.median([r["dur"] for r in u0])),
            "n1": len(u1), "med1": float(np.median([r["dur"] for r in u1])),
            "p_all": float(mannwhitneyu([r["dur"] for r in u0], [r["dur"] for r in u1]).pvalue),
        }
        for slbl, lo, hi in [("shallow", -5, 25), ("deep", 25, 500)]:
            s0 = [r for r in u0 if lo <= r["depth"] < hi]
            s1 = [r for r in u1 if lo <= r["depth"] < hi]
            if len(s0) >= 3 and len(s1) >= 3:
                entry[slbl] = {"n0": len(s0), "med0": float(np.median([r["dur"] for r in s0])), "n1": len(s1), "med1": float(np.median([r["dur"] for r in s1])), "p": float(mannwhitneyu([r["dur"] for r in s0], [r["dur"] for r in s1]).pvalue)}
        dur_out[ctype] = entry
        print(f"  Duration {ctype}: U0={entry['med0']:.4f}s (n={entry['n0']}) vs U1={entry['med1']:.4f}s (n={entry['n1']}) | p={entry['p_all']:.3e}")

    # Dialogue reply rate (partner coda within 5s)
    foc_events = []
    for tag, rs in sorted(by_tag.items()):
        if tag not in s06_cache:
            continue
        rs_s = sorted(rs, key=lambda x: x["tsto"])
        for i, r in enumerate(rs_s):
            if r["focal"] != "1" or r["urn"] not in ("0", "1"):
                continue
            dep, abs_v, _ = get_kin(s06_cache, tag, r["tsto"])
            if dep is None:
                continue
            replied, lag = 0, None
            for j in range(i + 1, len(rs_s)):
                dt_s = rs_s[j]["tsto"] - r["tsto"]
                if dt_s > 5.0:
                    break
                if rs_s[j]["focal"] == "0":
                    replied, lag = 1, dt_s
                    break
            foc_events.append({"urn": int(r["urn"]), "depth": dep, "replied": replied, "lag": lag})
    reply_out = {}
    for lbl, sub_e in [("all", foc_events), ("shallow", [e for e in foc_events if e["depth"] < 25.0]), ("deep", [e for e in foc_events if e["depth"] >= 25.0])]:
        u0 = [e for e in sub_e if e["urn"] == 0]
        u1 = [e for e in sub_e if e["urn"] == 1]
        r0 = sum(e["replied"] for e in u0)
        r1 = sum(e["replied"] for e in u1)
        _, fp = fisher_exact([[r1, len(u1) - r1], [r0, len(u0) - r0]])
        l0 = [e["lag"] for e in u0 if e["lag"] is not None]
        l1 = [e["lag"] for e in u1 if e["lag"] is not None]
        lp = float(mannwhitneyu(l0, l1).pvalue)
        reply_out[lbl] = {"u0_r": r0, "u0_n": len(u0), "u0_pct": 100.0 * r0 / len(u0), "u0_lag": float(np.median(l0)), "u1_r": r1, "u1_n": len(u1), "u1_pct": 100.0 * r1 / len(u1), "u1_lag": float(np.median(l1)), "fisher_p": float(fp), "lag_p": lp}
        print(f"  Reply {lbl:<8}: U0 {r0}/{len(u0)} ({100.0*r0/len(u0):.1f}%, lag={np.median(l0):.2f}s) vs U1 {r1}/{len(u1)} ({100.0*r1/len(u1):.1f}%, lag={np.median(l1):.2f}s) | p={fp:.3f}, lag_p={lp:.3f}")

    # --- CHECK 3: SIMULTANEOUS TWO-TAG POSITIVE CONTROL FOR URN ---
    print("\n=== CHECK 3: SIMULTANEOUS TWO-TAG URN AGREEMENT ===")
    cross_tag_out = {}
    for win in (5.0, 15.0, 60.0):
        pooled = Counter()
        per_pair = {}
        for dt, ta, tb, off in PAIRED_ACOUSTIC_OFFSETS[:4]:
            ra = [r for r in by_tag[ta] if r["urn"] in ("0", "1")]
            rb = [r for r in by_tag[tb] if r["urn"] in ("0", "1")]
            mat = Counter()
            for a in ra:
                best = None
                for b in rb:
                    dt_s = abs(a["tsto"] - (b["tsto"] - off))
                    if dt_s <= win and (best is None or dt_s < best[0]):
                        best = (dt_s, b)
                if best:
                    mat[(a["urn"], best[1]["urn"])] += 1
                    pooled[(a["urn"], best[1]["urn"])] += 1
            n00, n01, n10, n11 = mat[("0", "0")], mat[("0", "1")], mat[("1", "0")], mat[("1", "1")]
            tot = n00 + n01 + n10 + n11
            dis = n01 + n10
            kap = cohen_kappa(n00, n01, n10, n11)
            per_pair[f"{ta}/{tb}"] = {"n": tot, "n00": n00, "n01": n01, "n10": n10, "n11": n11, "disagree": dis, "disagree_pct": 100.0 * dis / tot if tot else 0.0, "kappa": kap}
        n00, n01, n10, n11 = pooled[("0", "0")], pooled[("0", "1")], pooled[("1", "0")], pooled[("1", "1")]
        tot = n00 + n01 + n10 + n11
        dis = n01 + n10
        kap = cohen_kappa(n00, n01, n10, n11)
        cross_tag_out[f"win_{int(win)}s"] = {"n": tot, "n00": n00, "n01": n01, "n10": n10, "n11": n11, "disagree": dis, "disagree_pct": 100.0 * dis / tot, "kappa": kap, "pairs": per_pair}
        print(f"  Window <= {int(win):2d}s: pooled disagree={dis}/{tot} ({100.0*dis/tot:.1f}%), kappa={kap:+.3f}")
        if win == 15.0:
            for k, v in per_pair.items():
                print(f"    {k}: n={v['n']}, (00={v['n00']}, 01={v['n01']}, 10={v['n10']}, 11={v['n11']}), disagree={v['disagree']}/{v['n']} ({v['disagree_pct']:.1f}%), kappa={v['kappa']:+.3f}")

    # --- CHECK 4: TagOnTime 1-HOUR ERRORS, #NUM!, AND AIS_Data ---
    print("\n=== CHECK 4: TagOnTime 1-HOUR ERRORS, #NUM!, AND AIS_Data ===")
    clock_audit = []
    for dt, ta, tb, off in PAIRED_ACOUSTIC_OFFSETS:
        ton_a = by_tag[ta][0]["ton_s"]
        ton_b = by_tag[tb][0]["ton_s"]
        ton_diff = (ton_a - ton_b) if (ton_a is not None and ton_b is not None) else None
        err = (ton_diff - off) if ton_diff is not None else None
        clock_audit.append({"date": dt, "pair": f"{ta}/{tb}", "acoustic_off_s": off, "ton_diff_s": ton_diff, "discrepancy_s": err})
        print(f"  {dt} {ta}/{tb}: acoustic_off={off:+.1f}s, TagOn_diff={f'{ton_diff:+.1f}s' if ton_diff is not None else 'MISSING'}, discrepancy={f'{err:+.1f}s' if err is not None else 'NA'}")

    num_err = Counter(r["tag"] for r in x_rows if r["tplus"] == "#NUM!")
    print(f"  #NUM! errors in 'Tag on + TsTo': {dict(num_err)}")

    ais_cross = Counter((r["URN"], r["AIS_Data"]) for r in joined)
    print(f"  URN x AIS_Data: {dict(sorted(ais_cross.items()))}")
    ais_valid = [r for r in sub if r["AIS_Data"] in ("0", "1", "1*")]
    ais_out = {}
    for lbl, s in [("all", ais_valid), ("shallow", [r for r in ais_valid if r["depth"] < 25.0]), ("deep", [r for r in ais_valid if r["depth"] >= 100.0])]:
        c0 = [r for r in s if r["AIS_Data"] == "0"]
        c1 = [r for r in s if r["AIS_Data"] in ("1", "1*")]
        a0 = sum(r["handv"] == "a" for r in c0)
        a1 = sum(r["handv"] == "a" for r in c1)
        _, fp = fisher_exact([[a1, len(c1) - a1], [a0, len(c0) - a0]])
        ais_out[lbl] = {"a0": a0, "n0": len(c0), "p0": 100.0 * a0 / len(c0), "a1": a1, "n1": len(c1), "p1": 100.0 * a1 / len(c1), "diff_pp": 100.0 * a1 / len(c1) - 100.0 * a0 / len(c0), "fisher_p": float(fp)}
        print(f"  AIS {lbl:<8}: AIS=0 {a0}/{len(c0)} ({100.0*a0/len(c0):.1f}% a) vs AIS=1 {a1}/{len(c1)} ({100.0*a1/len(c1):.1f}% a) | diff={ais_out[lbl]['diff_pp']:+.1f}pp | p={fp:.3e}")

    out.update({
        "check1_depth_vowel": {
            "n_handv_urn01": len(sub), "depth_a_med_m": float(np.median([r["depth"] for r in a_all])),
            "depth_i_med_m": float(np.median([r["depth"] for r in i_all])), "mw_p_depth": p_dep_ai,
            "mw_p_abs_v": p_vel_ai, "depth_only_acc": acc_do, "bins": bin_stats,
            "ascent_descent_symmetry": phase_stats, "within_whale_all": within_all, "within_whale_urn0": within_u0,
            "deep_i_count": len(deep_i), "deep_total": len(deep_all), "deep_i_top": [(list(k), v) for k, v in deep_i_counts.most_common(5)],
        },
        "check2_urn_confounding": {
            "focal_n": len(foc_x), "u0_med_depth": float(np.median([r["depth"] for r in fx0])),
            "u1_med_depth": float(np.median([r["depth"] for r in fx1])), "p_depth": p_urn_dep,
            "u0_med_v": float(np.median([r["abs_v"] for r in fx0])), "u1_med_v": float(np.median([r["abs_v"] for r in fx1])),
            "p_v": p_urn_vel, "strata": strata_out, "logit": logit_out,
            "boot_date_m2": boot_date_m2, "boot_bout_m2": boot_bout_m2,
            "boot_bout_m3_handv": boot_bout_m3_h, "boot_bout_m3_autov": boot_bout_m3_a,
            "pure_bouts": bout_out, "duration": dur_out, "reply": reply_out,
        },
        "check3_cross_tag_urn": cross_tag_out,
        "check4_clock_and_ais": {
            "paired_clock_audit": clock_audit, "num_errors": dict(num_err),
            "urn_x_ais": {f"{k[0]}_{k[1]}": v for k, v in sorted(ais_cross.items())}, "ais_vowel": ais_out,
        },
    })
    if args.json_out:
        args.json_out.write_text(json.dumps(out, indent=2), encoding="utf-8")
        print(f"\nWrote JSON summary to {args.json_out}")


if __name__ == "__main__":
    main()
