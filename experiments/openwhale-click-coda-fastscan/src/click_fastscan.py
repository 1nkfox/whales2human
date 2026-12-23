#!/usr/bin/env python3
"""Per-Click `fastscan` Engine: Runs Native Rust `fastscan` + `fastscan_coda` on EVERY Segmented Click.

For every individual segmented sperm-whale click (`1..N_clicks`, across `1-click` turns, `2-click` pairs,
and `3..45+` click codas in solo monologues and multi-whale conversations):
  1. Extracts a `32 x 32` log-frequency micro-spectrogram (`450 Hz - 22 kHz` x `[-3.0 ms, +13.0 ms]` at `0.5 ms`
     resolution around the sub-ms Hilbert apex `t_apex_s`), locally background-subtracted (`[-18 ms, -4 ms]`)
     and L2-unit normalized.
  2. Encodes TWO complementary `2,048`-bit `fastscan` fingerprints per click (256 bytes each):
     - `FP_CLICK_WAVEPRINT`: 2D `32 x 32` Haar wavelet print (`CORE.prints`, `K=128` -> 256 signed bits in 2048)
       capturing full click time-frequency morphology (`F1/F2` formants + `p0/p1/p2` multipulse resonance).
     - `FP_CLICK_PHONO_P0`: Body-size-free direct-pulse `p0` phonological spectrum (`[-1.2 ms, +2.0 ms]` strictly
       before `p1` IPI body-size delay!) + `a/i` formant slope (`K=192` bits in 2048 via cyclic SimHash), allowing
       whales of DIFFERENT body sizes (`IPI = 3.0 ms` vs `6.5 ms`) to match purely by vocal formant articulation!
  3. Runs BOTH native binaries across ALL segmented clicks:
     - `fastscan alike` (optional external NEON SIMD Tanimoto binary) (NEON SIMD Tanimoto all-pairs click graph)
       to measure cross-ocean click twins AND within-conversation `Whale A <-> Whale B` partner click convergence!
     - `coda-language/fastscan_coda discover` + `tally` against a 10-trial Spectral-Formant-Permutation Null
       (BH-FDR `q < 0.01`) to discover recurring Cross-Ocean Click Archetypes / Phonemes, stack their consensus
       `32 x 32` spectrograms, and test positional/conversational enrichment (`1-click` vs `opener` vs `final` vs `reply`).
"""
from __future__ import annotations

import collections
import datetime as dt
import hashlib
import io
import json
import math
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image
from scipy import signal

CL_DIR = Path(__file__).resolve().parent
ROOT = CL_DIR.parent
sys.path.insert(0, str(ROOT / "bootstrap"))
sys.path.insert(0, str(ROOT / "spectrograms"))
sys.path.insert(0, str(CL_DIR))

import core as CORE
import fastscan_engine as FSE
import seasound
from fingerprint_coda import encode_feature_matrix

CLICK_SHARDS_DIR = CL_DIR / "click_shards"
CLICK_RESULTS_PATH = CL_DIR / "click_fastscan_results.json"
CLICK_EDGES_PATH = CL_DIR / "click_fastscan_edges.parquet"
FASTSCAN_CODA_BIN = CL_DIR / "fastscan_coda"

OCEAN_LIST = ["CARIBBEAN", "NE_PACIFIC_CA", "PACIFIC", "ATLANTIC_GOM", "NORWAY_ARCTIC"]
OCEAN_TO_ID = {oc: i for i, oc in enumerate(OCEAN_LIST)}

# Precomputed log-spaced frequency grid (32 bands from 450 Hz to 22,000 Hz) for every click
CLICK_F_GRID = np.geomspace(450.0, 22000.0, 32).astype(np.float32)
# 32 time offsets (seconds) from -3.0 ms to +12.5 ms (0.50 ms step = 16.0 ms micro-window)
CLICK_T_OFFS = (np.arange(32, dtype=np.float32) * 0.0005) - 0.0030


