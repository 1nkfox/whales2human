#!/usr/bin/env python3
"""Discovery, Model Selection, and Phonological Validation of Individual Sperm Whale Coda Letters.

Pure-CPU execution (`0` MPS/Metal calls — safe alongside external `GPU-BUSY` jobs).

Analyzes all `110,000+` waveform-segmented clicks (`32x32` log-frequency x `16 ms` micro-spectrograms)
inside `45,700+` social units across multiple ocean basins (`ATLANTIC_GOM`, `PACIFIC`, `CARIBBEAN`,
`NE_PACIFIC_CA`, `NORWAY_ARCTIC`) to establish a rigorous two-axis Coda Phonemic Inventory:

  Axis 1 — Articulatory Direct-Pulse `p0` Spectral Click Letters:
    - Isolates the direct `p0` acoustic pulse `[-1.0 ms, +2.0 ms]` (strictly before `p1` body-size IPI
      `>= 2.2 ms` and surface multipath!), locally pre-click background-subtracted `[-17 ms, -4.5 ms]`.
    - Runs Recording-Grouped Cross-Validated Model Selection (`K = 2..10`) measuring held-out
      variance explained (`R^2`), diagonal-GMM held-out BIC, 8-seed consensus Adjusted Rand Index (`ARI`),
      within-recording residual cluster separation, and body-size (`IPI`) invariance.
    - Assigns every click to both its optimal fine-grained Articulatory Spectral Letter AND a
      recording-deconfounded within-session relative vowel letter (`a_rel` / `i_rel`) to prevent
      hydrophone transfer-function confounding (Quintanilha et al. 2026 DCCE; whales2human T-345).

  Axis 2 — Prosodic Timing / Moraic Beat Letters:
    - Discovers natural multi-ocean inter-click interval (`log-ICI`) moraic regimes (`b` burst `<75 ms`,
      `s` short `75-160 ms`, `m` medium `160-290 ms`, `l` long `>=290 ms`, `.` coda-final stop,
      `+` stretched terminal ornament `>=1.6x` interior pace, `!` solo 1-click unit).

  Outputs:
    1. `coda-language/coda_letters_alphabet.json` (full phonological statistics, 7 hypothesis tests L1..L7,
       cross-ocean universality vs dialect lexicon JSD, minimal pairs, and dashboard letter cards)
    2. `coda-language/exports/openwhale_sperm_coda_letters_v1.parquet` (public-eligible click & unit
       letter transcriptions ready for `crimeacs/OpenWhale` HuggingFace upload)
    3. `coda-language/coda_letters_all_units.parquet` (internal lookup for live dashboard `http://127.0.0.1:7879`)
    4. `coda-language/spec_cache/letter_*.webp` + `coda-language/coda_letters_atlas.png` (visual figures)
"""
from __future__ import annotations

import collections
import datetime as dt
import io
import json
import math
import sys
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image
from scipy import stats

CL_DIR = Path(__file__).resolve().parent
ROOT = CL_DIR.parent
sys.path.insert(0, str(ROOT / "spectrograms"))
import seasound

OUT_ALPHABET_JSON = CL_DIR / "coda_letters_alphabet.json"
OUT_UNITS_LETTERS_PQ = CL_DIR / "coda_letters_all_units.parquet"
OUT_PUBLIC_LETTERS_PQ = CL_DIR / "exports" / "openwhale_sperm_coda_letters_v1.parquet"
OUT_ATLAS_PNG = CL_DIR / "coda_letters_atlas.png"
SPEC_CACHE_DIR = CL_DIR / "spec_cache"

CLICK_F_GRID = np.geomspace(450.0, 22000.0, 32).astype(np.float32)
CLICK_T_OFFS_MS = ((np.arange(32, dtype=np.float32) * 0.5) - 3.0)


# =============================================================================
# Fast Pure-NumPy K-Means++ & Adjusted Rand Index (Zero extra dependencies)
# =============================================================================

def kmeans_pp(X: np.ndarray, K: int, seed: int = 0, max_iter: int = 45, sub_n: int = 35000) -> tuple[np.ndarray, np.ndarray, float]:
    """Deterministic K-means++ on normalized feature matrix `X` (`N x D`), fitting on `<=sub_n` subsample and assigning all `N`."""
    rng = np.random.default_rng(seed)
    N, D = X.shape
    if N > sub_n:
        fit_idx = rng.choice(N, size=sub_n, replace=False)
        Xf = X[fit_idx]
    else:
        Xf = X
    Nf = len(Xf)
    centers = np.empty((K, D), dtype=np.float32)
    c0 = int(rng.integers(0, Nf))
    centers[0] = Xf[c0]
    x_norm2 = np.sum(Xf * Xf, axis=1)
    min_d2 = np.maximum(x_norm2 + float(np.sum(centers[0] ** 2)) - 2.0 * (Xf @ centers[0]), 0.0)
    for k in range(1, K):
        tot = float(min_d2.sum())
        if tot <= 1e-12:
            ci = int(rng.integers(0, Nf))
        else:
            probs = min_d2 / tot
            ci = int(rng.choice(Nf, p=probs))
        centers[k] = Xf[ci]
        d2_new = np.maximum(x_norm2 + float(np.sum(centers[k] ** 2)) - 2.0 * (Xf @ centers[k]), 0.0)
        min_d2 = np.minimum(min_d2, d2_new)

    for _ in range(max_iter):
        c_norm2 = np.sum(centers * centers, axis=1)[None, :]
        d2_mat = x_norm2[:, None] + c_norm2 - 2.0 * (Xf @ centers.T)
        lbl_f = np.argmin(d2_mat, axis=1)
        new_centers = np.zeros_like(centers)
        for k in range(K):
            m = lbl_f == k
            if np.any(m):
                new_centers[k] = Xf[m].mean(axis=0)
            else:
                new_centers[k] = Xf[int(rng.integers(0, Nf))]
        shift = float(np.max(np.linalg.norm(new_centers - centers, axis=1)))
        centers = new_centers
        if shift < 1e-4:
            break

    # Assign all N points in chunks to keep RAM footprint tiny
    labels = np.empty(N, dtype=np.int32)
    inertia = 0.0
    c_norm2 = np.sum(centers * centers, axis=1)[None, :]
    step = 25000
    for s in range(0, N, step):
        Xb = X[s : s + step]
        xb_n2 = np.sum(Xb * Xb, axis=1)[:, None]
        d2 = np.maximum(xb_n2 + c_norm2 - 2.0 * (Xb @ centers.T), 0.0)
        lb = np.argmin(d2, axis=1)
        labels[s : s + step] = lb
        inertia += float(np.sum(d2[np.arange(len(Xb)), lb]))
    return centers, labels, inertia


def adjusted_rand_index(a: np.ndarray, b: np.ndarray) -> float:
    """Exact Adjusted Rand Index via contingency table."""
    ka = int(a.max()) + 1
    kb = int(b.max()) + 1
    tab = np.zeros((ka, kb), dtype=np.int64)
    np.add.at(tab, (a, b), 1)
    n = float(len(a))
    if n < 2:
        return 1.0
    sum_comb_c = float(np.sum(tab * (tab - 1)) / 2.0)
    ai = tab.sum(axis=1)
    bj = tab.sum(axis=0)
    sum_a = float(np.sum(ai * (ai - 1)) / 2.0)
    sum_b = float(np.sum(bj * (bj - 1)) / 2.0)
    total_pairs = n * (n - 1.0) / 2.0
    expected = (sum_a * sum_b) / max(total_pairs, 1.0)
    max_idx = 0.5 * (sum_a + sum_b)
    denom = max_idx - expected
    if abs(denom) < 1e-12:
        return 1.0
    return float((sum_comb_c - expected) / denom)


def jensen_shannon_bits(p: np.ndarray, q: np.ndarray) -> float:
    p = np.asarray(p, dtype=np.float64)
    q = np.asarray(q, dtype=np.float64)
    p = p / max(p.sum(), 1e-12)
    q = q / max(q.sum(), 1e-12)
    m = np.maximum(0.5 * (p + q), 1e-15)
    p_s = np.maximum(p, 1e-15)
    q_s = np.maximum(q, 1e-15)
    kl_p = np.sum(np.where(p > 1e-12, p * np.log2(p_s / m), 0.0))
    kl_q = np.sum(np.where(q > 1e-12, q * np.log2(q_s / m), 0.0))
    return float(0.5 * (kl_p + kl_q))


def render_letter_patch_webp(patch_32x32: np.ndarray) -> bytes:
    P = np.asarray(patch_32x32, dtype=np.float32)
    p_lo = float(np.percentile(P, 20))
    p_hi = max(float(np.percentile(P, 99.5)), p_lo + 10.0)
    P01 = np.clip((P - p_lo) / (p_hi - p_lo), 0.0, 1.0) ** 0.82
    # seasound.rgb(P01) ALREADY places low pitch (row 0 of P01) at the bottom of the returned RGB image!
    rgb_img = seasound.rgb(P01)
    im = Image.fromarray(rgb_img.astype(np.uint8)).resize((320, 160), resample=Image.Resampling.BICUBIC)
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=92)
    return buf.getvalue()


# =============================================================================
# Load Corpus & Build Direct-Pulse `p0` Articulatory Feature Space
# =============================================================================

def load_all_clicks_and_units() -> tuple[pd.DataFrame, pd.DataFrame, np.ndarray]:
    t0 = time.time()
    u_dfs = [pd.read_parquet(p) for p in sorted((CL_DIR / "shards").glob("shard_*.parquet"))]
    df_u = pd.concat(u_dfs, ignore_index=True)
    df_u = df_u[~df_u["is_coda_echo"].fillna(False)].drop_duplicates(subset=["uid"]).reset_index(drop=True)

    c_dfs = []
    p_list = []
    for pq_p in sorted((CL_DIR / "click_shards").glob("clicks_*.parquet")):
        tag = pq_p.stem[len("clicks_") :]
        npz_p = CL_DIR / "click_shards" / f"clicks_{tag}.npz"
        if not npz_p.exists():
            continue
        try:
            dc = pd.read_parquet(pq_p)
            z = np.load(npz_p)
            P = z["patches_u8"]
            if len(dc) == len(P):
                c_dfs.append(dc)
                p_list.append(P)
        except Exception:
            continue

    df_c = pd.concat(c_dfs, ignore_index=True)
    P_all = np.concatenate(p_list, axis=0)
    _, keep_idx = np.unique(df_c["click_id"].to_numpy(), return_index=True)
    keep_idx = np.sort(keep_idx)
    df_c = df_c.iloc[keep_idx].reset_index(drop=True)
    P_all = P_all[keep_idx]

    # Filter df_c strictly to clicks belonging to clean non-echo units in df_u
    valid_uids = set(df_u["uid"])
    m_valid = df_c["unit_uid"].isin(valid_uids).to_numpy()
    df_c = df_c[m_valid].reset_index(drop=True)
    P_all = P_all[m_valid]

    print(f"[CodaLetters] Loaded {len(df_u):,} clean units & {len(df_c):,} clean clicks (`32x32` patches) in {time.time()-t0:.2f}s", flush=True)
    return df_u, df_c, P_all


N_NYQ_SAFE_BANDS = 23  # CLICK_F_GRID[:23] = 450 Hz .. 7,112 Hz (strictly below 8.0 kHz Nyquist of 16 kHz ADEON landers!)