def extract_click_patches_and_prints(
    x_mono: np.ndarray,
    sr: int,
    units: list[dict],
    source_meta: dict,
) -> tuple[list[dict], np.ndarray, np.ndarray, np.ndarray]:
    """Extract per-click metadata, `32x32` uint8 micro-spectrograms, `fp_waveprint` (`N x 256` u8),
    and `fp_phono_p0` (`N x 256` u8) for EVERY clean segmented click in `units`.
    """
    x = np.asarray(x_mono, dtype=np.float32)
    n_samp = len(x)
    clean_units = [u for u in units if not u.get("is_coda_echo", False)]
    if n_samp < 128 or not clean_units:
        z_fp = np.zeros((0, 256), dtype=np.uint8)
        z_p = np.zeros((0, 32, 32), dtype=np.uint8)
        return [], z_p, z_fp, z_fp

    # Short-window STFT bank parameters at native sample rate (1.6 ms Hann window for sharp 0.5 ms steps)
    win_n = max(32, int(round(0.0018 * sr)))
    if win_n % 2 == 1:
        win_n += 1
    half_w = win_n // 2
    hann = np.hanning(win_n).astype(np.float32)
    nfft = max(256, 1 << int(math.ceil(math.log2(win_n * 4))))
    freqs = np.fft.rfftfreq(nfft, d=1.0 / sr).astype(np.float32)
    hi_nyq = min(22000.0, 0.475 * sr)
    f_targets = np.minimum(CLICK_F_GRID, hi_nyq)
    f_idx = np.clip(np.searchsorted(freqs, f_targets) - 1, 0, len(freqs) - 2)
    f_alpha = ((f_targets - freqs[f_idx]) / np.maximum(freqs[f_idx + 1] - freqs[f_idx], 1e-5)).astype(np.float32)
    valid_band = (CLICK_F_GRID <= hi_nyq + 50.0).astype(np.float32)

    # Direct-pulse p0 window: [-1.2 ms, +2.0 ms] (strictly before p1 multipulse body-size IPI!)
    p0_pre = max(4, int(round(0.0012 * sr)))
    p0_post = max(8, int(round(0.0020 * sr)))
    p0_len = p0_pre + p0_post
    p0_hann = np.hanning(p0_len).astype(np.float32)
    p0_nfft = max(256, 1 << int(math.ceil(math.log2(p0_len * 4))))
    p0_freqs = np.fft.rfftfreq(p0_nfft, d=1.0 / sr).astype(np.float32)
    p0_idx = np.clip(np.searchsorted(p0_freqs, f_targets) - 1, 0, len(p0_freqs) - 2)
    p0_alpha = ((f_targets - p0_freqs[p0_idx]) / np.maximum(p0_freqs[p0_idx + 1] - p0_freqs[p0_idx], 1e-5)).astype(np.float32)

    click_rows: list[dict] = []
    patches_f32: list[np.ndarray] = []
    patches_u8: list[np.ndarray] = []
    phono_vecs: list[np.ndarray] = []

    bg_offs = np.linspace(-0.017, -0.0045, 6, dtype=np.float32)

    for u in clean_units:
        u_uid = str(u.get("uid") or "")
        ct_raw = u.get("click_times_s")
        cts = list(ct_raw) if ct_raw is not None else []
        m_c = len(cts)
        if m_c == 0:
            continue

        for ci, t_apex in enumerate(cts):
            t_ap = float(t_apex)
            center_i = int(round(t_ap * sr))
            if center_i < 4 or center_i >= n_samp - 4:
                continue

            # 1. Estimate local pre-click quiet spectrum [-17 ms .. -4.5 ms]
            bg_frames = np.zeros((len(bg_offs), win_n), dtype=np.float32)
            for bi, bo in enumerate(bg_offs):
                 s0 = int(round((t_ap + float(bo)) * sr)) - half_w
                 for k_s in range(win_n):
                     idx_s = min(max(s0 + k_s, 0), n_samp - 1)
                     bg_frames[bi, k_s] = x[idx_s]
            bg_frames -= bg_frames.mean(axis=1, keepdims=True)
            BG_S = np.abs(np.fft.rfft(bg_frames * hann[None, :], n=nfft)) ** 2
            bg_32 = BG_S[:, f_idx] * (1.0 - f_alpha[None, :]) + BG_S[:, f_idx + 1] * f_alpha[None, :]
            bg_log = np.median(np.log(bg_32 + 1e-18), axis=0)  # (32,)

            # 2. Extract 32 time slices across [-3.0 ms .. +12.5 ms] at 0.50 ms resolution
            t_centers = ((t_ap + CLICK_T_OFFS) * sr).round().astype(np.int64) - half_w
            offsets_mat = t_centers[:, None] + np.arange(win_n, dtype=np.int64)[None, :]
            offsets_mat = np.clip(offsets_mat, 0, n_samp - 1)
            frames = x[offsets_mat]
            frames = (frames - frames.mean(axis=1, keepdims=True)) * hann[None, :]
            S_mat = np.abs(np.fft.rfft(frames, n=nfft)) ** 2  # (32_time, nfft//2+1)
            P_32 = (S_mat[:, f_idx] * (1.0 - f_alpha[None, :]) + S_mat[:, f_idx + 1] * f_alpha[None, :]).T  # (32_freq, 32_time)
            Q = (np.log(P_32 + 1e-18) - bg_log[:, None]) * valid_band[:, None]
            Q = np.clip(Q, -1.5, 11.0).astype(np.float32)

            # Store uint8 micro-spectrogram (0..255) for consensus stacking & instant visualization
            q_max = max(float(np.percentile(Q, 99.2)), 2.5)
            q_u8 = np.clip((Q + 1.0) / (q_max + 1.0) * 255.0, 0, 255).astype(np.uint8)
            patches_u8.append(q_u8)
            patches_f32.append(Q.reshape(1024))

            # 3. Direct-pulse p0 [-1.2 ms .. +2.0 ms] body-size-free phonological spectrum!
            p0_a = center_i - p0_pre
            p0_idx_vec = np.clip(np.arange(p0_a, p0_a + p0_len, dtype=np.int64), 0, n_samp - 1)
            w_p0 = x[p0_idx_vec].astype(np.float32)
            w_p0 = (w_p0 - float(w_p0.mean())) * p0_hann
            S_p0 = np.abs(np.fft.rfft(w_p0, n=p0_nfft)) ** 2
            P0_32 = S_p0[p0_idx] * (1.0 - p0_alpha) + S_p0[p0_idx + 1] * p0_alpha
            p0_log = (np.log(P0_32 + 1e-18) - bg_log) * valid_band
            p0_pos = np.maximum(p0_log, 0.0)

            # Measure click centroid, F1 peak, RMS bandwidth, and a/i formant ratio from direct p0 pulse
            w_sum = float(np.sum(p0_pos)) + 1e-8
            log_f = np.log(CLICK_F_GRID)
            mean_lf = float(np.sum(log_f * p0_pos) / w_sum)
            cent_khz = float(math.exp(mean_lf) / 1000.0)
            bw_oct = float(math.sqrt(np.sum(((log_f - mean_lf) ** 2) * p0_pos) / w_sum) / math.log(2.0))
            m_1_10 = (CLICK_F_GRID >= 950.0) & (CLICK_F_GRID <= min(10500.0, hi_nyq))
            f1_khz = float(CLICK_F_GRID[m_1_10][int(np.argmax(p0_pos[m_1_10]))] / 1000.0) if np.any(m_1_10) else cent_khz
            m_a = (CLICK_F_GRID >= 950.0) & (CLICK_F_GRID < 3300.0)
            m_i = (CLICK_F_GRID >= 3300.0) & (CLICK_F_GRID <= min(9800.0, hi_nyq))
            ai_db = float(4.3429 * (np.mean(p0_log[m_i]) - np.mean(p0_log[m_a]))) if (np.any(m_a) and np.any(m_i)) else 0.0

            # Build zero-mean unit-variance 36-dim body-size-free phonological feature vector
            p0_norm = p0_log - float(np.mean(p0_log))
            p0_std = float(np.std(p0_norm)) + 1e-5
            p0_z = p0_norm / p0_std
            # Append 1st-difference spectral slope (formant peaks/valleys) with 0.6 weight
            d1 = np.diff(p0_z) * 0.65
            feat_phono = np.concatenate([p0_z, d1]).astype(np.float64)
            feat_phono /= np.linalg.norm(feat_phono) + 1e-9
            phono_vecs.append(feat_phono)

            if m_c == 1:
                pos_role = "solo_1click"
            elif ci == 0:
                pos_role = "onset"
            elif ci == m_c - 1:
                pos_role = "final"
            else:
                pos_role = "interior"

            dt_prev_ms = round((t_ap - float(cts[ci - 1])) * 1000.0, 2) if ci > 0 else None
            dt_next_ms = round((float(cts[ci + 1]) - t_ap) * 1000.0, 2) if ci + 1 < m_c else None
            click_id = f"{u_uid}:c{ci:02d}"

            click_rows.append({
                "click_id": click_id,
                "unit_uid": u_uid,
                "conv_id": str(u.get("conv_id") or ""),
                "ocean": str(u.get("ocean") or source_meta.get("ocean") or "UNKNOWN"),
                "source": str(u.get("source") or source_meta.get("source") or ""),
                "site": str(u.get("site") or source_meta.get("site") or ""),
                "file": str(u.get("file") or source_meta.get("file") or ""),
                "date_key": str(source_meta.get("date_key") or u.get("file") or "")[:16],
                "caller_label": str(u.get("caller_label") or "Whale A"),
                "conv_mode": str(u.get("conv_mode") or "solo_monologue"),
                "conv_n_callers": int(u.get("conv_n_callers") or 1),
                "turn_index": int(u.get("turn_index") or 0),
                "turn_role": str(u.get("turn_role") or "solo"),
                "unit_kind": str(u.get("unit_kind") or "coda_3plus"),
                "click_idx": ci,
                "n_clicks_in_unit": m_c,
                "click_pos_role": pos_role,
                "t_apex_s": round(t_ap, 6),
                "dt_prev_ms": dt_prev_ms,
                "dt_next_ms": dt_next_ms,
                "centroid_khz": round(cent_khz, 3),
                "vowel_f1_khz": round(f1_khz, 3),
                "vowel_ai_db": round(ai_db, 2),
                "bw_oct": round(bw_oct, 3),
                "unit_ipi_ms": u.get("median_ipi_ms"),
                "p_coda_max": float(u.get("p_coda_max") or 0.0),
                "gcs_bucket": str(source_meta.get("gcs_bucket") or u.get("gcs_bucket") or ""),
                "gcs_name": str(source_meta.get("gcs_name") or u.get("gcs_name") or ""),
                "gcs_size": int(source_meta.get("gcs_size") or u.get("gcs_size") or 0),
                "openwhale_public_eligible": bool(source_meta.get("openwhale_public_eligible", u.get("openwhale_public_eligible", False))),
            })

    if not click_rows:
        z_fp = np.zeros((0, 256), dtype=np.uint8)
        z_p = np.zeros((0, 32, 32), dtype=np.uint8)
        return [], z_p, z_fp, z_fp

    # 1. Compute 2D 32x32 Haar Waveprint (`CORE.prints`, K=128 -> 256 active signed bits in 2048)
    V_mat = CORE.unit(np.stack(patches_f32, axis=0))
    # Use deterministic fixed zero-median / unit-MAD basis on L2-normalized Haar coefficients so shards across oceans are comparable!
    H = CORE.haar(V_mat)
    H /= np.linalg.norm(H, axis=1, keepdims=True) + 1e-9
    K_keep = 128
    top_i = np.argpartition(np.abs(H), -K_keep, axis=1)[:, -K_keep:]
    top_v = np.take_along_axis(H, top_i, axis=1)
    B_wave = np.zeros((len(H), 2048), dtype=bool)
    r_idx = np.arange(len(H))[:, None]
    B_wave[r_idx, top_i] = top_v > 0
    B_wave[r_idx, top_i + 1024] = top_v <= 0
    fp_wave = np.packbits(B_wave, axis=1, bitorder="little")  # (N, 256) uint8

    # 2. Compute Body-Size-Free Direct-Pulse `p0` Phonological 2048-bit Print (`K=192` bits)
    X_phono = np.stack(phono_vecs, axis=0).astype(np.float32)
    fp_phono_u64 = encode_feature_matrix(
        X_phono, view="CLICK_PHONO", gram_kind="SINGLE_CLICK_P0", struct_id=1, scale=0.065
    )
    fp_phono = np.ascontiguousarray(fp_phono_u64).view(np.uint8).reshape(len(click_rows), 256)

    return click_rows, np.stack(patches_u8, axis=0), fp_wave, fp_phono


def save_click_shard(
    shard_tag: str,
    click_rows: list[dict],
    patches_u8: np.ndarray,
    fp_wave: np.ndarray,
    fp_phono: np.ndarray,
) -> Path | None:
    if not click_rows:
        return None
    CLICK_SHARDS_DIR.mkdir(parents=True, exist_ok=True)
    tmp_pq = CLICK_SHARDS_DIR / f".tmp_{shard_tag}.parquet"
    dst_pq = CLICK_SHARDS_DIR / f"clicks_{shard_tag}.parquet"
    tmp_npz = CLICK_SHARDS_DIR / f".tmp_{shard_tag}.npz"
    dst_npz = CLICK_SHARDS_DIR / f"clicks_{shard_tag}.npz"

    pd.DataFrame(click_rows).to_parquet(tmp_pq, index=False)
    with tmp_npz.open("wb") as f_npz:
        np.savez_compressed(
            f_npz,
            patches_u8=patches_u8,
            fp_wave=fp_wave,
            fp_phono=fp_phono,
        )
    tmp_npz.replace(dst_npz)
    tmp_pq.replace(dst_pq)
    return dst_pq


def render_stacked_patch_webp(patch_32x32: np.ndarray) -> bytes:
    """Upsample a stacked `32 x 32` consensus click micro-spectrogram (`450 Hz - 22 kHz x 16 ms`) to crisp WebP."""
    P = np.asarray(patch_32x32, dtype=np.float32)
    p_lo = float(np.percentile(P, 22))
    p_hi = max(float(np.percentile(P, 99.5)), p_lo + 10.0)
    P01 = np.clip((P - p_lo) / (p_hi - p_lo), 0.0, 1.0) ** 0.82
    rgb = seasound.rgb(P01)  # (32, 32, 3) low pitch at bottom
    im = Image.fromarray(rgb.astype(np.uint8)).resize((320, 132), resample=Image.Resampling.BICUBIC)
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=92)
    return buf.getvalue()