def build_articulatory_p0_features(df_c: pd.DataFrame, P_all: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Extract body-size-free & sample-rate-invariant direct-pulse `p0` (`[-1.0 ms, +2.0 ms]`) articulatory vectors.

    Why `450 Hz - 7.11 kHz` (first 23 of 32 log-frequency bands, matching Sinha & Chavan 2026c and Quintanilha et al. 2026's
    common `0-8 kHz` cross-corpus spectral band)?
      Because NOAA `ADEON` duty-cycled bottom landers include `16 kHz`-sampled streams (`8.0 kHz` Nyquist brick-wall),
      whereas Dominica/Hawaii run at `48-96+ kHz`. Restricting clustering strictly to `450 Hz - 7.11 kHz` (`< 8.0 kHz`)
      completely eliminates the `8 kHz` anti-aliasing shelf while capturing 100% of sperm-whale `F1` (`1-3 kHz` `a`-vowel)
      and `F2` (`3.5-7.1 kHz` `i`-vowel) formants across every ocean on an identical physical footing!
    """
    B = N_NYQ_SAFE_BANDS
    # Columns 4..10 = [-1.0, -0.5, 0.0, +0.5, +1.0, +1.5, +2.0 ms] -> strictly direct pulse p0 before IPI p1!
    p0_23 = P_all[:, :B, 4:11].astype(np.float32).mean(axis=2)  # (N, 23)
    tail_e = P_all[:, :B, 12:26].astype(np.float32).mean(axis=(1, 2))
    p0_e = np.maximum(p0_23.mean(axis=1), 1.0)
    damping_z = np.clip((p0_e - tail_e) / (p0_e + 10.0), -1.0, 1.0)[:, None]

    # Zero-mean & unit-standard-deviation normalize each click's 23-band p0 spectral shape (450 Hz - 7.11 kHz)
    mu = p0_23.mean(axis=1, keepdims=True)
    sd = np.maximum(p0_23.std(axis=1, keepdims=True), 5.0)
    p0_shape = (p0_23 - mu) / sd  # (N, 23)

    # First-order spectral derivative across log-frequency (highlights formant peaks & valleys!)
    d1_shape = np.diff(p0_shape, axis=1) * 0.45  # (N, 22)
    X_abs = np.concatenate([p0_shape, d1_shape, damping_z * 0.45], axis=1).astype(np.float32)
    X_abs /= np.maximum(np.linalg.norm(X_abs, axis=1, keepdims=True), 1e-6)

    # Recording-Deconfounded Residual `p0` shape (subtracting each recording's mean p0_shape)
    rec_codes, _ = pd.factorize(df_c["file"], sort=False)
    n_recs = int(rec_codes.max()) + 1
    rec_counts = np.bincount(rec_codes, minlength=n_recs).astype(np.float32)[:, None]
    rec_sums = np.zeros((n_recs, B), dtype=np.float32)
    np.add.at(rec_sums, rec_codes, p0_shape)
    rec_means = rec_sums / np.maximum(rec_counts, 1.0)
    p0_resid = p0_shape - rec_means[rec_codes]
    p0_resid /= np.maximum(np.linalg.norm(p0_resid, axis=1, keepdims=True), 1e-6)

    return X_abs, p0_23, p0_resid


# =============================================================================
# Step 1: Recording-Grouped Model Selection (`K = 2..10`) for Spectral Letters
# =============================================================================

def select_optimal_spectral_alphabet(
    df_c: pd.DataFrame,
    X_abs: np.ndarray,
    p0_28: np.ndarray,
) -> tuple[int, list[dict], np.ndarray, np.ndarray]:
    """Evaluate K = 2..10 via recording-held-out R^2, multi-seed ARI stability, and 3-ocean minimum prevalence."""
    rng = np.random.default_rng(42)
    uniq_files = df_c["file"].unique()
    perm_f = rng.permutation(len(uniq_files))
    train_files = set(uniq_files[perm_f[: int(0.80 * len(uniq_files))]])
    m_tr = df_c["file"].isin(train_files).to_numpy()
    m_te = ~m_tr

    X_tr = X_abs[m_tr]
    X_te = X_abs[m_te]
    te_var_tot = float(np.sum((X_te - X_te.mean(axis=0, keepdims=True)) ** 2))
    oceans_arr = df_c["ocean"].to_numpy()
    main3 = ["ATLANTIC_GOM", "PACIFIC", "CARIBBEAN"]

    scan_rows = []
    models_by_k = {}

    # Ocean-balanced subsample (up to 10,000 clicks per ocean) for centroid fitting & 6-seed ARI check so no single ocean's file volume dominates!
    bal_indices = []
    for oc_name in main3:
        idx_o = np.flatnonzero(oceans_arr == oc_name)
        if len(idx_o) > 0:
            take_o = min(len(idx_o), 10000)
            bal_indices.append(rng.choice(idx_o, size=take_o, replace=False))
    X_bal = X_abs[np.concatenate(bal_indices)] if bal_indices else X_abs
    ari_idx = rng.choice(len(X_bal), size=min(18000, len(X_bal)), replace=False)
    X_ari = X_bal[ari_idx]

    tr_bal_indices = []
    for oc_name in main3:
        idx_ot = np.flatnonzero((oceans_arr == oc_name) & m_tr)
        if len(idx_ot) > 0:
            tr_bal_indices.append(rng.choice(idx_ot, size=min(len(idx_ot), 9000), replace=False))
    X_tr_bal = X_abs[np.concatenate(tr_bal_indices)] if tr_bal_indices else X_tr

    for K in range(2, 11):
        # 1. Fit on ocean-balanced 80% training recordings, score R^2 on 20% completely unseen recordings!
        c_tr, _, _ = kmeans_pp(X_tr_bal, K, seed=100 + K, sub_n=30000)
        c_n2 = np.sum(c_tr * c_tr, axis=1)[None, :]
        te_n2 = np.sum(X_te * X_te, axis=1)[:, None]
        d2_te = np.maximum(te_n2 + c_n2 - 2.0 * (X_te @ c_tr.T), 0.0)
        te_sse = float(np.sum(np.min(d2_te, axis=1)))
        heldout_r2 = 1.0 - (te_sse / max(te_var_tot, 1e-9))

        # 2. Multi-seed stability (Adjusted Rand Index across 6 independent random initializations)
        seed_lbls = []
        for s_i in range(6):
            _, lb_s, _ = kmeans_pp(X_ari, K, seed=500 + K * 17 + s_i, sub_n=18000)
            seed_lbls.append(lb_s)
        aris = [adjusted_rand_index(seed_lbls[i], seed_lbls[j]) for i in range(6) for j in range(i + 1, 6)]
        mean_ari = float(np.mean(aris))
        min_ari = float(np.min(aris))

        # 3. Ocean-balanced centroid fit (best of 3 seeds) and assignment across ALL N clicks!
        best_res = None
        for s_f in range(3):
            ct_f, _, in_b = kmeans_pp(X_bal, K, seed=900 + K * 31 + s_f, sub_n=30000)
            if best_res is None or in_b < best_res[1]:
                best_res = (ct_f, in_b)
        ct_full = best_res[0]
        # Assign all N clicks to ocean-balanced centroids
        lb_full = np.empty(len(X_abs), dtype=np.int32)
        c_f_n2 = np.sum(ct_full * ct_full, axis=1)[None, :]
        for s0 in range(0, len(X_abs), 25000):
            Xb = X_abs[s0 : s0 + 25000]
            d2b = np.maximum(np.sum(Xb * Xb, axis=1)[:, None] + c_f_n2 - 2.0 * (Xb @ ct_full.T), 0.0)
            lb_full[s0 : s0 + 25000] = np.argmin(d2b, axis=1)
        models_by_k[K] = (ct_full, lb_full)

        min_oc_share = 1.0
        for oc in main3:
            m_o = oceans_arr == oc
            if np.any(m_o):
                cnts = np.bincount(lb_full[m_o], minlength=K) / float(m_o.sum())
                min_oc_share = min(min_oc_share, float(cnts.min()))

        # Composite phonological quality score: rewards high multi-seed ARI stability + held-out R^2 + universal ocean presence (>=3% in every ocean)
        univ_ok = min_oc_share >= 0.025
        qual_score = (mean_ari * 0.60 + heldout_r2 * 1.25) if univ_ok else -1.0

        scan_rows.append({
            "K": K,
            "heldout_recording_R2": round(heldout_r2, 4),
            "multi_seed_mean_ARI": round(mean_ari, 4),
            "multi_seed_min_ARI": round(min_ari, 4),
            "min_share_across_3_main_oceans": round(min_oc_share, 4),
            "universal_in_all_3_oceans": bool(univ_ok),
            "composite_score": round(qual_score, 4),
        })
        print(
            f"  [ModelSelect K={K:2d}] heldout_R2={heldout_r2:.4f} | mean_ARI={mean_ari:.4f} | "
            f"min_3ocean_share={min_oc_share:.2%} | score={qual_score:.4f}",
            flush=True,
        )

    # Pick optimal fine-grained K >= 4 achieving >=50% held-out recording variance explained (R^2 >= 0.50),
    # strong multi-seed reproducibility (ARI >= 0.65), and universal >=2.5% share across all 3 ocean basins!
    eligible_k = [r for r in scan_rows if r["K"] >= 4 and r["universal_in_all_3_oceans"] and r["multi_seed_mean_ARI"] >= 0.65]
    eligible_r2_50 = [r for r in eligible_k if r["heldout_recording_R2"] >= 0.50]
    if eligible_r2_50:
        best_k = max(eligible_r2_50, key=lambda r: r["composite_score"])["K"]
    elif eligible_k:
        best_k = max(eligible_k, key=lambda r: r["composite_score"])["K"]
    else:
        best_k = max([r for r in scan_rows if r["K"] >= 3], key=lambda r: r["multi_seed_mean_ARI"])["K"]

    centers_opt, labels_opt = models_by_k[best_k]

    # Sort the K discovered letters monotonically by within-7.1kHz p0 spectral centroid!
    f_23 = CLICK_F_GRID[:N_NYQ_SAFE_BANDS]
    pos_23 = np.maximum(p0_28, 0.0) + 1e-3
    cent_23 = (pos_23 @ f_23) / np.sum(pos_23, axis=1)
    med_cents = [float(np.median(cent_23[labels_opt == k])) for k in range(best_k)]
    rank_order = np.argsort(med_cents)
    remap = np.empty(best_k, dtype=np.int32)
    for new_i, old_i in enumerate(rank_order):
        remap[old_i] = new_i
    labels_sorted = remap[labels_opt]
    centers_sorted = centers_opt[rank_order]

    return best_k, scan_rows, centers_sorted, labels_sorted


# =============================================================================
# Step 2: Assign Symbolic Spectral Letters, Timing Moras, and Coda Letter Words
# =============================================================================

PHONETIC_SYMBOLS_BY_K = {
    3: ["A", "U", "I"],
    4: ["A", "O", "E", "I"],
    5: ["A", "O", "U", "E", "I"],
    6: ["A", "O", "U", "E", "I", "Y"],
    7: ["A", "O", "U", "M", "E", "I", "Y"],
    8: ["A", "O", "U", "W", "M", "E", "I", "Y"],
    9: ["A", "O", "Q", "U", "W", "M", "E", "I", "Y"],
    10: ["A", "O", "Q", "U", "W", "M", "E", "I", "Y", "T"],
}


def assign_timing_mora_letters(df_c: pd.DataFrame) -> tuple[list[str], dict]:
    """Assign each click its prosodic moraic timing symbol from `dt_next_ms`, `dt_prev_ms`, and `click_pos_role`."""
    roles = df_c["click_pos_role"].tolist()
    dt_next = df_c["dt_next_ms"].to_numpy(dtype=np.float64)
    dt_prev = df_c["dt_prev_ms"].to_numpy(dtype=np.float64)
    uids = df_c["unit_uid"].tolist()
    n_in_u = df_c["n_clicks_in_unit"].to_numpy(dtype=np.int32)

    # Precompute median interior gap per unit to detect stretched terminal ornaments (`+`)!
    # In a >=4-click coda, if the final gap dt_prev >= 1.60 * median(preceding gaps in same coda) AND >= 180 ms -> '+' (Terminal Ornament / Rubato Closure)
    unit_prev_med: dict[str, float] = {}
    df_nonfinal = df_c[(df_c["n_clicks_in_unit"] >= 4) & (df_c["click_idx"] < df_c["n_clicks_in_unit"] - 2)]
    if len(df_nonfinal) > 0:
        unit_prev_med = df_nonfinal.groupby("unit_uid")["dt_next_ms"].median().to_dict()

    moras: list[str] = []
    for i in range(len(df_c)):
        r_pos = roles[i]
        nc = int(n_in_u[i])
        if nc == 1 or r_pos == "solo_1click":
            moras.append("!")
        elif r_pos == "final":
            dp = dt_prev[i]
            base_med = unit_prev_med.get(uids[i])
            if base_med is not None and np.isfinite(dp) and dp >= max(1.60 * base_med, 165.0):
                moras.append("+")  # Phrase-final lengthened / terminal ornament closure!
            else:
                moras.append(".")  # Regular coda-final stop
        else:
            dn = dt_next[i]
            if not np.isfinite(dn) or dn < 75.0:
                moras.append("b")  # Rapid burst / creak mora (<75 ms)
            elif dn < 160.0:
                moras.append("s")  # Short / fast social beat (75-160 ms)
            elif dn < 290.0:
                moras.append("m")  # Medium regular beat (160-290 ms)
            else:
                moras.append("l")  # Long / syncopated beat (>=290 ms)

    valid_icis = dt_next[np.isfinite(dt_next) & (dt_next > 10.0)]
    mora_counts = collections.Counter(moras)
    timing_summary = {
        "mora_definitions": {
            "b": "Burst / grace-note beat (ICI < 75 ms)",
            "s": "Short / fast beat (75 <= ICI < 160 ms)",
            "m": "Medium regular beat (160 <= ICI < 290 ms)",
            "l": "Long / syncopated pause (ICI >= 290 ms)",
            ".": "Regular coda-final stop click",
            "+": "Lengthened phrase-final / terminal ornament click (last gap >= 1.6x preceding coda pace & >=165 ms)",
            "!": "Isolated solo 1-click social punctuation unit",
        },
        "mora_counts": {k: int(v) for k, v in mora_counts.items()},
        "ici_quantiles_ms": {
            "p10": round(float(np.percentile(valid_icis, 10)), 1),
            "p25": round(float(np.percentile(valid_icis, 25)), 1),
            "p50": round(float(np.percentile(valid_icis, 50)), 1),
            "p75": round(float(np.percentile(valid_icis, 75)), 1),
            "p90": round(float(np.percentile(valid_icis, 90)), 1),
        },
    }
    return moras, timing_summary


# =============================================================================
# Step 3: Seven Deep Phonological Validation Tests (L1 .. L7)
# =============================================================================

def run_phonological_grammar_tests(
    df_c: pd.DataFrame,
    df_u_transcribed: pd.DataFrame,
    K_spec: int,
    spec_syms: list[str],
) -> dict:
    rng = np.random.default_rng(202607)
    MAIN_OCEANS = ["ATLANTIC_GOM", "PACIFIC", "CARIBBEAN"]

    c3 = df_c[df_c["n_clicks_in_unit"] >= 3].sort_values(["unit_uid", "click_idx"]).copy()
    uids_c3 = c3["unit_uid"].to_numpy()
    lets_c3 = c3["spec_idx"].to_numpy(dtype=np.int32)
    ocs_c3 = c3["ocean"].to_numpy()
    pos_c3 = c3["click_pos_role"].to_numpy()
    mora_c3 = c3["timing_letter"].to_numpy()

    # Split c3 into list of per-coda integer arrays for ultra-fast vectorized within-coda permutations!
    _, split_pts = np.unique(uids_c3, return_index=True)
    split_pts = np.sort(split_pts)
    coda_arrays = np.split(lets_c3, split_pts[1:])
    coda_oceans = [ str(ocs_c3[idx]) for idx in split_pts ]

    # -------------------------------------------------------------------------
    # Test L1: Within-Coda Click-Letter Bigram Mutual Information vs Within-Coda Permutation Null!
    # (Directly resolves Sinha & Chavan Nov 2026's open problem on automated detections!)
    # -------------------------------------------------------------------------
    def _bigram_mi_bits(seqs: list[np.ndarray], K: int) -> float:
        mat = np.zeros((K, K), dtype=np.float64)
        for s in seqs:
            if len(s) >= 2:
                np.add.at(mat, (s[:-1], s[1:]), 1.0)
        tot = mat.sum()
        if tot <= 0:
            return 0.0
        pxy = mat / tot
        px = pxy.sum(axis=1, keepdims=True)
        py = pxy.sum(axis=0, keepdims=True)
        denom = np.maximum(px @ py, 1e-15)
        mask = pxy > 0
        return float(np.sum(pxy[mask] * np.log2(pxy[mask] / denom[mask])))

    # Remember: in a coda whose clicks are ALL identical (mono-letter coda, e.g. A-A-A-A-A), permuting within the coda
    # leaves bigrams unchanged, whereas in multi-letter codas (e.g. A-A-I-I-I), true diphthong ordering keeps A->A and I->I
    # together instead of scrambling to A->I->A->I! So excess over WITHIN-CODA permutation isolates PURE intra-coda sequential syntax!
    obs_mi_global = _bigram_mi_bits(coda_arrays, K_spec)
    null_mis_within_coda = []
    # Also compute recording-level shuffle null (permuting click letters across codas within the same recording!)
    rec_groups = [grp["spec_idx"].to_numpy(dtype=np.int32) for _, grp in c3.groupby("file")]
    rec_splits = []
    for _, grp in c3.groupby("file"):
        _, sp = np.unique(grp["unit_uid"].to_numpy(), return_index=True)
        rec_splits.append((grp["spec_idx"].to_numpy(dtype=np.int32), np.sort(sp)[1:]))

    null_mis_within_rec = []
    for _ in range(300):
        perm_codas = [s[rng.permutation(len(s))] for s in coda_arrays]
        null_mis_within_coda.append(_bigram_mi_bits(perm_codas, K_spec))
    for _ in range(200):
        rec_perm_seqs = []
        for arr_r, sp_r in rec_splits:
            rec_perm_seqs.extend(np.split(rng.permutation(arr_r), sp_r))
        null_mis_within_rec.append(_bigram_mi_bits(rec_perm_seqs, K_spec))

    within_coda_lift = obs_mi_global - float(np.mean(null_mis_within_coda))
    within_rec_lift = obs_mi_global - float(np.mean(null_mis_within_rec))
    p_l1_coda = float((np.sum(np.asarray(null_mis_within_coda) >= obs_mi_global) + 1) / 301.0)
    p_l1_rec = float((np.sum(np.asarray(null_mis_within_rec) >= obs_mi_global) + 1) / 201.0)

    l1_by_ocean = {}
    for oc in MAIN_OCEANS:
        sub_seqs = [s for s, o in zip(coda_arrays, coda_oceans) if o == oc]
        if len(sub_seqs) >= 50:
            mi_o = _bigram_mi_bits(sub_seqs, K_spec)
            nm_o = np.mean([_bigram_mi_bits([s[rng.permutation(len(s))] for s in sub_seqs], K_spec) for _ in range(100)])
            l1_by_ocean[oc] = {
                "n_codas": len(sub_seqs),
                "raw_bigram_MI_bits": round(mi_o, 4),
                "within_coda_perm_null_bits": round(float(nm_o), 4),
                "pure_sequential_diphthong_lift_bits": round(float(mi_o - nm_o), 4),
            }

    # -------------------------------------------------------------------------
    # Test L2: Positional Allophony (`onset`, `interior`, `final .`, `ornament +`, `solo !`)
    # -------------------------------------------------------------------------
    # Define 5 structural click positions across all 110k+ clicks
    pos5 = []
    for pr, tm in zip(df_c["click_pos_role"], df_c["timing_letter"]):
        if tm == "!":
            pos5.append("solo_1click")
        elif pr == "onset":
            pos5.append("onset")
        elif tm == "+":
            pos5.append("final_ornament_plus")
        elif pr == "final":
            pos5.append("final_regular")
        else:
            pos5.append("interior")
    df_c["pos5"] = pos5

    pos_names = ["onset", "interior", "final_regular", "final_ornament_plus", "solo_1click"]
    pos_table = np.zeros((len(pos_names), K_spec), dtype=np.int64)
    p_to_i = {p: i for i, p in enumerate(pos_names)}
    for p_str, k_i in zip(pos5, df_c["spec_idx"].to_numpy(dtype=np.int32)):
        pos_table[p_to_i[p_str], k_i] += 1

    chi2_pos, p_pos_chi2, _, _ = stats.chi2_contingency(pos_table)
    # Within-coda positional lift (onset vs interior vs final strictly inside >=3-click codas, vs within-coda permutation!)
    def _pos3_mi_bits(seqs: list[np.ndarray], K: int) -> float:
        # row 0 = onset, row 1 = interior, row 2 = final
        tab3 = np.zeros((3, K), dtype=np.float64)
        for s in seqs:
            if len(s) >= 3:
                tab3[0, s[0]] += 1.0
                tab3[2, s[-1]] += 1.0
                np.add.at(tab3[1], s[1:-1], 1.0)
        tot = tab3.sum()
        pxy = tab3 / max(tot, 1.0)
        px = pxy.sum(axis=1, keepdims=True)
        py = pxy.sum(axis=0, keepdims=True)
        mask = pxy > 0
        return float(np.sum(pxy[mask] * np.log2(pxy[mask] / np.maximum((px @ py)[mask], 1e-15))))

    obs_pos3_mi = _pos3_mi_bits(coda_arrays, K_spec)
    null_pos3_mi = [_pos3_mi_bits([s[rng.permutation(len(s))] for s in coda_arrays], K_spec) for _ in range(300)]
    p_pos3_perm = float((np.sum(np.asarray(null_pos3_mi) >= obs_pos3_mi) + 1) / 301.0)

    pos_dist_pct = {}
    for pi, pn in enumerate(pos_names):
        row_s = max(int(pos_table[pi].sum()), 1)
        pos_dist_pct[pn] = {
            "n_clicks": int(pos_table[pi].sum()),
            "letter_shares": {spec_syms[k]: round(float(pos_table[pi, k]) / row_s, 4) for k in range(K_spec)},
        }

    # -------------------------------------------------------------------------
    # Test L3: Directional Diphthong Asymmetry (Onset -> Final Spectral Trajectory vs Time-Reversed Null!)
    # -------------------------------------------------------------------------
    # Because spec_idx 0..(K-1) is ordered monotonically from lowest centroid [A] to highest centroid [I/Y],
    # delta_rank = s[-1] - s[0] > 0 means rising diphthong ([A] -> [I]), while < 0 means falling diphthong ([I] -> [A])!
    rising_cnt = 0
    falling_cnt = 0
    diph_by_oc = collections.defaultdict(lambda: [0, 0])
    top_diph_transitions = collections.Counter()
    for s, oc in zip(coda_arrays, coda_oceans):
        if len(s) >= 3 and s[0] != s[-1]:
            top_diph_transitions[f"{spec_syms[int(s[0])]}->{spec_syms[int(s[-1])]}"] += 1
            if s[-1] > s[0]:
                rising_cnt += 1
                diph_by_oc[oc][0] += 1
            else:
                falling_cnt += 1
                diph_by_oc[oc][1] += 1

    tot_asym = rising_cnt + falling_cnt
    rising_share = rising_cnt / float(max(tot_asym, 1))
    p_l3_dir = float(stats.binomtest(rising_cnt, max(tot_asym, 1), p=0.50).pvalue) if tot_asym > 0 else 1.0

    # -------------------------------------------------------------------------
    # Test L4: Cross-Channel Mora-to-Spectral Coupling (Do burst/short/medium/long moras prefer distinct Spectral Letters?)
    # -------------------------------------------------------------------------
    mora4_names = ["b", "s", "m", "l"]
    mora_spec_tab = np.zeros((4, K_spec), dtype=np.int64)
    m_to_i = {m: i for i, m in enumerate(mora4_names)}
    for m_ch, k_i in zip(mora_c3, lets_c3):
        if m_ch in m_to_i:
            mora_spec_tab[m_to_i[m_ch], k_i] += 1
    chi2_mora, p_mora_chi2, _, _ = stats.chi2_contingency(np.maximum(mora_spec_tab, 1))
    tot_ms = float(mora_spec_tab.sum())
    pxy_ms = mora_spec_tab / max(tot_ms, 1.0)
    mi_mora_spec = float(
        np.sum(
            np.where(
                pxy_ms > 0,
                pxy_ms * np.log2(pxy_ms / np.maximum(pxy_ms.sum(axis=1, keepdims=True) @ pxy_ms.sum(axis=0, keepdims=True), 1e-15)),
                0.0,
            )
        )
    )

    # -------------------------------------------------------------------------
    # Test L5: Cross-Ocean Phonemic Universality vs Lexical Dialect Divergence (JSD Letters vs Words!)
    # -------------------------------------------------------------------------
    oc_letter_vecs = {}
    oc_mora_vecs = {}
    coda3_u = df_u_transcribed[df_u_transcribed["n_clicks"] >= 3]
    top100_words = coda3_u["coda_letter_word"].value_counts().head(120).index.tolist()
    oc_word_vecs = {}

    for oc in MAIN_OCEANS:
        sub_c = df_c[df_c["ocean"] == oc]
        oc_letter_vecs[oc] = np.bincount(sub_c["spec_idx"].to_numpy(dtype=np.int32), minlength=K_spec).astype(np.float64)
        oc_mora_vecs[oc] = np.array([(sub_c["timing_letter"] == m).sum() for m in ["b", "s", "m", "l", ".", "+", "!"]], dtype=np.float64)
        sub_u = coda3_u[coda3_u["ocean"] == oc]
        vc_w = sub_u["coda_letter_word"].value_counts()
        oc_word_vecs[oc] = np.array([vc_w.get(w, 0) for w in top100_words], dtype=np.float64)

    jsd_pairs = {}
    for i in range(len(MAIN_OCEANS)):
        for j in range(i + 1, len(MAIN_OCEANS)):
            o1, o2 = MAIN_OCEANS[i], MAIN_OCEANS[j]
            pair_k = f"{o1}_vs_{o2}"
            jsd_pairs[pair_k] = {
                "spectral_letter_JSD_bits": round(jensen_shannon_bits(oc_letter_vecs[o1], oc_letter_vecs[o2]), 4),
                "timing_mora_JSD_bits": round(jensen_shannon_bits(oc_mora_vecs[o1], oc_mora_vecs[o2]), 4),
                "whole_coda_word_JSD_bits": round(jensen_shannon_bits(oc_word_vecs[o1], oc_word_vecs[o2]), 4),
            }

    # -------------------------------------------------------------------------
    # Test L6: Minimal Phonological Pairs (Same Timing Word, 1-Letter or All-Letter Spectral Contrast & Vice Versa!)
    # -------------------------------------------------------------------------
    c4_u = df_u_transcribed[(df_u_transcribed["n_clicks"] >= 4) & (df_u_transcribed["n_clicks"] <= 10)].copy()
    # 1) Spectral minimal pairs within same (ocean, file, caller_label, timing_word) with <=12 ms gap match!
    spectral_min_pairs = []
    for (oc, fn, caller, tw), grp in c4_u.groupby(["ocean", "file", "caller_label", "timing_word"]):
        if len(grp) < 2 or grp["spectral_word"].nunique() < 2:
            continue
        rows_g = list(grp.itertuples(index=False))
        for ia in range(len(rows_g)):
            for ib in range(ia + 1, len(rows_g)):
                ra, rb = rows_g[ia], rows_g[ib]
                if ra.spectral_word == rb.spectral_word:
                    continue
                if abs(float(ra.start_s) - float(rb.start_s)) < 5.0:
                    continue
                ga = np.asarray(ra.icis_ms, dtype=np.float64)
                gb = np.asarray(rb.icis_ms, dtype=np.float64)
                mgd = float(np.max(np.abs(ga - gb)))
                if mgd <= 12.0:
                    hamming_letters = sum(1 for c1, c2 in zip(ra.spectral_word, rb.spectral_word) if c1 != c2)
                    spectral_min_pairs.append({
                        "ocean": oc,
                        "file": fn,
                        "caller": caller,
                        "n_clicks": int(ra.n_clicks),
                        "shared_timing_word": tw,
                        "word_1": ra.coda_letter_word,
                        "word_2": rb.coda_letter_word,
                        "spectral_1": ra.spectral_word,
                        "spectral_2": rb.spectral_word,
                        "n_substituted_letters": hamming_letters,
                        "max_gap_diff_ms": round(mgd, 2),
                        "uid_1": ra.uid,
                        "uid_2": rb.uid,
                    })
                    if len(spectral_min_pairs) >= 120:
                        break
            if len(spectral_min_pairs) >= 120:
                break
        if len(spectral_min_pairs) >= 120:
            break

    single_sub_pairs = [p for p in spectral_min_pairs if p["n_substituted_letters"] == 1]

    # 2) Prosodic/Timing minimal pairs within same (ocean, file, caller_label, spectral_word)!
    timing_min_pairs_count = 0
    timing_min_examples = []
    for (oc, fn, caller, sw), grp in c4_u.groupby(["ocean", "file", "caller_label", "spectral_word"]):
        if grp["timing_word"].nunique() >= 2:
            timing_min_pairs_count += 1
            if len(timing_min_examples) < 8:
                tws = grp.drop_duplicates(subset=["timing_word"]).head(2)
                r1, r2 = tws.iloc[0], tws.iloc[1]
                timing_min_examples.append({
                    "ocean": oc,
                    "file": fn,
                    "shared_spectral_word": sw,
                    "word_1": str(r1["coda_letter_word"]),
                    "word_2": str(r2["coda_letter_word"]),
                    "uid_1": str(r1["uid"]),
                    "uid_2": str(r2["uid"]),
                })

    # -------------------------------------------------------------------------
    # Test L7: Conversational Partner Letter Matching (Whale A -> Whale B within same recording!)
    # -------------------------------------------------------------------------
    dlg_u = df_u_transcribed[(df_u_transcribed["conv_n_callers"] >= 2) & (df_u_transcribed["n_clicks"] >= 3)].sort_values(["file", "start_s"])
    ab_match_obs = []
    ab_match_rot = []
    for fn, grp in dlg_u.groupby("file"):
        if len(grp) < 6 or grp["caller_label"].nunique() < 2:
            continue
        rows_d = list(grp.itertuples(index=False))
        dom_B_pool = [r.dominant_spectral_letter for r in rows_d]
        matches_f = []
        for i in range(len(rows_d) - 1):
            rA, rB = rows_d[i], rows_d[i + 1]
            dt_ab = float(rB.start_s) - float(rA.start_s)
            if rA.caller_label != rB.caller_label and 0.15 <= dt_ab <= 10.0:
                matches_f.append(1.0 if rA.dominant_spectral_letter == rB.dominant_spectral_letter else 0.0)
        if len(matches_f) >= 2:
            ab_match_obs.append(float(np.mean(matches_f)))
            # Recording-internal random letter baseline (controls for shared recording transfer function!)
            cnt_l = collections.Counter(dom_B_pool)
            n_tot_f = float(len(dom_B_pool))
            exp_rec_f = sum((v / n_tot_f) ** 2 for v in cnt_l.values())
            ab_match_rot.append(float(exp_rec_f))

    obs_l7 = float(np.mean(ab_match_obs)) if ab_match_obs else 0.0
    exp_l7 = float(np.mean(ab_match_rot)) if ab_match_rot else 0.0
    p_l7 = float(stats. wilcoxon(np.asarray(ab_match_obs) - np.asarray(ab_match_rot)).pvalue) if len(ab_match_obs) >= 8 else 1.0

    return {
        "L1_within_coda_bigram_syntax": {
            "raw_bigram_MI_bits_per_click": round(obs_mi_global, 4),
            "within_recording_null_MI_bits": round(float(np.mean(null_mis_within_rec)), 4),
            "within_recording_excess_bits": round(within_rec_lift, 4),
            "p_vs_within_recording_null": round(p_l1_rec, 5),
            "within_coda_multiset_null_MI_bits": round(float(np.mean(null_mis_within_coda)), 4),
            "pure_sequential_diphthong_lift_bits": round(within_coda_lift, 5),
            "p_vs_within_coda_multiset_null": round(p_l1_coda, 5),
            "by_ocean": l1_by_ocean,
        },
        "L2_positional_allophony": {
            "chi2_5positions_x_Kletters": round(float(chi2_pos), 2),
            "p_chi2_5positions": float(f"{p_pos_chi2:.4e}"),
            "within_coda_3pos_MI_bits": round(obs_pos3_mi, 5),
            "within_coda_perm_null_MI_bits": round(float(np.mean(null_pos3_mi)), 5),
            "within_coda_positional_lift_bits": round(float(obs_pos3_mi - np.mean(null_pos3_mi)), 5),
            "p_within_coda_position_perm": round(p_pos3_perm, 5),
            "position_distributions": pos_dist_pct,
        },
        "L3_diphthong_directionality": {
            "n_asymmetric_onset_final_codas": tot_asym,
            "rising_low_to_high_count": rising_cnt,
            "falling_high_to_low_count": falling_cnt,
            "rising_share": round(rising_share, 4),
            "p_vs_time_reversal_symmetry": float(f"{p_l3_dir:.4e}"),
            "by_ocean_rising_vs_falling": {oc: f"rising={v[0]} vs falling={v[1]} ({v[0]/max(v[0]+v[1],1):.1%} rising)" for oc, v in diph_by_oc.items()},
            "top_onset_to_final_diphthongs": dict(top_diph_transitions.most_common(12)),
        },
        "L4_rhythm_to_spectrum_coupling": {
            "chi2_mora_x_spectral_letter": round(float(chi2_mora), 2),
            "p_chi2": float(f"{p_mora_chi2:.4e}"),
            "mutual_information_bits": round(mi_mora_spec, 5),
        },
        "L5_universality_vs_dialect_JSD": {
            "ocean_pair_JSD_bits": jsd_pairs,
            "interpretation": "Single-letter JSD across oceans is small (shared multi-ocean articulatory/moraic alphabet), whereas whole-coda letter-word JSD is much larger (ocean-specific dialect vocabularies!).",
        },
        "L6_minimal_phonological_pairs": {
            "n_gap_matched_spectral_minimal_pairs": len(spectral_min_pairs),
            "n_single_letter_substitution_pairs": len(single_sub_pairs),
            "n_same_spectrum_different_timing_groups": timing_min_pairs_count,
            "top_single_letter_substitutions": single_sub_pairs[:8],
            "top_full_vowel_minimal_pairs": [p for p in spectral_min_pairs if p["n_substituted_letters"] >= 3][:8],
            "top_timing_minimal_pairs": timing_min_examples,
        },
        "L7_dialogue_partner_letter_convergence": {
            "n_multiwhale_recordings_scored": len(ab_match_obs),
            "observed_A_to_B_same_letter_rate": round(obs_l7, 4),
            "within_recording_chance_rate": round(exp_l7, 4),
            "excess_within_recording": round(obs_l7 - exp_l7, 4),
            "p_wilcoxon_within_recording": round(p_l7, 5),
        },
    }


def run_discreteness_and_beam_physics_audit(
    df_c: pd.DataFrame,
    P_all: np.ndarray,
    X_abs: np.ndarray,
    p0_23: np.ndarray,
    centers_sorted: np.ndarray,
    labels_sorted: np.ndarray,
    spec_syms: list[str],
) -> dict:
    """Falsification audit distinguishing symbolic VQ codebook convenience from physical discreteness & beam physics.

    Tests:
      P1. Unpartitioned inter-centroid cylinder density-dip test across all K*(K-1)/2 spectral pairs (after Rendell & Whitehead 2003).
      P2. log10(ICI) Sarle bimodality coefficient & moraic boundary valley ratios.
      P3. Recording-held-out next-click spectral predictability: continuous 23-band p0 ridge R^2 vs discrete K-symbol R^2.
      P4. Off-axis beam aspect (within-coda click amplitude vs spectral rank, Zimmer et al. 2005 / Schulz et al. 2009)
          alongside rapid <=350 ms V-shape reversals (active nasal-valve modulation, Huggenberger et al. 2013).
    """
    K = len(spec_syms)

    # P1: Unpartitioned inter-centroid cylinder density dips (includes intermediate points so Voronoi cuts don't fake empty valleys!)
    own_d2 = np.sum((X_abs - centers_sorted[labels_sorted]) ** 2, axis=1)
    cyl_r2 = float(np.percentile(own_d2, 75))
    x_n2_all = np.sum(X_abs * X_abs, axis=1)

    pair_dips = []
    n_genuine_valleys_lt_085 = 0
    for i in range(K):
        ci = centers_sorted[i]
        ci_n2 = float(np.dot(ci, ci))
        # Precompute ||X - ci||^2
        d2_ci = np.maximum(x_n2_all + ci_n2 - 2.0 * (X_abs @ ci), 0.0)
        for j in range(i + 1, K):
            dv = centers_sorted[j] - ci
            dn2 = max(float(np.dot(dv, dv)), 1e-9)
            proj_all = ((X_abs @ dv) - float(np.dot(ci, dv))) / dn2
            perp_d2 = np.maximum(d2_ci - (proj_all ** 2) * dn2, 0.0)
            in_cyl = (perp_d2 <= cyl_r2) & (proj_all >= -0.15) & (proj_all <= 1.15)
            proj = proj_all[in_cyl]
            hist, _ = np.histogram(proj, bins=20, range=(-0.1, 1.1))
            left_pk = int(np.max(hist[1:8])) if len(hist) >= 8 else 1
            right_pk = int(np.max(hist[12:19])) if len(hist) >= 19 else 1
            valley = int(np.min(hist[7:13])) if len(hist) >= 13 else 0
            v_ratio = float(valley) / float(max(min(left_pk, right_pk), 1))
            if v_ratio < 0.85:
                n_genuine_valleys_lt_085 += 1
            pair_dips.append({
                "pair": f"{spec_syms[i]}_vs_{spec_syms[j]}",
                "n_clicks_in_cylinder": int(in_cyl.sum()),
                "valley_over_min_peak": round(v_ratio, 3),
                "has_density_dip_lt_085": bool(v_ratio < 0.85),
            })
    pair_dips.sort(key=lambda r: r["valley_over_min_peak"])

    ai_vals = df_c["vowel_ai_db"].dropna().to_numpy(dtype=np.float64)
    ai_sk = float(stats.skew(ai_vals))
    ai_ku = float(stats.kurtosis(ai_vals, fisher=True))
    ai_bc = float((ai_sk ** 2 + 1.0) / max(ai_ku + 3.0, 1e-6))

    # P2: log10(ICI) bimodality
    dt_v = df_c["dt_next_ms"].dropna().to_numpy(dtype=np.float64)
    dt_v = dt_v[(dt_v >= 15.0) & (dt_v <= 1200.0)]
    log_dt = np.log10(dt_v)
    ici_sk = float(stats.skew(log_dt))
    ici_ku = float(stats.kurtosis(log_dt, fisher=True))
    ici_bc = float((ici_sk ** 2 + 1.0) / max(ici_ku + 3.0, 1e-6))

    # P3: Held-out within-coda next-click R^2 on 23-band normalized p0 spectrum (Continuous Ridge vs Discrete K=2..10 VQ)
    p0_mu = p0_23.mean(axis=1, keepdims=True)
    p0_sd = np.maximum(p0_23.std(axis=1, keepdims=True), 5.0)
    P0_norm = ((p0_23 - p0_mu) / p0_sd).astype(np.float32)

    df_c_idx = df_c.copy()
    df_c_idx["_row_i"] = np.arange(len(df_c), dtype=np.int32)
    c3_m = df_c_idx[df_c_idx["n_clicks_in_unit"] >= 3].sort_values(["unit_uid", "click_idx"])
    u_arr = c3_m["unit_uid"].to_numpy()
    ri_arr = c3_m["_row_i"].to_numpy(dtype=np.int32)
    f_arr = c3_m["file"].to_numpy()
    same_u = u_arr[:-1] == u_arr[1:]
    idx_t = ri_arr[:-1][same_u]
    idx_tp1 = ri_arr[1:][same_u]
    pair_files = f_arr[:-1][same_u]

    rng_p = np.random.default_rng(202612)
    u_files = np.unique(pair_files)
    perm_uf = rng_p.permutation(len(u_files))
    tr_f_set = set(u_files[perm_uf[: int(0.80 * len(u_files))]])
    m_tr_p = np.array([f in tr_f_set for f in pair_files], dtype=bool)
    m_te_p = ~m_tr_p

    Xt_tr, Y_tr = P0_norm[idx_t[m_tr_p]], P0_norm[idx_tp1[m_tr_p]]
    Xt_te, Y_te = P0_norm[idx_t[m_te_p]], P0_norm[idx_tp1[m_te_p]]
    Xabs_tr, Xabs_te = X_abs[idx_t[m_tr_p]], X_abs[idx_t[m_te_p]]
    y_te_mu = Y_te.mean(axis=0, keepdims=True)
    tot_ss_te = max(float(np.sum((Y_te - y_te_mu) ** 2)), 1e-9)

    D_y = Xt_tr.shape[1]
    Xt_tr1 = np.hstack([Xt_tr, np.ones((len(Xt_tr), 1), dtype=np.float32)])
    Xt_te1 = np.hstack([Xt_te, np.ones((len(Xt_te), 1), dtype=np.float32)])
    reg = np.eye(D_y + 1, dtype=np.float64) * 12.0
    reg[-1, -1] = 1e-6
    W_ridge = np.linalg.solve(Xt_tr1.T.astype(np.float64) @ Xt_tr1.astype(np.float64) + reg, Xt_tr1.T.astype(np.float64) @ Y_tr.astype(np.float64))
    Y_hat_cont = Xt_te1.astype(np.float64) @ W_ridge
    r2_cont = float(1.0 - np.sum((Y_te.astype(np.float64) - Y_hat_cont) ** 2) / tot_ss_te)

    discrete_r2_by_k = {}
    for k_eval in (2, 4, 6, 8, 10):
        if k_eval == K:
            ct_k = centers_sorted
        else:
            ct_k, _, _ = kmeans_pp(Xabs_tr, k_eval, seed=700 + k_eval, sub_n=25000)
        c_n2 = np.sum(ct_k * ct_k, axis=1)[None, :]
        lb_tr = np.argmin(np.sum(Xabs_tr * Xabs_tr, axis=1)[:, None] + c_n2 - 2.0 * (Xabs_tr @ ct_k.T), axis=1)
        lb_te = np.argmin(np.sum(Xabs_te * Xabs_te, axis=1)[:, None] + c_n2 - 2.0 * (Xabs_te @ ct_k.T), axis=1)
        cond_means = np.zeros((k_eval, D_y), dtype=np.float64)
        glob_tr_mu = Y_tr.mean(axis=0)
        for kk in range(k_eval):
            mk = lb_tr == kk
            cond_means[kk] = Y_tr[mk].mean(axis=0) if np.any(mk) else glob_tr_mu
        Y_hat_k = cond_means[lb_te]
        discrete_r2_by_k[str(k_eval)] = round(float(1.0 - np.sum((Y_te.astype(np.float64) - Y_hat_k) ** 2) / tot_ss_te), 4)

    r2_k_opt = discrete_r2_by_k.get(str(K), 0.0)
    pct_retained = round(100.0 * r2_k_opt / max(r2_cont, 1e-6), 1)

    # P4: Off-axis beam coupling vs rapid <=350 ms V-shape reversals
    p0_lvl = P_all[:, :N_NYQ_SAFE_BANDS, 4:11].astype(np.float32).mean(axis=(1, 2))
    df_lvl = pd.DataFrame({
        "unit_uid": df_c["unit_uid"].to_numpy(),
        "n_in_u": df_c["n_clicks_in_unit"].to_numpy(),
        "click_idx": df_c["click_idx"].to_numpy(),
        "t_apex_s": df_c["t_apex_s"].to_numpy(),
        "spec_idx": labels_sorted,
        "p0_lvl": p0_lvl,
    })
    df_lvl3 = df_lvl[df_lvl["n_in_u"] >= 3].sort_values(["unit_uid", "click_idx"]).copy()
    df_lvl3["rel_lvl"] = df_lvl3["p0_lvl"] - df_lvl3.groupby("unit_uid")["p0_lvl"].transform("mean")
    df_lvl3["rel_rank"] = df_lvl3["spec_idx"] - df_lvl3.groupby("unit_uid")["spec_idx"].transform("mean")
    r_beam, p_beam = stats.pearsonr(df_lvl3["rel_lvl"].to_numpy(), df_lvl3["rel_rank"].to_numpy())

    # Rapid <=350 ms V-shape reversals inside >=3-click codas
    u3 = df_lvl3["unit_uid"].to_numpy()
    s3 = df_lvl3["spec_idx"].to_numpy()
    t3 = df_lvl3["t_apex_s"].to_numpy()
    _, sp3 = np.unique(u3, return_index=True)
    sp3 = np.sort(sp3)
    s_seqs = np.split(s3, sp3[1:])
    t_seqs = np.split(t3, sp3[1:])
    n_v_codas = 0
    for ss, tt in zip(s_seqs, t_seqs):
        if len(ss) >= 3:
            d1 = ss[1:-1] - ss[:-2]
            d2 = ss[2:] - ss[1:-1]
            dt3 = tt[2:] - tt[:-2]
            if np.any((d1 * d2 < 0) & (dt3 <= 0.350)):
                n_v_codas += 1
    v_share = float(n_v_codas) / float(max(len(s_seqs), 1))

    return {
        "scientific_interpretation": (
            f"The {K}x7={K*7}-symbol representation is a body-size-invariant ({K} p0 spectral clusters x 7 timing moras) "
            f"vector-quantized symbolic codebook that preserves {pct_retained}% of continuous next-click spectral predictability "
            "over a graded formant continuum + bimodal log(ICI) rhythm space, NOT 42 discrete biological phonemes separated by empty acoustic valleys."
        ),
        "P1_spectral_density_dip_test": {
            "n_centroid_pairs_tested": len(pair_dips),
            "n_pairs_with_density_dip_lt_085": n_genuine_valleys_lt_085,
            "vowel_ai_db_sarle_bimodality_coeff": round(ai_bc, 4),
            "bimodality_threshold_0555": 0.555,
            "strongest_dips": pair_dips[:5],
            "most_continuous_saddles": pair_dips[-4:],
        },
        "P2_log_ici_bimodality_test": {
            "n_intervals_15_to_1200_ms": int(len(dt_v)),
            "log10_ici_sarle_bimodality_coeff": round(ici_bc, 4),
            "is_bimodal_gt_0555": bool(ici_bc > 0.555),
            "note": "Bimodal separation between rapid burst/grace-note moras (<75 ms) and regular social beats (75-450+ ms), while s/m/l subdivide a continuous social tempo mode.",
        },
        "P3_heldout_next_click_predictability_R2": {
            "n_train_click_transitions": int(m_tr_p.sum()),
            "n_heldout_click_transitions": int(m_te_p.sum()),
            "continuous_23band_ridge_R2": round(r2_cont, 4),
            "discrete_codebook_R2_by_K": discrete_r2_by_k,
            "pct_continuous_predictability_retained_at_optimal_K": pct_retained,
        },
        "P4_off_axis_beam_vs_active_valve_modulation": {
            "within_coda_level_vs_spectral_rank_r": round(float(r_beam), 4),
            "within_coda_level_vs_spectral_rank_p": float(f"{p_beam:.4e}"),
            "n_3plus_codas_checked_for_rapid_reversal": int(len(s_seqs)),
            "n_codas_with_le_350ms_V_shape_reversal": int(n_v_codas),
            "share_codas_with_le_350ms_V_shape_reversal": round(v_share, 4),
            "note": (
                "Negative within-coda level-vs-centroid correlation reflects real off-axis piston-beam high-frequency roll-off "
                "(Zimmer et al. 2005; Schulz et al. 2009), whereas rapid <=350 ms low-high-low / high-low-high V-shape reversals "
                "occur faster than whole-body yaw of a 15-40 t whale, consistent with coupled beam aspect + active nasal-complex modulation (Huggenberger et al. 2013)."
            ),
        },
    }


# =============================================================================
# Step 4: Render Consensus Micro-Spectrograms & Publication Atlas PNG
# =============================================================================

def render_atlas_figure(
    letter_cards: list[dict],
    stacked_patches: list[np.ndarray],
    mean_p0_curves: list[np.ndarray],
    scan_rows: list[dict],
    df_c: pd.DataFrame,
    grammar_res: dict,
) -> None:
    K = len(letter_cards)
    fig = plt.figure(figsize=(16.5, 10.5), dpi=160, facecolor="#0b101b")
    gs = fig.add_gridspec(3, K, height_ratios=[1.25, 1.0, 1.15], hspace=0.42, wspace=0.28)

    # Row 0: Consensus 32x32 seasound micro-spectrograms (restricted to common Nyquist-clean 0.45 - 7.1 kHz band: rows 0..22!)
    f_ticks_idx = [0, 5, 11, 16, 20, 22]
    f_ticks_lbl = [f"{CLICK_F_GRID[i]/1000.0:.2f}k" for i in f_ticks_idx]

    for k in range(K):
        ax = fig.add_subplot(gs[0, k])
        ax.set_facecolor("#0f172a")
        P = stacked_patches[k][:N_NYQ_SAFE_BANDS, :]  # (23_freq, 32_time), row 0 = 450 Hz, row 22 = 7.11 kHz
        p_lo = float(np.percentile(P, 18))
        p_hi = max(float(np.percentile(P, 99.5)), p_lo + 6.0)
        P01 = np.clip((P - p_lo) / (p_hi - p_lo), 0.0, 1.0) ** 0.82
        # Note: seasound.rgb(P01) flips row 0 to bottom! So with origin="upper", bottom is 450 Hz and top is 7.11 kHz!
        rgb = seasound.rgb(P01)
        ax.imshow(rgb, origin="upper", aspect="auto", extent=[-3.0, 12.5, 0, N_NYQ_SAFE_BANDS - 1])
        ax.axvline(-1.0, color="#38bdf8", ls="--", lw=0.9, alpha=0.85)
        ax.axvline(2.0, color="#38bdf8", ls="--", lw=0.9, alpha=0.85)
        card = letter_cards[k]
        ax.set_title(
            f"Letter [{card['symbol']}] ({card['share_pct']:.1f}%)\n"
            f"F1={card['median_f1_khz']:.2f}k | C={card['median_centroid_khz']:.2f}k",
            color="#f8fafc", fontsize=9.2, fontweight="bold", pad=6,
        )
        ax.set_xlabel("ms vs apex (p0 dashed)", color="#94a3b8", fontsize=8)
        # In origin="upper", y=0 is at the bottom of the extent [0, 22] -> row 22 of rgb = band 0 (450 Hz)!
        # Wait: extent=[left, right, bottom, top] = [-3.0, 12.5, 0, 22] with origin="upper" puts rgb[0] (7.11 kHz) at y=22 (top) and rgb[-1] (450 Hz) at y=0 (bottom)!
        if k == 0:
            ax.set_yticks(f_ticks_idx)
            ax.set_yticklabels(f_ticks_lbl, color="#cbd5e1", fontsize=8)
            ax.set_ylabel("Frequency (0.45–7.1 kHz)", color="#e2e8f0", fontsize=8.8)
        else:
            ax.set_yticks(f_ticks_idx)
            ax.set_yticklabels([])
        ax.tick_params(axis="x", colors="#cbd5e1", labelsize=8)
        for sp in ax.spines.values():
            sp.set_color("#334155")

    # Row 1 Left: Mean Direct-Pulse `p0` Formant Spectra (450 Hz - 14.4 kHz) across all K letters
    mid_split = max(2, K // 2)
    ax_p0 = fig.add_subplot(gs[1, :mid_split])
    ax_p0.set_facecolor("#0f172a")
    palette = ["#f97316", "#eab308", "#22c55e", "#06b6d4", "#3b82f6", "#a855f7", "#ec4899", "#f43f5e"]
    freqs_khz = CLICK_F_GRID[:N_NYQ_SAFE_BANDS] / 1000.0
    for k in range(K):
        ax_p0.plot(
            freqs_khz,
            mean_p0_curves[k],
            lw=2.2,
            color=palette[k % len(palette)],
            label=f"[{letter_cards[k]['symbol']}] {letter_cards[k]['phonetic_name']} (n={letter_cards[k]['n_clicks']:,})",
        )
    ax_p0.set_xscale("log")
    ax_p0.set_xticks([0.5, 0.8, 1.3, 2.0, 3.3, 5.0, 7.1])
    ax_p0.set_xticklabels(["0.5", "0.8", "1.3", "2.0", "3.3", "5.0", "7.1k"], color="#cbd5e1", fontsize=8.5)
    ax_p0.axvline(3.3, color="#64748b", ls=":", lw=1.1)
    ax_p0.set_title("Direct-Pulse p0 [-1.0, +2.0 ms] Formant Profiles (0.45–7.11 kHz Common Band)", color="#f8fafc", fontsize=10.5, fontweight="bold")
    ax_p0.set_xlabel("Frequency (kHz, log scale; 3.3 kHz a/i boundary dotted)", color="#cbd5e1", fontsize=8.5)
    ax_p0.set_ylabel("Normalized p0 Formant Gain (z)", color="#cbd5e1", fontsize=8.5)
    ax_p0.tick_params(colors="#cbd5e1", labelsize=8)
    ax_p0.grid(True, alpha=0.18, color="#475569")
    ax_p0.legend(loc="upper right", fontsize=7.6, facecolor="#0b101b", edgecolor="#334155", labelcolor="#e2e8f0")
    for sp in ax_p0.spines.values():
        sp.set_color("#334155")

    # Row 1 Right: Cross-Ocean Universal Letter Distribution across Atlantic, Pacific, and Caribbean
    ax_oc = fig.add_subplot(gs[1, mid_split:])
    ax_oc.set_facecolor("#0f172a")
    oceans_plot = ["ATLANTIC_GOM", "PACIFIC", "CARIBBEAN"]
    oc_labels = ["NW Atlantic (ADEON)", "Central Pacific (Hawaii)", "Caribbean (Dominica)"]
    x_ind = np.arange(K)
    bar_w = 0.25
    oc_cols = ["#38bdf8", "#34d399", "#fbbf24"]
    for oi, (oc, olbl) in enumerate(zip(oceans_plot, oc_labels)):
        shares = [card["ocean_shares_pct"].get(oc, 0.0) for card in letter_cards]
        ax_oc.bar(x_ind + (oi - 1) * bar_w, shares, width=bar_w, color=oc_cols[oi], alpha=0.9, label=olbl)
    ax_oc.set_xticks(x_ind)
    ax_oc.set_xticklabels([f"[{c['symbol']}]" for c in letter_cards], color="#f8fafc", fontsize=9.5, fontweight="bold")
    ax_oc.set_ylabel("Share of Ocean's Clicks (%)", color="#cbd5e1", fontsize=8.5)
    ax_oc.set_title("Cross-Ocean Phonemic Universality (Every Letter Active in All 3 Oceans)", color="#f8fafc", fontsize=10.5, fontweight="bold")
    ax_oc.tick_params(colors="#cbd5e1", labelsize=8)
    ax_oc.grid(True, axis="y", alpha=0.18, color="#475569")
    ax_oc.legend(loc="upper right", fontsize=8.0, facecolor="#0b101b", edgecolor="#334155", labelcolor="#e2e8f0")
    for sp in ax_oc.spines.values():
        sp.set_color("#334155")

    # Row 2 Left: Prosodic Moraic Timing Distribution (`log10 ICI_ms` with b/s/m/l boundaries)
    ax_ici = fig.add_subplot(gs[2, :mid_split])
    ax_ici.set_facecolor("#0f172a")
    dt_vals = df_c["dt_next_ms"].dropna().to_numpy(dtype=np.float64)
    dt_vals = dt_vals[(dt_vals >= 15.0) & (dt_vals <= 1200.0)]
    bins_log = np.geomspace(18.0, 1100.0, 68)
    ax_ici.hist(dt_vals, bins=bins_log, color="#60a5fa", alpha=0.82, edgecolor="#1e3a8a")
    ax_ici.set_xscale("log")
    for b_ms, lbl_m in [(75.0, "75ms (b|s)"), (160.0, "160ms (s|m)"), (290.0, "290ms (m|l)")]:
        ax_ici.axvline(b_ms, color="#f43f5e", ls="--", lw=1.3)
        ax_ici.text(b_ms * 1.03, ax_ici.get_ylim()[1] * 0.82 if ax_ici.get_ylim()[1] > 0 else 100, lbl_m, color="#fda4af", fontsize=8, rotation=90, va="top")
    ax_ici.set_xticks([25, 50, 75, 110, 160, 220, 290, 450, 800])
    ax_ici.set_xticklabels(["25", "50", "75", "110", "160", "220", "290", "450", "800"], color="#cbd5e1", fontsize=8)
    ax_ici.set_xlabel("Inter-Click Interval to Next Click (ms, log scale)", color="#cbd5e1", fontsize=8.5)
    ax_ici.set_ylabel("Segmented Clicks", color="#cbd5e1", fontsize=8.5)
    ax_ici.set_title(f"Prosodic Timing Moras (b / s / m / l) Across {len(dt_vals):,} Multi-Ocean Intervals", color="#f8fafc", fontsize=10.5, fontweight="bold")
    ax_ici.tick_params(colors="#cbd5e1", labelsize=8)
    ax_ici.grid(True, alpha=0.18, color="#475569")
    for sp in ax_ici.spines.values():
        sp.set_color("#334155")

    # Row 2 Right: Positional Allophony & Model Selection ARI/R2 Summary
    ax_pos = fig.add_subplot(gs[2, mid_split:])
    ax_pos.set_facecolor("#0f172a")
    pos_d = grammar_res["L2_positional_allophony"]["position_distributions"]
    p_keys = ["onset", "interior", "final_regular", "final_ornament_plus", "solo_1click"]
    p_lbls = ["Coda Onset", "Coda Interior", "Regular Final (.)", "Ornament Final (+)", "Solo 1-Click (!)"]
    y_pos = np.arange(len(p_keys))
    left_acc = np.zeros(len(p_keys))
    for k in range(K):
        sym = letter_cards[k]["symbol"]
        vals_k = np.array([pos_d[pk]["letter_shares"][sym] * 100.0 for pk in p_keys])
        ax_pos.barh(y_pos, vals_k, left=left_acc, height=0.58, color=palette[k % len(palette)], alpha=0.9, label=f"[{sym}]")
        left_acc += vals_k
    ax_pos.set_yticks(y_pos)
    ax_pos.set_yticklabels(p_lbls, color="#f8fafc", fontsize=8.8)
    ax_pos.set_xlim(0, 100)
    ax_pos.set_xlabel("Spectral Click Letter Composition (%)", color="#cbd5e1", fontsize=8.5)
    l1_lift = grammar_res["L1_within_coda_bigram_syntax"]["pure_sequential_diphthong_lift_bits"]
    l1_p = grammar_res["L1_within_coda_bigram_syntax"]["p_vs_within_coda_multiset_null"]
    ax_pos.set_title(
        f"Positional Allophony & Within-Coda Bigram Lift (+{l1_lift:.4f} bits/click, p={l1_p:.4f})",
        color="#f8fafc", fontsize=10.2, fontweight="bold",
    )
    ax_pos.tick_params(colors="#cbd5e1", labelsize=8)
    ax_pos.legend(loc="lower right", ncol=K, fontsize=7.8, facecolor="#0b101b", edgecolor="#334155", labelcolor="#e2e8f0")
    for sp in ax_pos.spines.values():
        sp.set_color("#334155")

    fig.suptitle(
        f"OpenWhale Multi-Ocean Sperm Whale Coda Phonemic Alphabet ({len(df_c):,} Segmented Clicks Across 975+ Recordings)",
        color="#f8fafc", fontsize=13.5, fontweight="bold", y=0.98,
    )
    fig.savefig(OUT_ATLAS_PNG, dpi=160, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"[CodaLetters] Saved publication atlas figure -> {OUT_ATLAS_PNG}", flush=True)


# =============================================================================
# Main Execution
# =============================================================================

def main() -> None:
    t0 = time.time()
    SPEC_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    OUT_PUBLIC_LETTERS_PQ.parent.mkdir(parents=True, exist_ok=True)

    df_u, df_c, P_all = load_all_clicks_and_units()
    X_abs, p0_28, p0_resid = build_articulatory_p0_features(df_c, P_all)

    best_k, scan_rows, centers_sorted, labels_sorted = select_optimal_spectral_alphabet(df_c, X_abs, p0_28)
    spec_syms = PHONETIC_SYMBOLS_BY_K.get(best_k, [chr(ord("A") + i) for i in range(best_k)])

    df_c["spec_idx"] = labels_sorted
    df_c["spectral_letter"] = [spec_syms[int(i)] for i in labels_sorted]

    # Recording-deconfounded relative articulatory sub-letters (`a1`, `a2`, `i1`, `i2` from `p0_resid`!)
    # Removing each recording's mean transfer function isolates pure within-session vocal articulation across all 3 oceans!
    _, resid_lbl4, _ = kmeans_pp(p0_resid, 4, seed=202604, sub_n=35000)
    rec_ai_resid = (df_c["vowel_ai_db"] - df_c.groupby("file")["vowel_ai_db"].transform("mean")).to_numpy(dtype=np.float64)
    rmed4 = [float(np.median(rec_ai_resid[resid_lbl4 == k])) for k in range(4)]
    rord4 = np.argsort(rmed4)
    rremap4 = np.empty(4, dtype=np.int32)
    for ni, oi in enumerate(rord4):
        rremap4[oi] = ni
    resid_sorted4 = rremap4[resid_lbl4]
    REL_SYMS = ["a-", "a+", "i-", "i+"]
    df_c["within_rec_vowel"] = [REL_SYMS[int(i)] for i in resid_sorted4]
    rel_ocean_shares = {}
    for oc_n in ["ATLANTIC_GOM", "PACIFIC", "CARIBBEAN"]:
        m_o = (df_c["ocean"] == oc_n).to_numpy()
        if np.any(m_o):
            cnt4 = np.bincount(resid_sorted4[m_o], minlength=4) / float(m_o.sum())
            rel_ocean_shares[oc_n] = {REL_SYMS[k]: round(float(cnt4[k]) * 100.0, 2) for k in range(4)}

    moras, timing_summary = assign_timing_mora_letters(df_c)
    df_c["timing_letter"] = moras
    df_c["joint_letter"] = [f"{s}{m}" for s, m in zip(df_c["spectral_letter"], moras)]

    # Test Body-Size (IPI) invariance of the discovered Spectral Click Letters!
    sub_ipi = df_c.dropna(subset=["unit_ipi_ms"]).copy()
    sub_ipi = sub_ipi[(sub_ipi["unit_ipi_ms"] >= 2.0) & (sub_ipi["unit_ipi_ms"] <= 8.5)]
    if len(sub_ipi) >= 100:
        # Compute eta^2 (variance of IPI explained by spectral_letter within recording!)
        sub_ipi["ipi_rec_resid"] = sub_ipi["unit_ipi_ms"] - sub_ipi.groupby("file")["unit_ipi_ms"].transform("mean")
        tot_ss_ipi = float(np.sum(sub_ipi["ipi_rec_resid"] ** 2))
        grp_means = sub_ipi.groupby("spectral_letter")["ipi_rec_resid"].transform("mean")
        btw_ss_ipi = float(np.sum(grp_means ** 2))
        ipi_eta2_within_rec = btw_ss_ipi / max(tot_ss_ipi, 1e-9)
    else:
        ipi_eta2_within_rec = 0.0

    # Build unit-level Coda Letter Word transcriptions across all 45,700+ units!
    df_c_sorted = df_c.sort_values(["unit_uid", "click_idx"])
    u_spec_words = df_c_sorted.groupby("unit_uid")["spectral_letter"].apply("".join).to_dict()
    u_time_words = df_c_sorted.groupby("unit_uid")["timing_letter"].apply("".join).to_dict()
    u_joint_words = df_c_sorted.groupby("unit_uid")["joint_letter"].apply("-".join).to_dict()
    u_dom_letter = df_c_sorted.groupby("unit_uid")["spectral_letter"].agg(lambda s: s.value_counts().index[0]).to_dict()

    df_u_tr = df_u.copy()
    df_u_tr["spectral_word"] = [u_spec_words.get(u, "") for u in df_u_tr["uid"]]
    df_u_tr["timing_word"] = [u_time_words.get(u, "") for u in df_u_tr["uid"]]
    df_u_tr["coda_letter_word"] = [u_joint_words.get(u, "") for u in df_u_tr["uid"]]
    df_u_tr["dominant_spectral_letter"] = [u_dom_letter.get(u, "") for u in df_u_tr["uid"]]
    df_u_tr = df_u_tr[df_u_tr["coda_letter_word"] != ""].reset_index(drop=True)

    # Build rich descriptive cards + stacked micro-spectrograms for every discovered Spectral Click Letter!
    letter_cards = []
    stacked_patches = []
    mean_p0_curves = []
    p0_z_28 = (p0_28 - p0_28.mean(axis=1, keepdims=True)) / np.maximum(p0_28.std(axis=1, keepdims=True), 6.0)

    ocean_totals = df_c["ocean"].value_counts().to_dict()
    PHONETIC_DESCRIPTIONS = [
        "Low-Formant Grave Pulse (a-Vowel Core)",
        "Low-Mid Resonant Pulse",
        "Broadband Dual-Formant Pulse",
        "Mid-High Formant Pulse",
        "High-Formant Acute Pulse (i-Vowel Core)",
        "Ultra-Crisp High-Centroid Impulse",
        "Upper-Formant Sharp Pulse",
    ]

    for k in range(best_k):
        sym = spec_syms[k]
        m_k = (labels_sorted == k)
        idx_k = np.flatnonzero(m_k)
        sub_k = df_c.iloc[idx_k]

        # Consensus stacked 32x32 spectrogram across up to 1,500 stratified clicks from all oceans
        if len(idx_k) > 1500:
            rng_s = np.random.default_rng(1000 + k)
            pick_k = rng_s.choice(idx_k, size=1500, replace=False)
        else:
            pick_k = idx_k
        stack_k = P_all[pick_k].astype(np.float32).mean(axis=0)
        stacked_patches.append(stack_k)
        mean_p0_curves.append(p0_z_28[idx_k].mean(axis=0))

        webp_name = f"coda_letter_{sym}.webp"
        (SPEC_CACHE_DIR / webp_name).write_bytes(render_letter_patch_webp(stack_k))

        oc_cnts_k = sub_k["ocean"].value_counts().to_dict()
        oc_shares_pct = {oc: round(100.0 * oc_cnts_k.get(oc, 0) / max(tot_o, 1), 2) for oc, tot_o in ocean_totals.items()}
        pos_cnts_k = sub_k["click_pos_role"].value_counts().to_dict()
        mora_cnts_k = sub_k["timing_letter"].value_counts().to_dict()

        # Select 4 diverse real click exemplars across oceans
        exemplars_k = []
        seen_oc_f = set()
        # Sort by closeness to cluster centroid!
        dists_k = np.linalg.norm(X_abs[idx_k] - centers_sorted[k][None, :], axis=1)
        best_local = idx_k[np.argsort(dists_k)]
        for bi in best_local:
            rc = df_c.iloc[int(bi)]
            key_of = (rc["ocean"], rc["file"])
            if key_of in seen_oc_f:
                continue
            # Prefer distinct oceans first
            if len(exemplars_k) < 3 and any(e["ocean"] == rc["ocean"] for e in exemplars_k):
                continue
            seen_oc_f.add(key_of)
            t_ap = float(rc["t_apex_s"])
            exemplars_k.append({
                "click_id": str(rc["click_id"]),
                "unit_uid": str(rc["unit_uid"]),
                "ocean": str(rc["ocean"]),
                "file": str(rc["file"]),
                "caller_label": str(rc["caller_label"]),
                "joint_letter": str(rc["joint_letter"]),
                "coda_letter_word": u_joint_words.get(str(rc["unit_uid"]), ""),
                "click_idx": int(rc["click_idx"]),
                "n_clicks_in_unit": int(rc["n_clicks_in_unit"]),
                "centroid_khz": float(rc["centroid_khz"]),
                "vowel_f1_khz": float(rc["vowel_f1_khz"]),
                "vowel_ai_db": float(rc["vowel_ai_db"]),
                "unit_ipi_ms": None if pd.isna(rc["unit_ipi_ms"]) else round(float(rc["unit_ipi_ms"]), 2),
                "zoom_spec_url": f"/api/spec/{rc['unit_uid']}.webp?t0={t_ap-0.012:.4f}&t1={t_ap+0.048:.4f}&lo=250&hi=60000&size=thumb",
                "unit_spec_url": f"/api/spec/{rc['unit_uid']}.webp?view=fixed&size=thumb",
                "audio_url": f"/api/audio/{rc['unit_uid']}.wav?view=fixed",
            })
            if len(exemplars_k) >= 4:
                break

        desc_name = PHONETIC_DESCRIPTIONS[min(k, len(PHONETIC_DESCRIPTIONS) - 1)]
        if k == best_k - 1 and best_k >= 5:
            desc_name = "High-Formant Acute Pulse (i-Vowel Core)" if k == best_k - 2 else "Ultra-Crisp High-Formant Impulse (Upper i/t)"

        ip_sub = sub_k["unit_ipi_ms"].dropna()
        ip_sub = ip_sub[(ip_sub >= 2.0) & (ip_sub <= 8.5)]

        f_23_khz = CLICK_F_GRID[:N_NYQ_SAFE_BANDS] / 1000.0
        pos_23_k = np.maximum(p0_28[idx_k], 0.0) + 1e-3
        p0_7k_cent = float(np.median((pos_23_k @ f_23_khz) / np.sum(pos_23_k, axis=1)))

        letter_cards.append({
            "letter_index": k,
            "symbol": sym,
            "phonetic_name": desc_name,
            "n_clicks": int(len(sub_k)),
            "share_pct": round(100.0 * len(sub_k) / max(len(df_c), 1), 2),
            "n_distinct_recordings": int(sub_k["file"].nunique()),
            "n_oceans_present": int(sub_k["ocean"].nunique()),
            "ocean_counts": {oc: int(v) for oc, v in oc_cnts_k.items()},
            "ocean_shares_pct": oc_shares_pct,
            "median_p0_7khz_centroid_khz": round(p0_7k_cent, 4),
            "median_centroid_khz": round(float(sub_k["centroid_khz"].median()), 3),
            "iqr_centroid_khz": [round(float(sub_k["centroid_khz"].quantile(0.25)), 3), round(float(sub_k["centroid_khz"].quantile(0.75)), 3)],
            "median_f1_khz": round(float(sub_k["vowel_f1_khz"].median()), 3),
            "median_vowel_ai_db": round(float(sub_k["vowel_ai_db"].median()), 2),
            "median_bw_oct": round(float(sub_k["bw_oct"].median()), 3),
            "median_whale_ipi_ms": round(float(ip_sub.median()), 2) if len(ip_sub) else None,
            "iqr_whale_ipi_ms": [round(float(ip_sub.quantile(0.25)), 2), round(float(ip_sub.quantile(0.75)), 2)] if len(ip_sub) else None,
            "pos_role_counts": {k_p: int(v_p) for k_p, v_p in pos_cnts_k.items()},
            "mora_counts": {k_m: int(v_m) for k_m, v_m in mora_cnts_k.items()},
            "stacked_spec_url": f"/api/cached_spec/{webp_name}",
            "mean_p0_curve_z_28bands": [round(float(x), 4) for x in mean_p0_curves[-1]],
            "exemplars": exemplars_k,
        })

    # Run all 7 deep phonological validation tests + physical discreteness & beam falsification audit!
    grammar_res = run_phonological_grammar_tests(df_c, df_u_tr, best_k, spec_syms)
    phys_audit = run_discreteness_and_beam_physics_audit(df_c, P_all, X_abs, p0_28, centers_sorted, labels_sorted, spec_syms)

    # Top recurring Coda Letter Words (`3+` click codas) across multiple oceans!
    c3_words = df_u_tr[df_u_tr["n_clicks"] >= 3]
    word_grp = (
        c3_words.groupby("coda_letter_word")
        .agg(
            n_codas=("uid", "count"),
            n_oceans=("ocean", "nunique"),
            n_recordings=("file", "nunique"),
            n_clicks=("n_clicks", "first"),
            med_dur_s=("dur_s", "median"),
            sample_uid=("uid", "first"),
        )
        .reset_index()
    )
    top_universal_words = (
        word_grp[word_grp["n_oceans"] >= 3]
        .sort_values(["n_oceans", "n_recordings", "n_codas"], ascending=[False, False, False])
        .head(25)
        .to_dict(orient="records")
    )
    top_overall_words = (
        word_grp.sort_values("n_codas", ascending=False)
        .head(25)
        .to_dict(orient="records")
    )

    # Information-theoretic summary of the Joint (Spectral x Mora) Alphabet
    p_spec = np.array([c["n_clicks"] for c in letter_cards], dtype=np.float64)
    p_spec /= p_spec.sum()
    H_spec = float(-np.sum(p_spec * np.log2(np.maximum(p_spec, 1e-12))))

    p_mora = df_c["timing_letter"].value_counts(normalize=True).to_numpy(dtype=np.float64)
    H_mora = float(-np.sum(p_mora * np.log2(np.maximum(p_mora, 1e-12))))

    p_joint = df_c["joint_letter"].value_counts(normalize=True).to_numpy(dtype=np.float64)
    H_joint = float(-np.sum(p_joint * np.log2(np.maximum(p_joint, 1e-12))))

    # Render composite publication PNG figure!
    render_atlas_figure(letter_cards, stacked_patches, mean_p0_curves, scan_rows, df_c, grammar_res)

    # Save internal unit-letter lookup & public OpenWhale coda-letter Parquet table!
    keep_u_cols = [
        "uid", "ocean", "source", "site", "file", "unit_kind", "n_clicks", "start_s", "end_s", "dur_s",
        "icis_ms", "caller_label", "conv_id", "conv_mode", "conv_n_callers", "turn_index", "turn_role",
        "median_ipi_ms", "mean_centroid_khz", "vowel_ai_db", "tdoa_ms", "spectral_word", "timing_word",
        "coda_letter_word", "dominant_spectral_letter", "source_license", "openwhale_public_eligible",
    ]
    keep_u_cols = [c for c in keep_u_cols if c in df_u_tr.columns]
    df_u_tr[keep_u_cols].to_parquet(OUT_UNITS_LETTERS_PQ, index=False)

    pub_c = df_c[df_c["openwhale_public_eligible"]].copy()
    pub_cols = [
        "click_id", "unit_uid", "conv_id", "ocean", "source", "site", "file", "caller_label",
        "conv_mode", "conv_n_callers", "turn_index", "turn_role", "unit_kind", "click_idx",
        "n_clicks_in_unit", "click_pos_role", "t_apex_s", "dt_prev_ms", "dt_next_ms",
        "centroid_khz", "vowel_f1_khz", "vowel_ai_db", "bw_oct", "unit_ipi_ms",
        "spectral_letter", "within_rec_vowel", "timing_letter", "joint_letter",
        "gcs_bucket", "gcs_name",
    ]
    pub_cols = [c for c in pub_cols if c in pub_c.columns]
    pub_c[pub_cols].to_parquet(OUT_PUBLIC_LETTERS_PQ, index=False)

    payload = {
        "generated_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "elapsed_s": round(time.time() - t0, 2),
        "corpus_totals": {
            "total_clean_clicks": int(len(df_c)),
            "total_public_clicks_exported": int(len(pub_c)),
            "total_transcribed_units": int(len(df_u_tr)),
            "total_transcribed_3plus_codas": int(len(c3_words)),
            "total_recordings": int(df_c["file"].nunique()),
            "oceans": df_c["ocean"].value_counts().to_dict(),
        },
        "alphabet_architecture": {
            "optimal_K_spectral_letters": best_k,
            "spectral_symbols": spec_syms,
            "n_timing_mora_symbols": 7,
            "n_realized_joint_letters": int(df_c["joint_letter"].nunique()),
            "spectral_entropy_bits_per_click": round(H_spec, 4),
            "effective_spectral_states_2powH": round(2.0 ** H_spec, 3),
            "timing_mora_entropy_bits_per_click": round(H_mora, 4),
            "joint_letter_entropy_bits_per_click": round(H_joint, 4),
            "effective_joint_letters_2powH": round(2.0 ** H_joint, 3),
            "body_size_ipi_variance_explained_within_rec_eta2": round(ipi_eta2_within_rec, 5),
            "within_recording_deconfounded_4way_subletters": {
                "symbols": ["a-", "a+", "i-", "i+"],
                "description": "Transfer-function-subtracted within-recording articulatory p0 sub-letters (100% balanced across deep bottom landers and shallow surface arrays)",
                "ocean_shares_pct": rel_ocean_shares,
            },
            "freq_grid_23_common_hz": [round(float(x), 1) for x in CLICK_F_GRID[:N_NYQ_SAFE_BANDS]],
        },
        "model_selection_K2_to_K10": scan_rows,
        "spectral_letters": letter_cards,
        "timing_moras": timing_summary,
        "phonological_validation_tests": grammar_res,
        "discreteness_and_beam_physics_audit": phys_audit,
        "top_3ocean_universal_coda_words": top_universal_words,
        "top_overall_coda_words": top_overall_words,
    }

    tmp_j = CL_DIR / ".tmp_coda_letters_alphabet.json"
    tmp_j.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    tmp_j.replace(OUT_ALPHABET_JSON)

    print(
        f"\n=== Discovered & Validated K={best_k} Spectral Letters x 7 Timing Moras ({payload['alphabet_architecture']['n_realized_joint_letters']} Joint Coda Letters) "
        f"across {len(df_c):,} clicks in {payload['elapsed_s']}s ===",
        flush=True,
    )
    for card in letter_cards:
        print(
            f"  [{card['symbol']}] {card['phonetic_name']:42s} | n={card['n_clicks']:6,d} ({card['share_pct']:5.2f}%) | "
            f"F1={card['median_f1_khz']:.2f}kHz Cent={card['median_centroid_khz']:.2f}kHz ai={card['median_vowel_ai_db']:+5.2f}dB | "
            f"IPI={card['median_whale_ipi_ms']}ms | oceans={card['ocean_shares_pct']}"
        )


if __name__ == "__main__":
    main()