def _bh_fdr(pvals: np.ndarray) -> np.ndarray:
    m = len(pvals)
    if m == 0:
        return pvals
    order = np.argsort(pvals)
    ranked = pvals[order]
    q = np.empty(m, dtype=np.float64)
    prev = 1.0
    for i in range(m - 1, -1, -1):
        val = min(prev, ranked[i] * m / float(i + 1))
        q[i] = val
        prev = val
    out = np.empty(m, dtype=np.float64)
    out[order] = q
    return out


def run_global_click_fastscan(max_clicks_alike: int = 80_000, threads: int = 6) -> dict:
    """Run BOTH Native Rust `fastscan alike` AND `fastscan_coda discover+tally` across ALL segmented clicks!"""
    t0 = time.time()
    pq_files = sorted(CLICK_SHARDS_DIR.glob("clicks_*.parquet"))
    if not pq_files:
        return {"status": "no_click_shards_yet", "total_clicks": 0}

    dfs = []
    patches_list = []
    wave_list = []
    phono_list = []

    for pq_p in pq_files:
        tag = pq_p.stem[len("clicks_") :]
        npz_p = CLICK_SHARDS_DIR / f"clicks_{tag}.npz"
        if not npz_p.exists():
            continue
        try:
            df_s = pd.read_parquet(pq_p)
            z = np.load(npz_p)
            if len(df_s) != len(z["fp_phono"]):
                continue
            dfs.append(df_s)
            patches_list.append(z["patches_u8"])
            wave_list.append(z["fp_wave"])
            phono_list.append(z["fp_phono"])
        except Exception:
            continue

    if not dfs:
        return {"status": "no_valid_shards", "total_clicks": 0}

    df_all = pd.concat(dfs, ignore_index=True)
    P_u8 = np.concatenate(patches_list, axis=0)
    FP_wave = np.concatenate(wave_list, axis=0)
    FP_phono = np.concatenate(phono_list, axis=0)

    # Deduplicate by click_id
    _, keep_idx = np.unique(df_all["click_id"].to_numpy(), return_index=True)
    keep_idx = np.sort(keep_idx)
    df = df_all.iloc[keep_idx].reset_index(drop=True)
    P_u8 = P_u8[keep_idx]
    FP_wave = FP_wave[keep_idx]
    FP_phono = FP_phono[keep_idx]

    n_clicks = len(df)
    if n_clicks < 10:
        return {"status": "too_few_clicks", "total_clicks": n_clicks}

    by_ocean_counts = df["ocean"].value_counts().to_dict()
    by_role_counts = df["click_pos_role"].value_counts().to_dict()

    # =========================================================================
    # 1. Native Rust NEON SIMD `fastscan alike` All-Pairs Click Graph
    # =========================================================================
    sub_idx = np.arange(n_clicks)
    if n_clicks > max_clicks_alike:
        rng_s = np.random.default_rng(2026)
        sub_idx = np.sort(rng_s.choice(n_clicks, size=max_clicks_alike, replace=False))

    names_sub = df["click_id"].iloc[sub_idx].tolist()
    oceans_sub = df["ocean"].iloc[sub_idx].tolist()
    files_sub = df["file"].iloc[sub_idx].tolist()
    convs_sub = df["conv_id"].iloc[sub_idx].tolist()
    callers_sub = df["caller_label"].iloc[sub_idx].tolist()
    ipis_sub = df["unit_ipi_ms"].iloc[sub_idx].tolist()
    id_to_local = {cid: li for li, cid in enumerate(names_sub)}

    edges_phono, log_phono = FSE.rust_fastscan_alike(
        FP_phono[sub_idx], names_sub, min_tanimoto=0.56, threads=threads
    )
    edges_wave, log_wave = FSE.rust_fastscan_alike(
        FP_wave[sub_idx], names_sub, min_tanimoto=0.40, threads=threads
    )

    cross_ocean_edges = []
    cross_file_edges_count = 0
    same_conv_diff_caller_sims: list[float] = []
    diff_conv_sims: list[float] = []

    for cid_a, cid_b, sim in edges_phono:
        ia = id_to_local.get(cid_a)
        ib = id_to_local.get(cid_b)
        if ia is None or ib is None:
            continue
        if files_sub[ia] != files_sub[ib]:
            cross_file_edges_count += 1
            if oceans_sub[ia] != oceans_sub[ib]:
                cross_ocean_edges.append({
                    "click_a": cid_a,
                    "ocean_a": oceans_sub[ia],
                    "file_a": files_sub[ia],
                    "click_b": cid_b,
                    "ocean_b": oceans_sub[ib],
                    "file_b": files_sub[ib],
                    "tanimoto_phono_p0": round(sim, 4),
                })
            else:
                if len(diff_conv_sims) < 5000:
                    diff_conv_sims.append(sim)
        elif convs_sub[ia] and convs_sub[ia] == convs_sub[ib] and callers_sub[ia] != callers_sub[ib]:
            # Check if two distinct whales (different callers & >=0.5 ms different IPI if measured) converge on click vowel!
            ipi_a, ipi_b = ipis_sub[ia], ipis_sub[ib]
            if ipi_a is None or ipi_b is None or pd.isna(ipi_a) or pd.isna(ipi_b) or abs(float(ipi_a) - float(ipi_b)) >= 0.35:
                same_conv_diff_caller_sims.append(sim)

    cross_ocean_edges.sort(key=lambda e: -e["tanimoto_phono_p0"])
    if cross_ocean_edges:
        pd.DataFrame(cross_ocean_edges[:25000]).to_parquet(CLICK_EDGES_PATH, index=False)

    # =========================================================================
    # 2. Multi-Ocean Click Archetype Discovery vs Spectral-Permutation Null (`fastscan_coda`)
    # =========================================================================
    ocean_ids = np.array([OCEAN_TO_ID.get(str(oc), 0) for oc in df["ocean"]], dtype=np.uint16)
    file_keys = (df["ocean"].astype(str) + "|" + df["file"].astype(str)).tolist()
    uniq_files = {fk: idx for idx, fk in enumerate(sorted(set(file_keys)))}
    group_ids = np.array([uniq_files[fk] for fk in file_keys], dtype=np.uint32)

    def _read_counts_bin(bin_path: Path) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        raw = np.fromfile(bin_path, dtype="<u4")
        M_l, MO = int(raw[0]), int(raw[1])
        if M_l == 0:
            z = np.zeros(0, dtype=np.int64)
            return z, z, z
        C = raw[2:].reshape(M_l, 4, MO)
        tot_matches = C[:, 0, :].sum(axis=1)
        tot_groups = C[:, 1, :].sum(axis=1)
        n_oceans = (C[:, 1, :] > 0).sum(axis=1)
        return tot_matches, tot_groups, n_oceans

    archetypes_out: list[dict] = []
    stacked_dir = CL_DIR / "spec_cache"
    stacked_dir.mkdir(parents=True, exist_ok=True)

    for lens_name, FP_mat, least_bits in [
        ("CLICK_PHONO_P0_BODYFREE", FP_phono, 128),
        ("CLICK_WAVEPRINT_32x32_HAAR", FP_wave, 96),
    ]:
        with tempfile.TemporaryDirectory(prefix="click_fs_coda_") as td:
            td_p = Path(td)
            fp_p = td_p / "clicks.fp"
            oc_p = td_p / "ocean.u16"
            gr_p = td_p / "group.u32"
            lead_fp_p = td_p / "leaders.fp"
            real_bin = td_p / "real_counts.bin"

            FP_mat.tofile(fp_p)
            ocean_ids.tofile(oc_p)
            group_ids.tofile(gr_p)

            min_oceans_req = min(2, len(set(ocean_ids.tolist())))
            subprocess.run(
                [
                    str(FASTSCAN_CODA_BIN), "discover",
                    str(fp_p), str(oc_p), str(gr_p),
                    str(least_bits), "768", str(threads),
                    str(lead_fp_p), str(real_bin),
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            if not lead_fp_p.exists() or lead_fp_p.stat().st_size == 0:
                continue

            n_leaders = lead_fp_p.stat().st_size // 256
            leaders_u64 = np.fromfile(lead_fp_p, dtype="<u8").reshape(n_leaders, 32)
            tot_m_arr, obs_g_i, n_oc_arr = _read_counts_bin(real_bin)
            obs_g = obs_g_i.astype(np.float64)

            # 8 Monte Carlo trials of Spectral-Formant-Block Permutation Null
            rng_null = np.random.default_rng(707)
            null_groups_mat = np.zeros((8, n_leaders), dtype=np.float64)
            for trial_k in range(8):
                FP_null = FP_mat.copy()
                for g_id in range(len(uniq_files)):
                    mask_g = (group_ids == g_id)
                    shift_b = int(rng_null.integers(17, 239))
                    FP_null[mask_g] = np.roll(FP_null[mask_g], shift_b, axis=1)
                null_fp_p = td_p / f"null_{trial_k}.fp"
                null_bin = td_p / f"null_{trial_k}.bin"
                FP_null.tofile(null_fp_p)
                subprocess.run(
                    [
                        str(FASTSCAN_CODA_BIN), "tally",
                        str(lead_fp_p), str(null_fp_p), str(oc_p), str(gr_p),
                        str(least_bits), str(threads), str(null_bin),
                    ],
                    check=True,
                    capture_output=True,
                    text=True,
                )
                _, n_grp, _ = _read_counts_bin(null_bin)
                null_groups_mat[trial_k, : len(n_grp)] = n_grp.astype(np.float64)

            mu_null = null_groups_mat.mean(axis=0)
            sd_null = np.maximum(null_groups_mat.std(axis=0), 0.65)
            z_scores = (obs_g - mu_null) / sd_null
            p_vals = np.array([0.5 * math.erfc(float(z) / math.sqrt(2.0)) for z in z_scores], dtype=np.float64)
            q_fdr = _bh_fdr(p_vals)

            pop_lut = np.array([bin(i).count("1") for i in range(256)], dtype=np.uint16)
            leaders_u8 = leaders_u64.view(np.uint8).reshape(n_leaders, 256)

            ranked_l = np.argsort(-z_scores)
            kept_for_lens = 0
            for li in ranked_l:
                n_oc = int(n_oc_arr[li])
                tot_g = int(obs_g_i[li])
                tot_m = int(tot_m_arr[li])
                if tot_g < 3 or q_fdr[li] >= 0.01 or n_oc < min_oceans_req:
                    continue

                # Exact bitwise shared bits against all N_clicks
                shared = pop_lut[FP_mat & leaders_u8[li][None, :]].sum(axis=1)
                hit_idx = np.flatnonzero(shared >= least_bits)
                if len(hit_idx) < 3:
                    continue
                order_hits = hit_idx[np.argsort(-shared[hit_idx])]
                sub_df = df.iloc[order_hits]

                # Stacked consensus 32x32 micro-spectrogram across all matching clicks!
                stack_mean = P_u8[order_hits[:400]].astype(np.float32).mean(axis=0)
                arch_key = hashlib.sha1(f"{lens_name}|L{int(li)}|{n_clicks}".encode()).hexdigest()[:14]
                stack_webp_name = f"click_stack_{arch_key}.webp"
                (stacked_dir / stack_webp_name).write_bytes(render_stacked_patch_webp(stack_mean))

                # Positional role distribution & enrichment vs corpus baseline
                role_cnts = sub_df["click_pos_role"].value_counts().to_dict()
                best_role = max(role_cnts.items(), key=lambda kv: kv[1] / max(by_role_counts.get(kv[0], 1), 1))[0]
                base_frac = by_role_counts.get(best_role, 1) / float(n_clicks)
                obs_frac = role_cnts.get(best_role, 0) / float(len(sub_df))
                role_oe = round(obs_frac / max(base_frac, 1e-4), 2)

                # Diverse real exemplars across oceans/recordings
                exemplars = []
                seen_f = set()
                for hi_i in order_hits:
                    row_c = df.iloc[int(hi_i)]
                    if row_c["file"] in seen_f and len(order_hits) > 4:
                        continue
                    seen_f.add(row_c["file"])
                    t_ap = float(row_c["t_apex_s"])
                    # 60 ms ultra-close-up around this single click (`[-12 ms, +48 ms]`)!
                    t0_z = t_ap - 0.012
                    t1_z = t_ap + 0.048
                    exemplars.append({
                        "click_id": str(row_c["click_id"]),
                        "unit_uid": str(row_c["unit_uid"]),
                        "conv_id": str(row_c["conv_id"]),
                        "ocean": str(row_c["ocean"]),
                        "file": str(row_c["file"]),
                        "caller_label": str(row_c["caller_label"]),
                        "conv_n_callers": int(row_c["conv_n_callers"]),
                        "click_pos_role": str(row_c["click_pos_role"]),
                        "click_idx": int(row_c["click_idx"]),
                        "n_clicks_in_unit": int(row_c["n_clicks_in_unit"]),
                        "t_apex_s": round(t_ap, 5),
                        "shared_bits": int(shared[hi_i]),
                        "centroid_khz": float(row_c["centroid_khz"]),
                        "vowel_f1_khz": float(row_c["vowel_f1_khz"]),
                        "vowel_ai_db": float(row_c["vowel_ai_db"]),
                        "zoom_spec_url": f"/api/spec/{row_c['unit_uid']}.webp?t0={t0_z:.4f}&t1={t1_z:.4f}&lo=250&hi=60000&size=thumb",
                        "unit_spec_url": f"/api/spec/{row_c['unit_uid']}.webp?view=fixed&size=thumb",
                        "audio_url": f"/api/audio/{row_c['unit_uid']}.wav?view=fixed",
                    })
                    if len(exemplars) >= 4:
                        break

                med_cent = round(float(sub_df["centroid_khz"].median()), 2)
                med_f1 = round(float(sub_df["vowel_f1_khz"].median()), 2)
                med_ai = round(float(sub_df["vowel_ai_db"].median()), 2)
                vowel_class = (
                    "i-Formant Click (>3.3 kHz)" if med_ai >= 2.2
                    else ("a-Formant Click (1-3.3 kHz)" if med_ai <= -2.2 else "Dual-Formant Broadband Click")
                )

                oc_recording_counts = (
                    sub_df.groupby("ocean")["file"].nunique().to_dict()
                )

                archetypes_out.append({
                    "archetype_id": arch_key,
                    "lens": lens_name,
                    "leader_id": int(li),
                    "vowel_class": vowel_class,
                    "n_matching_clicks": int(len(sub_df)),
                    "n_distinct_recordings": tot_g,
                    "n_oceans": n_oc,
                    "recordings_by_ocean": {k: int(v) for k, v in oc_recording_counts.items()},
                    "median_centroid_khz": med_cent,
                    "median_f1_khz": med_f1,
                    "median_vowel_ai_db": med_ai,
                    "dominant_pos_role": best_role,
                    "pos_role_OE": role_oe,
                    "pos_role_breakdown": {k: int(v) for k, v in role_cnts.items()},
                    "OE_vs_spectral_null": round(float(obs_g[li] / max(mu_null[li], 0.25)), 2),
                    "Z_vs_spectral_null": round(float(z_scores[li]), 2),
                    "q_fdr": float(f"{q_fdr[li]:.3e}"),
                    "stacked_spec_url": f"/api/cached_spec/{stack_webp_name}",
                    "exemplars": exemplars,
                })
                kept_for_lens += 1
                if kept_for_lens >= 10:
                    break

    dialogue_convergence = {
        "n_cross_caller_click_pairs_ge038": len(same_conv_diff_caller_sims),
        "mean_tanimoto_partner_dialogue": round(float(np.mean(same_conv_diff_caller_sims)), 4) if same_conv_diff_caller_sims else None,
        "mean_tanimoto_diff_recording": round(float(np.mean(diff_conv_sims)), 4) if diff_conv_sims else None,
    }

    summary = {
        "updated_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "elapsed_s": round(time.time() - t0, 2),
        "total_clicks_indexed": n_clicks,
        "clicks_scanned_alike": int(len(sub_idx)),
        "clicks_by_ocean": {k: int(v) for k, v in by_ocean_counts.items()},
        "clicks_by_pos_role": {k: int(v) for k, v in by_role_counts.items()},
        "rust_fastscan_phono_edges": len(edges_phono),
        "rust_fastscan_waveprint_edges": len(edges_wave),
        "cross_file_click_edges": cross_file_edges_count,
        "cross_ocean_click_twins_count": len(cross_ocean_edges),
        "top_cross_ocean_click_twins": cross_ocean_edges[:25],
        "partner_dialogue_click_convergence": dialogue_convergence,
        "surviving_click_archetypes_q01": len(archetypes_out),
        "archetypes": archetypes_out,
    }
    tmp_r = CL_DIR / ".tmp_click_fastscan_results.json"
    tmp_r.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    tmp_r.replace(CLICK_RESULTS_PATH)
    print(
        f"[ClickFastscan] Scanned {n_clicks} individual clicks in {summary['elapsed_s']}s | "
        f"phono_edges={len(edges_phono)} wave_edges={len(edges_wave)} "
        f"cross_ocean_twins={len(cross_ocean_edges)} archetypes_q01={len(archetypes_out)}",
        flush=True,
    )
    return summary


if __name__ == "__main__":
    run_global_click_fastscan()
