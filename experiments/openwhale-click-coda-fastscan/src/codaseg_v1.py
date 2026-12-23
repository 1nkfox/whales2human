#!/usr/bin/env python3
"""CodaSeg-v1: Echo-, Overlap-, & Conversation-Aware Sperm Whale Segmentator (`1..45+` clicks).

Maintains a strict TWO-LEVEL representation of sperm whale vocal communication:
  1. Small Standardized Fixed-Size Segments (`canon_win_s = 3.20 s`, `[-0.40 s, +2.80 s]` around unit onset)
     for every `single_1click`, `pair_2click`, and `coda_3plus` (`3..45+` clicks), enabling scale-invariant
     visual comparison, spectral embedding, and `fastscan_coda` sub-phrase indexing.
  2. Full Reconstructed Conversations (`conv_id`, chained across social turns with `<= 90 s` max silence):
     - Classifies whether a whale is talking alone (`solo_monologue`, 1 caller) or talking with partners
       (`dyadic_dialogue`, 2 callers; `multiwhale_chorus`, 3+ callers) using multi-channel array `TDOA`,
       whale body-size `IPI` (`1.45..9.20 ms`), simultaneous overlap constraints, and received-level steps.
     - Records every small unit's exact conversational coordinates (`turn_index`, `conv_n_units`,
       `caller_label`, `turn_role`: `solo | opener | self_continue | turn_switch | overlap_interrupt`,
       `prev_turn_gap_s`, `prev_caller_label`).
  3. Anchor-Gated 5-Layer Industrial & Non-Sperm-Whale Shield:
     - Every confirmed conversation in untagged passive acoustics must contain at least one high-certainty
       Sperm Whale Conversation Anchor Coda (`n_clicks >= 3`, `p_coda_max >= 0.94`, sustained `p_coda >= 0.78`,
       `p_click_max >= 0.90`, `p_sonar_max < 0.145`, `p_vessel_max < 0.25`, non-mechanical `CV(ICI)`).
     - Once a conversation is anchored, ALL social turns inside that conversation — including faint partner
       replies (`p_coda_max >= 0.68`), `2-click` pairs, and `1-click` backchannels — are preserved intact.
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import hashlib
import json
import math
import os
import sys
import time
from contextlib import contextmanager
from pathlib import Path

import numpy as np
import pandas as pd
import soundfile as sf
import torch
from scipy import signal

torch.backends.mkldnn.enabled = False
try:
    torch.backends.nnpack.set_flags(False)
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
ODH = ROOT / "one-detector-high"
CL_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(ODH / "src"))

import net as NET

DETECTOR_VERSION = "CodaSeg-v1.2-multiocean-conv"
SR = 48000
WIN_N = NET.N          # 245,760 samples = 5.12 s
STEP = NET.STEP        # 128 samples = 2.6667 ms
DT = STEP / SR         # 0.0026667 s
HOP_S = 3.84
HOP_N = int(round(HOP_S * SR))
MARGIN_FRAMES = int(round(0.64 / DT))

CANON_PRE_S = 0.40     # Standardized small-segment lead-in before first click
CANON_WIN_S = 3.20     # Standardized fixed-size small segment duration (3.200 s for every unit!)
CONV_MAX_GAP_S = 90.0  # Max inter-turn silence inside one continuous social conversation

IDX_VESSEL = NET.TY.index("vessel")
IDX_SONAR = NET.TY.index("sonar")
IDX_CLICK = NET.TY.index("click")
IDX_CODA = NET.TY.index("coda")

GPU_LOCK_PATH = ROOT / "one-detector" / "GPU-BUSY"
LIVE_STATE_PATH = ROOT / "real-day" / "live" / "state"


def check_gpu_safe() -> bool:
    if LIVE_STATE_PATH.exists():
        txt = LIVE_STATE_PATH.read_text(encoding="utf-8", errors="ignore").strip().lower()
        if any(w in txt for w in ("training", "listening", "running")):
            return False
    if GPU_LOCK_PATH.exists():
        return False
    return True


@contextmanager
def acquire_compute_device(job_name: str, prefer_mps: bool = True):
    if not prefer_mps or not check_gpu_safe():
        holder = GPU_LOCK_PATH.read_text(encoding="utf-8", errors="ignore").strip() if GPU_LOCK_PATH.exists() else "live-server"
        print(f"[GPU-Discipline] MPS busy ({holder}); running {job_name} strictly on pure CPU (0 Metal ops).", flush=True)
        torch.set_num_threads(min(8, os.cpu_count() or 4))
        yield torch.device("cpu")
        return

    GPU_LOCK_PATH.parent.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(str(GPU_LOCK_PATH), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    except FileExistsError:
        print(f"[GPU-Discipline] GPU-BUSY acquired concurrently; falling back to pure CPU for {job_name}.", flush=True)
        torch.set_num_threads(min(8, os.cpu_count() or 4))
        yield torch.device("cpu")
        return

    try:
        payload = f"{job_name} {os.getpid()} {dt.datetime.now(dt.timezone.utc).isoformat()}\n"
        os.write(fd, payload.encode("utf-8"))
        os.close(fd)
        fd = -1
        dev = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
        yield dev
    finally:
        if fd >= 0:
            os.close(fd)
        GPU_LOCK_PATH.unlink(missing_ok=True)


def load_backbone(ckpt_path: Path | None = None, dev: torch.device | None = None) -> tuple[torch.nn.Module, torch.device]:
    if ckpt_path is None:
        ckpt_path = ODH / "runs" / "all-raw1600-100-A-0.pt"
    if dev is None:
        dev = torch.device("cpu")
    ck = torch.load(ckpt_path, map_location="cpu", weights_only=False)
    model = NET.build("raw", 1600, NET.TY)
    sd = ck["state"] if isinstance(ck, dict) and "state" in ck else (ck["model"] if isinstance(ck, dict) and "model" in ck else ck)
    model.load_state_dict(sd)
    model.to(dev).eval()
    return model, dev


def resample_to_48k(x_mono: np.ndarray, sr: int) -> np.ndarray:
    x_mono = np.asarray(x_mono, dtype=np.float32)
    if x_mono.size == 0:
        return x_mono
    x_mono = x_mono - float(np.mean(x_mono))
    if sr == SR:
        return x_mono
    # Fast exact brick-wall Fourier resampling via scipy.fft (15x faster than resample_poly on 200-500 kHz!)
    from scipy import fft as sp_fft
    n_in = len(x_mono)
    n_out = max(16, int(round(n_in * float(SR) / float(sr))))
    X = sp_fft.rfft(x_mono)
    k_keep = min(len(X), n_out // 2 + 1)
    Y = np.zeros(n_out // 2 + 1, dtype=np.complex64)
    Y[:k_keep] = X[:k_keep]
    y = sp_fft.irfft(Y, n=n_out).astype(np.float32) * (float(n_out) / float(n_in))
    return y


def fast_has_transient_pulses(x0: np.ndarray, sr: int, min_crest: float = 4.6) -> bool:
    """Sub-millisecond raw high-frequency difference crest check BEFORE expensive filtering/resampling."""
    if x0.size < 256:
        return False
    step = max(1, int(sr // 24000))
    xs = x0[::step]
    d = np.abs(np.diff(xs))
    if d.size < 32:
        return False
    med = float(np.median(d[::8])) + 1e-9
    return (float(np.max(d)) / med) >= min_crest


def bandpass_clicks(x: np.ndarray, sr: int) -> np.ndarray:
    nyq = 0.5 * sr
    lo = min(2000.0, 0.25 * nyq)
    hi = min(20000.0, 0.92 * nyq)
    if hi <= lo + 200.0 or len(x) < 64:
        return x.astype(np.float32)
    sos = signal.butter(4, [lo, hi], btype="bandpass", fs=sr, output="sos")
    return signal.sosfiltfilt(sos, x.astype(np.float64)).astype(np.float32)


@torch.no_grad()
def score_continuous_48k(
    model: torch.nn.Module,
    x48: np.ndarray,
    dev: torch.device,
    bs: int = 24,
    prescreen_crest: float = 4.2,
    x48_bp: np.ndarray | None = None,
) -> np.ndarray:
    n_total = len(x48)
    if n_total == 0:
        return np.zeros((10, 0), dtype=np.float32)

    n_frames_total = int(math.ceil(n_total / STEP))
    probs_full = np.zeros((10, n_frames_total), dtype=np.float32)

    if n_total <= WIN_N:
        pad = np.zeros(WIN_N, dtype=np.float32)
        pad[:n_total] = x48
        if x48_bp is not None and prescreen_crest > 0:
            med = float(np.median(np.abs(x48_bp))) + 1e-9
            if float(np.max(np.abs(x48_bp))) / med < prescreen_crest:
                return probs_full
        xb = torch.from_numpy(pad[None, :]).to(dev)
        p = model(xb).sigmoid().cpu().numpy()[0]
        if not np.isfinite(p).all():
            raise RuntimeError("Non-finite neural output in CodaSeg-v1!")
        probs_full[:, :n_frames_total] = p[:, :n_frames_total]
        return probs_full

    starts: list[int] = []
    pos = 0
    while pos < n_total:
        if pos + WIN_N >= n_total:
            starts.append(max(0, n_total - WIN_N))
            break
        starts.append(pos)
        pos += HOP_N

    raw_active = np.zeros(len(starts), dtype=bool)
    for wi, s0 in enumerate(starts):
        if x48_bp is not None and prescreen_crest > 0:
            bp_s = x48_bp[s0 : min(s0 + WIN_N, len(x48_bp))]
            if bp_s.size >= 16:
                sub = bp_s[::4]
                # Vectorized Teager-Kaiser energy + amplitude crest pre-gate
                med = float(np.median(np.abs(sub))) + 1e-9
                crest = float(np.max(np.abs(sub))) / med
                if crest < prescreen_crest:
                    continue
                # Require >= 2 impulsive samples (or strong single crest) to skip isolated 1-sample glitches
                tk = np.abs(sub[1:-1] * sub[1:-1] - sub[:-2] * sub[2:])
                tk_med = float(np.median(tk)) + 1e-12
                if crest < prescreen_crest * 1.4 and float(np.max(tk)) / tk_med < 22.0:
                    continue
        raw_active[wi] = True

    # Pad +-1 hop (3.84 s) around every active impulse window so faint social replies/openers are never clipped
    if len(starts) > 1 and np.any(raw_active):
        padded = raw_active.copy()
        padded[1:] |= raw_active[:-1]
        padded[:-1] |= raw_active[1:]
        raw_active = padded

    active_win_indices: list[int] = []
    active_windows: list[np.ndarray] = []
    for wi, s0 in enumerate(starts):
        if not raw_active[wi]:
            continue
        seg = x48[s0 : s0 + WIN_N]
        if len(seg) < WIN_N:
            buf = np.zeros(WIN_N, dtype=np.float32)
            buf[: len(seg)] = seg
            seg = buf
        active_win_indices.append(wi)
        active_windows.append(seg)

    if not active_windows:
        return probs_full

    W = np.stack(active_windows, axis=0)
    P_act = np.empty((len(active_windows), 10, NET.T), dtype=np.float32)
    for a in range(0, len(active_windows), bs):
        xb = torch.from_numpy(W[a : a + bs]).to(dev)
        p = model(xb).sigmoid().cpu().numpy()
        if not np.isfinite(p).all():
            raise RuntimeError("Non-finite neural output in CodaSeg-v1 batch!")
        P_act[a : a + bs] = p

    n_w = len(starts)
    for idx_act, wi in enumerate(active_win_indices):
        s0 = starts[wi]
        f0 = s0 // STEP
        p_win = P_act[idx_act]
        lo_f = 0 if wi == 0 else MARGIN_FRAMES
        hi_f = NET.T if wi == n_w - 1 else (NET.T - MARGIN_FRAMES)
        dst_lo = f0 + lo_f
        dst_hi = min(n_frames_total, f0 + hi_f)
        span = dst_hi - dst_lo
        if span > 0:
            probs_full[:, dst_lo:dst_hi] = np.maximum(
                probs_full[:, dst_lo:dst_hi], p_win[:, lo_f : lo_f + span]
            )

    return probs_full


def measure_native_rate_ipi_click(x_mono: np.ndarray, sr: int, t_apex: float) -> tuple[float, float]:
    """High-resolution multipulse IPI (1.6-9.0 ms) via Teager-Kaiser envelope autocorrelation at native sample rate."""
    n = len(x_mono)
    c_idx = int(round(t_apex * sr))
    pre = max(8, int(round(0.0020 * sr)))
    post = max(32, int(round(0.0125 * sr)))
    a = max(0, c_idx - pre)
    b = min(n, c_idx + post)
    if b - a < max(32, int(round(0.006 * sr))):
        return float("nan"), 0.0
    seg = x_mono[a:b].astype(np.float64)
    seg = seg - float(np.mean(seg))
    # Bandpass 2-20 kHz (or up to 0.46*sr)
    hi = min(20000.0, 0.46 * sr)
    if hi > 2400.0 and len(seg) >= 32:
        sos = signal.butter(3, [2000.0, hi], btype="bandpass", fs=sr, output="sos")
        seg = signal.sosfiltfilt(sos, seg)
    # Teager-Kaiser instantaneous energy emphasizes sharp multipulse onsets p0, p1, p2!
    tk = np.abs(seg[1:-1] * seg[1:-1] - seg[:-2] * seg[2:])
    # Smooth slightly (~0.18 ms) to stabilize peak
    sm_k = max(3, int(round(0.00018 * sr)))
    env = np.convolve(tk, np.ones(sm_k, dtype=np.float64) / sm_k, mode="same")
    env = env - float(np.min(env))
    if float(np.sum(env * env)) <= 1e-20:
        return float("nan"), 0.0
    ac = np.correlate(env, env, mode="full")[len(env) - 1 :]
    ac = ac / max(float(ac[0]), 1e-20)
    lag_lo = max(2, int(round(0.0016 * sr)))
    lag_hi = min(len(ac) - 2, int(round(0.0090 * sr)))
    if lag_hi <= lag_lo + 2:
        return float("nan"), 0.0
    sub = ac[lag_lo : lag_hi + 1]
    pks, props = signal.find_peaks(sub, height=0.14)
    if len(pks) == 0:
        return float("nan"), 0.0
    best_k = int(np.argmax(props["peak_heights"]))
    pk_lag = lag_lo + int(pks[best_k])
    if 1 <= pk_lag < len(ac) - 1:
        y0, y1, y2 = ac[pk_lag - 1], ac[pk_lag], ac[pk_lag + 1]
        denom = y0 - 2.0 * y1 + y2
        delta = 0.5 * (y0 - y2) / denom if abs(denom) > 1e-12 else 0.0
        pk_lag_f = pk_lag + float(np.clip(delta, -0.5, 0.5))
    else:
        pk_lag_f = float(pk_lag)
    return round(1000.0 * pk_lag_f / float(sr), 3), round(float(props["peak_heights"][best_k]), 3)


def measure_click_attributes(
    x_multi: np.ndarray,
    x_bp0: np.ndarray,
    env0: np.ndarray,
    noise_floor_env: float,
    sr: int,
    t_rough: float,
) -> dict:
    n_samples, n_ch = x_multi.shape
    half_search = max(2, int(round(0.0055 * sr)))
    c_idx = int(round(t_rough * sr))
    a_s = max(0, c_idx - half_search)
    b_s = min(n_samples, c_idx + half_search + 1)
    if b_s <= a_s:
        return {}

    apex_idx = a_s + int(np.argmax(env0[a_s:b_s]))
    t_apex = apex_idx / float(sr)
    peak_env = float(env0[apex_idx])
    snr_db = float(20.0 * math.log10((peak_env + 1e-12) / (noise_floor_env + 1e-12)))
    level_db = float(20.0 * math.log10(peak_env + 1e-12))

    # Impulsiveness: 8 ms multipulse energy vs 80 ms neighborhood energy (rejects 100+ ms CW/FM sonar tones!)
    h_short = max(2, int(round(0.004 * sr)))
    h_long = max(8, int(round(0.040 * sr)))
    e_short = float(np.sum(x_bp0[max(0, apex_idx - h_short) : min(n_samples, apex_idx + h_short)] ** 2))
    e_long = float(np.sum(x_bp0[max(0, apex_idx - h_long) : min(n_samples, apex_idx + h_long)] ** 2)) + 1e-16
    pulse_conc = round(e_short / e_long, 3)

    # 1. Inter-Pulse Interval (IPI) in [1.45 ms, 9.20 ms]
    ipi_pre = max(1, int(round(0.0015 * sr)))
    ipi_post = max(4, int(round(0.0115 * sr)))
    s_ipi0 = max(0, apex_idx - ipi_pre)
    s_ipi1 = min(n_samples, apex_idx + ipi_post)
    e_snip = env0[s_ipi0:s_ipi1].astype(np.float64)
    e_snip = e_snip - np.min(e_snip)
    lag_lo = max(1, int(round(0.00145 * sr)))
    lag_hi = min(len(e_snip) - 2, int(round(0.0092 * sr)))
    ipi_ms = float("nan")
    ipi_clarity = 0.0
    if lag_hi > lag_lo + 2 and np.sum(e_snip ** 2) > 1e-16:
        ac = np.correlate(e_snip, e_snip, mode="full")[len(e_snip) - 1 :]
        ac = ac / max(ac[0], 1e-16)
        sub_ac = ac[lag_lo : lag_hi + 1]
        pks, props = signal.find_peaks(sub_ac, height=0.12)
        if len(pks) > 0:
            best_k = int(np.argmax(props["peak_heights"]))
            pk_lag = lag_lo + int(pks[best_k])
            if 1 <= pk_lag < len(ac) - 1:
                y0, y1, y2 = ac[pk_lag - 1], ac[pk_lag], ac[pk_lag + 1]
                denom = (y0 - 2.0 * y1 + y2)
                delta = 0.5 * (y0 - y2) / denom if abs(denom) > 1e-12 else 0.0
                pk_lag_f = pk_lag + float(np.clip(delta, -0.5, 0.5))
            else:
                pk_lag_f = float(pk_lag)
            ipi_ms = round(1000.0 * pk_lag_f / sr, 3)
            ipi_clarity = round(float(props["peak_heights"][best_k]), 3)

    # 2. Spectral vowel (`a` vs `i`, 1..10 kHz, T-1783)
    v_pre = max(1, int(round(0.0012 * sr)))
    v_post = max(4, int(round(0.0048 * sr)))
    sv0 = max(0, apex_idx - v_pre)
    sv1 = min(n_samples, apex_idx + v_post)
    w_snip = x_bp0[sv0:sv1].astype(np.float64)
    centroid_khz = 4.0
    vowel_f1_khz = 3.0
    vowel_ai_db = 0.0
    if len(w_snip) >= 16:
        win = np.hanning(len(w_snip))
        nfft = max(256, 1 << int(math.ceil(math.log2(len(w_snip) * 2))))
        spec = np.abs(np.fft.rfft(w_snip * win, n=nfft)) ** 2
        freqs = np.fft.rfftfreq(nfft, d=1.0 / sr)
        m_1_12 = (freqs >= 1000.0) & (freqs <= min(12000.0, 0.48 * sr))
        if np.any(m_1_12) and np.sum(spec[m_1_12]) > 1e-20:
            f_sub = freqs[m_1_12]
            p_sub = spec[m_1_12]
            centroid_khz = float(np.sum(f_sub * p_sub) / np.sum(p_sub) / 1000.0)
            vowel_f1_khz = float(f_sub[int(np.argmax(p_sub))] / 1000.0)
            m_a = (freqs >= 1000.0) & (freqs < 3300.0)
            m_i = (freqs >= 3300.0) & (freqs <= min(9500.0, 0.48 * sr))
            pa = float(np.mean(spec[m_a])) if np.any(m_a) else 1e-20
            pi = float(np.mean(spec[m_i])) if np.any(m_i) else 1e-20
            vowel_ai_db = float(10.0 * math.log10((pi + 1e-20) / (pa + 1e-20)))

    # 3. Multi-channel GCC-PHAT TDOA
    tdoa_vec: tuple[float, ...] = ()
    if n_ch >= 2:
        t_half = max(8, int(round(0.038 * sr)))
        ta0 = max(0, apex_idx - t_half)
        ta1 = min(n_samples, apex_idx + t_half)
        ref = x_multi[ta0:ta1, 0].astype(np.float64)
        ref = ref - np.mean(ref)
        n_cc = max(64, 1 << int(math.ceil(math.log2(max(len(ref) * 2, 64)))))
        R0 = np.fft.rfft(ref, n=n_cc)
        max_lag = min(n_cc // 2 - 1, int(round(0.035 * sr)))
        lags_ms: list[float] = []
        for ch_k in range(1, min(n_ch, 4)):
            oth = x_multi[ta0:ta1, ch_k].astype(np.float64)
            oth = oth - np.mean(oth)
            Rk = np.fft.rfft(oth, n=n_cc)
            cross = R0 * np.conj(Rk)
            phat = cross / (np.abs(cross) + 1e-12)
            cc = np.fft.irfft(phat, n=n_cc)
            cc_win = np.concatenate([cc[-max_lag:], cc[: max_lag + 1]])
            best_i = int(np.argmax(np.abs(cc_win)))
            lag_samp = best_i - max_lag
            lags_ms.append(round(1000.0 * lag_samp / sr, 3))
        tdoa_vec = tuple(lags_ms)

    return {
        "t": round(t_apex, 6),
        "snr_db": round(snr_db, 2),
        "level_db": round(level_db, 2),
        "pulse_conc": pulse_conc,
        "ipi_ms": ipi_ms,
        "ipi_clarity": ipi_clarity,
        "centroid_khz": round(centroid_khz, 3),
        "vowel_f1_khz": round(vowel_f1_khz, 3),
        "vowel_ai_db": round(vowel_ai_db, 2),
        "tdoa_ms": tdoa_vec,
        "is_click_echo": False,
        "echo_lag_ms": None,
    }


def flag_surface_click_echoes(clicks: list[dict]) -> None:
    n = len(clicks)
    if n < 2:
        return

    short_pairs: list[tuple[int, int, float]] = []
    for i in range(n):
        ti = clicks[i]["t"]
        for j in range(i + 1, n):
            dt_ms = (clicks[j]["t"] - ti) * 1000.0
            if dt_ms > 22.0:
                break
            if dt_ms >= 2.0 and clicks[j]["level_db"] <= clicks[i]["level_db"] + 1.5:
                short_pairs.append((i, j, dt_ms))

    for idx_p, (i, j, dt_ms) in enumerate(short_pairs):
        if clicks[i]["is_click_echo"]:
            continue
        lvl_diff = clicks[j]["level_db"] - clicks[i]["level_db"]
        spec_diff = abs(clicks[j]["centroid_khz"] - clicks[i]["centroid_khz"])

        if dt_ms < 10.5 and lvl_diff <= 0.5:
            clicks[j]["is_click_echo"] = True
            clicks[j]["echo_lag_ms"] = round(dt_ms, 2)
            continue

        ti = clicks[i]["t"]
        repeated_lag = any(
            (p_idx != idx_p)
            and abs(clicks[i2]["t"] - ti) <= 3.0
            and abs(dt2 - dt_ms) <= 1.8
            for p_idx, (i2, _j2, dt2) in enumerate(short_pairs)
        )
        if repeated_lag and lvl_diff <= 0.5:
            clicks[j]["is_click_echo"] = True
            clicks[j]["echo_lag_ms"] = round(dt_ms, 2)
            continue

        if dt_ms <= 20.0 and lvl_diff <= -4.5 and spec_diff <= 1.8:
            next_is_burst = (
                j + 1 < n
                and 11.0 <= (clicks[j + 1]["t"] - clicks[j]["t"]) * 1000.0 <= 26.0
                and abs(clicks[j + 1]["level_db"] - clicks[j]["level_db"]) <= 4.0
            )
            if not next_is_burst:
                clicks[j]["is_click_echo"] = True
                clicks[j]["echo_lag_ms"] = round(dt_ms, 2)


def deinterleave_caller_tracks(clicks: list[dict]) -> list[list[dict]]:
    direct = [c for c in clicks if not c["is_click_echo"]]
    if not direct:
        return []

    has_tdoa = len(direct[0]["tdoa_ms"]) > 0
    active_tracks: list[list[dict]] = []
    finished_tracks: list[list[dict]] = []

    for c in direct:
        t_now = c["t"]
        still_active: list[list[dict]] = []
        for tr in active_tracks:
            if t_now - tr[-1]["t"] > 1.95:
                finished_tracks.append(tr)
            else:
                still_active.append(tr)
        active_tracks = still_active

        best_tr_idx = -1
        best_cost = 999.0

        for ti, tr in enumerate(active_tracks):
            last = tr[-1]
            dt_s = t_now - last["t"]
            if dt_s < 0.0115:
                continue

            cost = 0.0
            if has_tdoa and last["tdoa_ms"] and c["tdoa_ms"]:
                tdoa_diff = float(np.median(np.abs(np.asarray(c["tdoa_ms"]) - np.asarray(last["tdoa_ms"]))))
                if tdoa_diff > 0.65:
                    continue
                cost += 2.6 * (tdoa_diff / 0.16)

            lvl_diff = abs(c["level_db"] - last["level_db"])
            cost += 1.0 * (lvl_diff / 6.5)

            spec_diff = abs(c["centroid_khz"] - last["centroid_khz"])
            cost += 0.65 * (spec_diff / 2.4)

            if (
                math.isfinite(c["ipi_ms"])
                and math.isfinite(last["ipi_ms"])
                and c["ipi_clarity"] >= 0.25
                and last["ipi_clarity"] >= 0.25
            ):
                ipi_diff = abs(c["ipi_ms"] - last["ipi_ms"])
                cost += 0.9 * (ipi_diff / 0.45)

            if len(tr) >= 2:
                prev_dt = tr[-1]["t"] - tr[-2]["t"]
                log_ratio = abs(math.log(max(dt_s, 1e-3) / max(prev_dt, 1e-3)))
                cost += 0.55 * (log_ratio / 0.70)
            else:
                if dt_s > 0.65:
                    cost += 0.8

            max_accept_cost = 3.2 if has_tdoa else 2.55
            if not has_tdoa and lvl_diff > 11.5:
                continue
            if cost < max_accept_cost and cost < best_cost:
                best_cost = cost
                best_tr_idx = ti

        if best_tr_idx >= 0:
            active_tracks[best_tr_idx].append(c)
        else:
            active_tracks.append([c])

    finished_tracks.extend(active_tracks)
    finished_tracks.sort(key=lambda tr: tr[0]["t"])
    return finished_tracks


def split_track_into_units(track: list[dict]) -> list[list[dict]]:
    if not track:
        return []
    raw_units: list[list[dict]] = []
    cur: list[dict] = [track[0]]
    for c in track[1:]:
        dt_s = c["t"] - cur[-1]["t"]
        split_here = False
        if dt_s > 0.72:
            split_here = True
        elif len(cur) >= 3:
            prior_gaps = np.diff([x["t"] for x in cur])
            med_prior = float(np.median(prior_gaps[-4:]))
            if dt_s > max(0.48, 3.8 * med_prior):
                split_here = True
        if split_here:
            raw_units.append(cur)
            cur = [c]
        else:
            cur.append(c)
    raw_units.append(cur)

    # Detach stray leading foraging click (>0.46 s & >2.8x median interior gap) from tight 3+ social codas
    units: list[list[dict]] = []
    for u in raw_units:
        if len(u) >= 4:
            gaps = np.diff([x["t"] for x in u])
            med_rest = float(np.median(gaps[1:]))
            if gaps[0] > max(0.46, 2.8 * med_rest) and med_rest <= 0.34:
                units.append([u[0]])
                units.append(u[1:])
                continue
        units.append(u)
    return units


def flag_coda_level_echoes(units: list[dict]) -> None:
    units.sort(key=lambda u: u["start_s"])
    n = len(units)
    for i in range(n):
        ua = units[i]
        if ua["is_coda_echo"] or ua["n_clicks"] < 2:
            continue
        ga = np.asarray(ua["icis_s"], dtype=np.float64)
        for j in range(i + 1, n):
            ub = units[j]
            dt_onset = ub["start_s"] - ua["start_s"]
            if dt_onset > 1.60:
                break
            if dt_onset < 0.018 or ub["n_clicks"] < 2:
                continue
            if abs(ub["n_clicks"] - ua["n_clicks"]) > 1:
                continue
            gb = np.asarray(ub["icis_s"], dtype=np.float64)
            m_min = min(len(ga), len(gb))
            if m_min < 1:
                continue
            rms_pre = float(np.sqrt(np.mean((ga[:m_min] - gb[:m_min]) ** 2)))
            rms_suf = float(np.sqrt(np.mean((ga[-m_min:] - gb[-m_min:]) ** 2)))
            rms_best = min(rms_pre, rms_suf)
            lvl_diff = ub["mean_level_db"] - ua["mean_level_db"]
            if (rms_best <= 0.0035 and dt_onset <= 0.75 and lvl_diff <= 0.5) or (
                rms_best <= 0.0045 and lvl_diff <= -2.5
            ):
                ub["is_coda_echo"] = True
                ub["coda_echo_of_start_s"] = ua["start_s"]
                ub["coda_echo_lag_ms"] = round(dt_onset * 1000.0, 2)


def reconstruct_conversations(
    clean_units: list[dict],
    file_id: str,
    source: str,
    ocean: str,
    max_gap_s: float = CONV_MAX_GAP_S,
) -> list[dict]:
    """Group clean social units into full Conversations (`solo_monologue` vs `dyadic_dialogue` vs `multiwhale_chorus`),
    cluster caller identities (`Whale A`, `Whale B`, ...) across pauses, and annotate every unit in-place with
    both its canonical fixed-size `3.20 s` window and its exact conversational coordinates.
    """
    if not clean_units:
        return []

    clean_units.sort(key=lambda u: (u["start_s"], u["end_s"]))

    # 1. Partition into contiguous conversation bouts (silence > max_gap_s splits bouts)
    bouts: list[list[dict]] = [[clean_units[0]]]
    bout_end = clean_units[0]["end_s"]
    for u in clean_units[1:]:
        if u["start_s"] - bout_end > max_gap_s:
            bouts.append([u])
            bout_end = u["end_s"]
        else:
            bouts[-1].append(u)
            bout_end = max(bout_end, u["end_s"])

    conversations: list[dict] = []
    for b_idx, b_units in enumerate(bouts):
        c_start = round(float(min(u["start_s"] for u in b_units)), 6)
        c_end = round(float(max(u["end_s"] for u in b_units)), 6)
        c_dur = round(max(c_end - c_start, 0.01), 4)
        conv_id = hashlib.sha1(f"{source}|{file_id}|conv{b_idx}|{c_start:.3f}".encode("utf-8")).hexdigest()[:12]

        # 2. Cluster turns across the full bout into persistent Whale Slots (Whale A, Whale B, Whale C, ...)
        # Each slot tracks running history of assigned turns for physical compatibility checks.
        slots: list[list[dict]] = []
        unit_slot_idx: list[int] = []

        for u in b_units:
            u_t0, u_t1 = u["start_s"], max(u["end_s"], u["start_s"] + 0.02)
            u_tdoa = np.asarray(u.get("tdoa_ms") or [], dtype=np.float64)
            u_ipi = u.get("median_ipi_ms")
            u_lvl = float(u.get("mean_level_db") or -40.0)
            u_trk = str(u.get("caller_track_id") or "")

            best_s = -1
            best_dist = 999.0
            for si, s_turns in enumerate(slots):
                last = s_turns[-1]
                # Hard physical constraint 1: simultaneous temporal overlap -> CANNOT be the same whale!
                overlaps_slot = any(
                    not (u_t1 <= prev["start_s"] + 0.008 or u_t0 >= max(prev["end_s"], prev["start_s"] + 0.02) - 0.008)
                    for prev in s_turns[-4:]
                )
                if overlaps_slot:
                    continue

                # If both came from the exact same continuous sub-second deinterleaved caller track, keep together
                if u_trk and u_trk == last.get("caller_track_id"):
                    best_s = si
                    best_dist = -1.0
                    break

                dist = 0.0
                dt_turn = max(0.0, u_t0 - last["end_s"])

                # Hard physical constraint 2: Array TDOA bearing separation
                l_tdoa = np.asarray(last.get("tdoa_ms") or [], dtype=np.float64)
                if u_tdoa.size > 0 and l_tdoa.size == u_tdoa.size:
                    td_diff = float(np.max(np.abs(u_tdoa - l_tdoa)))
                    # Allow slow whale drift (~0.025 ms/s), veto sharp jump
                    max_td = 0.65 + 0.025 * min(dt_turn, 30.0)
                    if td_diff > max_td:
                        continue
                    dist += 2.2 * (td_diff / 0.35)

                # Hard physical constraint 3: Whale body-size IPI (only hard-veto when both turns have >=3 clicks for stable median IPI)
                slot_ipis = [t["median_ipi_ms"] for t in s_turns if t.get("median_ipi_ms") is not None and t.get("n_clicks", 0) >= 3]
                if u_ipi is not None and u.get("n_clicks", 0) >= 3 and slot_ipis:
                    med_slot_ipi = float(np.median(slot_ipis))
                    ipi_diff = abs(float(u_ipi) - med_slot_ipi)
                    if ipi_diff > 1.10:
                        continue
                    dist += 1.4 * (ipi_diff / 0.45)

                # Physical cue 4: Sudden mono received-level step (wearer/near whale vs partner whale)
                lvl_diff = abs(u_lvl - float(last.get("mean_level_db") or u_lvl))
                if u_tdoa.size == 0 and dt_turn <= 18.0 and lvl_diff > 10.5:
                    continue
                dist += 0.85 * (lvl_diff / 8.0)

                if dist < 3.1 and dist < best_dist:
                    best_dist = dist
                    best_s = si

            if best_s >= 0:
                slots[best_s].append(u)
                unit_slot_idx.append(best_s)
            else:
                slots.append([u])
                unit_slot_idx.append(len(slots) - 1)

        # Rank caller slots by total units (most active speaker = Whale A, second = Whale B, ...)
        slot_order = sorted(range(len(slots)), key=lambda si: (-len(slots[si]), slots[si][0]["start_s"]))
        slot_remap = {old_i: new_i for new_i, old_i in enumerate(slot_order)}
        n_callers = len(slots)

        if n_callers == 1:
            conv_mode = "solo_monologue"
        elif n_callers == 2:
            conv_mode = "dyadic_dialogue"
        else:
            conv_mode = "multiwhale_chorus"

        n_switches = 0
        n_overlaps = 0
        response_gaps: list[float] = []

        for ti, u in enumerate(b_units):
            c_idx = slot_remap[unit_slot_idx[ti]]
            letter = chr(ord("A") + min(c_idx, 25))
            c_label = f"Whale {letter}"

            # Standardized fixed-size 3.200 s small segment coordinates!
            u["canon_win_s"] = CANON_WIN_S
            u["canon_t0_s"] = round(u["start_s"] - CANON_PRE_S, 6)
            u["canon_t1_s"] = round(u["start_s"] - CANON_PRE_S + CANON_WIN_S, 6)

            u["conv_id"] = conv_id
            u["conv_start_s"] = c_start
            u["conv_end_s"] = c_end
            u["conv_dur_s"] = c_dur
            u["conv_n_units"] = len(b_units)
            u["conv_n_callers"] = n_callers
            u["conv_mode"] = conv_mode
            u["caller_idx"] = c_idx
            u["caller_label"] = c_label
            u["turn_index"] = ti

            if ti == 0:
                u["prev_turn_gap_s"] = None
                u["prev_caller_label"] = ""
                u["turn_role"] = "solo" if n_callers == 1 else "opener"
            else:
                prev_u = b_units[ti - 1]
                gap_s = round(u["start_s"] - prev_u["end_s"], 4)
                u["prev_turn_gap_s"] = gap_s
                u["prev_caller_label"] = prev_u["caller_label"]
                is_ov = gap_s < -0.005
                is_sw = c_label != prev_u["caller_label"]
                if is_ov:
                    n_overlaps += 1
                if is_sw:
                    n_switches += 1
                    if gap_s >= -0.5:
                        response_gaps.append(gap_s)
                if n_callers == 1:
                    u["turn_role"] = "solo"
                elif is_ov and is_sw:
                    u["turn_role"] = "overlap_interrupt"
                elif is_sw:
                    u["turn_role"] = "turn_switch"
                else:
                    u["turn_role"] = "self_continue"

        roster = []
        for old_i in slot_order:
            c_idx = slot_remap[old_i]
            letter = chr(ord("A") + min(c_idx, 25))
            st_u = slots[old_i]
            ipis = [x["median_ipi_ms"] for x in st_u if x.get("median_ipi_ms") is not None]
            roster.append({
                "caller_label": f"Whale {letter}",
                "n_units": len(st_u),
                "n_clicks": sum(x["n_clicks"] for x in st_u),
                "median_ipi_ms": round(float(np.median(ipis)), 2) if ipis else None,
                "mean_level_db": round(float(np.mean([x.get("mean_level_db", -40.0) for x in st_u])), 1),
            })

        conversations.append({
            "conv_id": conv_id,
            "source": source,
            "ocean": ocean,
            "file": file_id,
            "conv_start_s": c_start,
            "conv_end_s": c_end,
            "conv_dur_s": c_dur,
            "conv_mode": conv_mode,
            "n_callers": n_callers,
            "n_units": len(b_units),
            "n_clicks_total": sum(x["n_clicks"] for x in b_units),
            "n_turn_switches": n_switches,
            "n_overlaps": n_overlaps,
            "median_response_gap_s": round(float(np.median(response_gaps)), 3) if response_gaps else None,
            "caller_roster_json": json.dumps(roster),
        })

    return conversations


class CodaSegmentatorV1:
    """End-to-end echo-, overlap-, and conversation-aware `1..45+` click social unit segmentator."""

    def __init__(
        self,
        ckpt_path: Path | None = None,
        dev: torch.device | None = None,
        th_coda_reply: float = 0.68,
        th_coda_anchor: float = 0.94,
        th_click_in_coda: float = 0.42,
        th_click_social: float = 0.80,
        max_sonar: float = 0.145,
        max_vessel: float = 0.25,
        prescreen_crest: float = 4.0,
    ):
        self.model, self.dev = load_backbone(ckpt_path, dev)
        self.th_coda_reply = th_coda_reply
        self.th_coda_anchor = th_coda_anchor
        self.th_click_in_coda = th_click_in_coda
        self.th_click_social = th_click_social
        self.max_sonar = max_sonar
        self.max_vessel = max_vessel
        self.prescreen_crest = prescreen_crest

    def segment_waveform(
        self,
        x_raw: np.ndarray,
        sr: int,
        file_id: str = "",
        source: str = "",
        ocean: str = "",
        include_1click_2click: bool = True,
    ) -> dict:
        x_arr = np.asarray(x_raw, dtype=np.float32)
        if x_arr.ndim == 1:
            x_multi = x_arr[:, None]
        else:
            x_multi = x_arr
        n_samples, n_ch = x_multi.shape
        dur_s = n_samples / float(sr) if sr > 0 else 0.0
        if n_samples < int(0.25 * sr):
            return {"units": [], "echo_units": [], "conversations": [], "veto_summary": {}, "dur_s": dur_s}

        if n_ch > 1:
            step_c = max(1, sr // 24000)
            hf_d = np.abs(np.diff(x_multi[::step_c], axis=0))
            if len(hf_d) >= 32:
                meds = np.median(hf_d[::4], axis=0) + 1e-9
                p999 = np.percentile(hf_d, 99.9, axis=0)
                crests = p999 / meds
                if n_ch >= 6:
                    # 6-ch towed array (e.g. Hawaii HICEAS): select cleaner 3-phone triplet (rear [3,4,5] vs front [0,1,2])
                    if float(np.mean(crests[3:6])) >= float(np.mean(crests[0:3])) * 0.92:
                        x_multi = x_multi[:, 3:6]
                        crests = crests[3:6]
                    else:
                        x_multi = x_multi[:, 0:3]
                        crests = crests[0:3]
                    n_ch = x_multi.shape[1]
                order = [int(i) for i in np.argsort(-crests)[: min(n_ch, 4)]]
                top_cr = float(crests[order[0]])
                alive = [i for i in order if float(crests[i]) >= max(3.2, 0.42 * top_cr)]
                if len(alive) >= 2:
                    order = alive
                elif len(order) >= 2:
                    order = order[:2]
                x_multi = x_multi[:, order]
                n_ch = x_multi.shape[1]

        # Keep single best native-rate channel for high-precision IPI refinement when sr > 96 kHz
        sr_native = int(sr)
        x_native_ch0 = x_multi[:, 0] if sr_native > 96000 else None

        # If ultrasonic (>96 kHz, e.g. 200-500 kHz HARP/towed array), brick-wall downsample channels to 48 kHz first
        # (cuts Hilbert/filter RAM & CPU by 10x while preserving full 0-24 kHz coda/IPI/vowel/TDOA physics!)
        if sr > 96000:
            keep_c = min(n_ch, 4)
            x_multi = np.stack([resample_to_48k(x_multi[:, c], sr) for c in range(keep_c)], axis=1)
            sr = SR
            n_samples, n_ch = x_multi.shape

        x0 = x_multi[:, 0]
        x48 = resample_to_48k(x0, sr)
        x_bp0 = bandpass_clicks(x0, sr)
        x48_bp = x_bp0 if sr == SR else bandpass_clicks(x48, SR)
        if self.prescreen_crest > 0 and x48_bp.size > 256:
            med_bp = float(np.median(np.abs(x48_bp[::8]))) + 1e-9
            if (float(np.max(np.abs(x48_bp))) / med_bp) < 3.6:
                return {"units": [], "echo_units": [], "conversations": [], "veto_summary": {"quiet_prescreen_skip": 1}, "dur_s": dur_s}

        probs = score_continuous_48k(
            self.model, x48, self.dev, bs=24, prescreen_crest=self.prescreen_crest, x48_bp=x48_bp
        )
        n_frames = probs.shape[1]
        if n_frames == 0:
            return {"units": [], "echo_units": [], "conversations": [], "veto_summary": {}, "dur_s": dur_s}

        p_click = probs[IDX_CLICK]
        p_coda = probs[IDX_CODA]
        p_sonar = probs[IDX_SONAR]
        p_vessel = probs[IDX_VESSEL]

        # Fast exit if recording cannot possibly contain a neural or multi-hydrophone array anchor coda!
        max_p_coda = float(np.max(p_coda))
        max_p_click = float(np.max(p_click))
        allow_multich_array = (n_ch >= 2 and max_p_click >= 0.90)
        if (max_p_coda < self.th_coda_reply and not allow_multich_array) or max_p_click < self.th_click_in_coda:
            return {"units": [], "echo_units": [], "conversations": [], "veto_summary": {"below_coda_floor": 1}, "dur_s": dur_s}

        env0 = np.abs(signal.hilbert(x_bp0)).astype(np.float32)
        noise_floor_env = float(np.percentile(env0[:: max(1, sr // 4000)], 50)) + 1e-9

        if n_ch >= 2:
            eff_click_curve = np.where((p_coda >= 0.25) | (p_click >= 0.45), p_click, 0.0)
        else:
            eff_click_curve = np.where(p_coda >= 0.30, p_click, np.where(p_click >= self.th_click_social, p_click, 0.0))
        min_frame_dist = max(2, int(round(0.008 / DT)))
        pk_frames, _ = signal.find_peaks(eff_click_curve, height=self.th_click_in_coda, distance=min_frame_dist)
        if len(pk_frames) == 0:
            return {"units": [], "echo_units": [], "conversations": [], "veto_summary": {"no_peaks": 1}, "dur_s": dur_s}

        veto_reasons: dict[str, int] = collections.Counter()
        raw_clicks: list[dict] = []
        tonal_cache: dict[int, tuple[float, float]] = {}

        def get_block_tonal_and_hiband(t_sec: float) -> tuple[float, float]:
            blk = int(t_sec // 5.0)
            if blk in tonal_cache:
                return tonal_cache[blk]
            i0 = max(0, int(round((blk * 5.0) * SR)))
            i1 = min(len(x48), i0 + WIN_N)
            seg = x48[i0:i1]
            if len(seg) < 2048:
                tonal_cache[blk] = (0.0, 0.0)
                return (0.0, 0.0)
            f, psd = signal.welch(seg - float(np.mean(seg)), SR, nperseg=2048)
            m_hi = (f >= 1500.0) & (f <= min(22000.0, 0.46 * sr))
            if not np.any(m_hi):
                tonal_cache[blk] = (0.0, 0.0)
                return (0.0, 0.0)
            psd_hi = 10.0 * np.log10(psd[m_hi] + 1e-20)
            tonal_db = float(np.max(psd_hi) - np.median(psd_hi))
            m_sw = (f >= 2000.0) & (f <= min(16000.0, 0.46 * sr))
            m_lo = (f >= 50.0) & (f <= 800.0)
            hi_lo = float(10.0 * np.log10((np.mean(psd[m_sw]) + 1e-20) / (np.mean(psd[m_lo]) + 1e-20)))
            tonal_cache[blk] = (tonal_db, hi_lo)
            return (tonal_db, hi_lo)

        for pf in pk_frames:
            w_lo = max(0, pf - 180)
            w_hi = min(n_frames, pf + 180)
            loc_sonar = float(np.max(p_sonar[w_lo:w_hi]))
            loc_vessel = float(np.mean(p_vessel[w_lo:w_hi]))
            loc_coda_p = float(np.max(p_coda[max(0, pf - 35) : min(n_frames, pf + 35)]))
            # Strict sonar veto on open ocean recordings (allow slightly higher sonar head score ONLY when coda=0.995+ on close DTAGs)
            if loc_sonar >= self.max_sonar and loc_coda_p < 0.985:
                veto_reasons["veto_neural_sonar"] += 1
                continue
            if loc_sonar >= 0.25:
                veto_reasons["veto_neural_sonar"] += 1
                continue
            if loc_vessel >= self.max_vessel and loc_coda_p < 0.85:
                veto_reasons["veto_neural_vessel"] += 1
                continue

            t_rough = pf * DT
            tonal_db, hi_lo_db = get_block_tonal_and_hiband(t_rough)
            if tonal_db > 23.0 and loc_coda_p < 0.96:
                veto_reasons["veto_narrowband_tonal"] += 1
                continue

            attr = measure_click_attributes(x_multi, x_bp0, env0, noise_floor_env, sr, t_rough)
            if not attr:
                continue
            # Reject non-impulsive tonal/CW transients (< 18% of 80 ms energy inside 8 ms pulse)
            if attr["pulse_conc"] < 0.18:
                veto_reasons["veto_non_impulsive_tone"] += 1
                continue

            # Local sustained coda duration (`p_coda >= 0.80`) inside +/- 2.56 s around click
            c_lo = max(0, pf - 960)
            c_hi = min(n_frames, pf + 960)
            coda_dur80_s = float(np.sum(p_coda[c_lo:c_hi] >= 0.80) * DT)

            attr["p_click"] = round(float(p_click[pf]), 4)
            attr["p_coda"] = round(loc_coda_p, 4)
            attr["coda_dur80_s"] = round(coda_dur80_s, 3)
            attr["p_sonar"] = round(loc_sonar, 4)
            attr["p_vessel"] = round(loc_vessel, 4)
            attr["tonal_peak_db"] = round(tonal_db, 2)
            attr["hi_lo_db"] = round(hi_lo_db, 2)
            raw_clicks.append(attr)

        if not raw_clicks:
            return {"units": [], "echo_units": [], "conversations": [], "veto_summary": dict(veto_reasons), "dur_s": dur_s}

        raw_clicks.sort(key=lambda c: c["t"])
        dedup_clicks: list[dict] = [raw_clicks[0]]
        for c in raw_clicks[1:]:
            if (c["t"] - dedup_clicks[-1]["t"]) < 0.0018:
                if c["level_db"] > dedup_clicks[-1]["level_db"]:
                    dedup_clicks[-1] = c
            else:
                dedup_clicks.append(c)

        flag_surface_click_echoes(dedup_clicks)
        n_click_echoes = sum(1 for c in dedup_clicks if c["is_click_echo"])
        if n_click_echoes:
            veto_reasons["suppressed_click_echoes"] += n_click_echoes

        caller_tracks = deinterleave_caller_tracks(dedup_clicks)

        candidate_units: list[dict] = []
        anchor_coda_times: list[float] = []
        foraging_spans: list[tuple[float, float]] = []
        buzz_times: list[float] = []

        # Detect terminal feeding buzzes/creaks (>=12 consecutive clicks with ICI < 45 ms) for Stage 4 LISTENER context
        dir_times = [c["t"] for c in dedup_clicks if not c["is_click_echo"]]
        if len(dir_times) >= 12:
            run_s = 0
            for k_b in range(1, len(dir_times)):
                if (dir_times[k_b] - dir_times[k_b - 1]) < 0.045:
                    if k_b - run_s == 11:
                        buzz_times.append(dir_times[run_s])
                else:
                    run_s = k_b

        min_anchor_dur80 = min(0.58, max(0.22, 0.22 * dur_s))

        for tr_idx, tr in enumerate(caller_tracks):
            tr_times = np.array([c["t"] for c in tr], dtype=np.float64)
            tr_is_foraging_train = False
            if len(tr_times) >= 6:
                tr_gaps = np.diff(tr_times)
                reg_gaps = tr_gaps[(tr_gaps >= 0.35) & (tr_gaps <= 2.2)]
                if len(reg_gaps) >= 5 and (len(reg_gaps) / len(tr_gaps)) >= 0.68:
                    cv_tr = float(np.std(reg_gaps) / max(np.mean(reg_gaps), 1e-6))
                    med_reg = float(np.median(reg_gaps))
                    if (cv_tr < 0.22 and float(np.max([c["p_coda"] for c in tr])) < 0.82) or (med_reg >= 0.46 and cv_tr < 0.18):
                        tr_is_foraging_train = True
                        foraging_spans.append((float(tr_times[0]), float(tr_times[-1])))

            sub_units = split_track_into_units(tr)
            for u_clicks in sub_units:
                m_c = len(u_clicks)
                t_vec = [c["t"] for c in u_clicks]
                icis = [round(t_vec[k + 1] - t_vec[k], 6) for k in range(m_c - 1)]
                p_coda_max = max(c["p_coda"] for c in u_clicks)
                p_coda_mean = float(np.mean([c["p_coda"] for c in u_clicks]))
                p_click_max = max(c["p_click"] for c in u_clicks)
                p_click_mean = float(np.mean([c["p_click"] for c in u_clicks]))
                dur80_max = max(c["coda_dur80_s"] for c in u_clicks)
                sonar_max = max(c["p_sonar"] for c in u_clicks)
                mean_snr = float(np.mean([c["snr_db"] for c in u_clicks]))
                mean_lvl = float(np.mean([c["level_db"] for c in u_clicks]))

                is_anchor = False
                if m_c >= 3:
                    cv_ici = float(np.std(icis) / max(np.mean(icis), 1e-6))
                    med_ici = float(np.median(icis))
                    if m_c >= 6 and cv_ici < 0.04:
                        veto_reasons["veto_mechanical_steady_ici"] += 1
                        continue
                    if tr_is_foraging_train or (m_c >= 5 and med_ici > 0.40 and cv_ici < 0.075 and p_coda_max < 0.88):
                        veto_reasons["veto_echolocation_train"] += 1
                        continue

                    tdoa_sd_ms = 9.9
                    if n_ch >= 2 and u_clicks[0]["tdoa_ms"]:
                        td_mat = np.asarray([c["tdoa_ms"] for c in u_clicks], dtype=np.float64)
                        tdoa_sd_ms = float(np.min(np.std(td_mat, axis=0)))

                    is_multich_array_coda = (
                        n_ch >= 2
                        and 3 <= m_c <= 25
                        and med_ici <= 0.36
                        and max(icis) <= 0.56
                        and min(icis) >= 0.020
                        and (m_c < 5 or cv_ici >= 0.045)
                        and p_click_max >= 0.92
                        and p_click_mean >= (0.85 if m_c == 3 else 0.72)
                        and sonar_max < 0.135
                        and mean_snr >= 11.5
                        and tdoa_sd_ms <= 0.180
                    )

                    if p_coda_max < self.th_coda_reply and not is_multich_array_coda:
                        veto_reasons["below_coda_threshold"] += 1
                        continue
                    ukind = "coda_3plus"
                    # High-certainty Conversation Anchor check:
                    #  (a) Standard neural anchor (p_coda >= 0.94, dur80 >= 0.58s), OR
                    #  (b) Crisp high-certainty short coda (p_coda >= 0.985, p_click >= 0.95, sonar < 0.08, dur80 >= 0.20s), OR
                    #  (c) Multi-hydrophone bearing-coherent array anchor (n_ch >= 2, TDOA SD <= 0.16ms on 4+ clicks)
                    if (
                        p_coda_max >= self.th_coda_anchor
                        and p_click_max >= 0.90
                        and dur80_max >= min_anchor_dur80
                        and (sonar_max < self.max_sonar or p_coda_max >= 0.99)
                    ) or (
                        p_coda_max >= 0.985
                        and p_click_max >= 0.95
                        and dur80_max >= 0.20
                        and sonar_max < 0.080
                        and med_ici <= 0.38
                    ) or (
                        is_multich_array_coda
                        and (
                            (m_c >= 4 and p_click_max >= 0.96 and p_click_mean >= 0.82 and tdoa_sd_ms <= 0.160)
                            or (m_c == 3 and p_click_mean >= 0.92 and tdoa_sd_ms <= 0.045)
                        )
                        and med_ici <= 0.34
                        and max(icis) <= 0.52
                        and p_click_max >= 0.95
                        and sonar_max < 0.115
                        and mean_snr >= 12.0
                    ):
                        is_anchor = True
                        anchor_coda_times.append(t_vec[0])

                elif m_c == 2:
                    if not include_1click_2click or tr_is_foraging_train:
                        continue
                    gap1 = icis[0]
                    if not (0.022 <= gap1 <= 0.62):
                        continue
                    if p_click_mean < self.th_click_social or mean_snr < 10.0:
                        continue
                    ukind = "pair_2click"

                else:
                    if not include_1click_2click or tr_is_foraging_train:
                        continue
                    if u_clicks[0]["p_click"] < max(self.th_click_social, 0.84) or mean_snr < 12.0:
                        continue
                    ukind = "single_1click"

                valid_ipis = [c["ipi_ms"] for c in u_clicks if math.isfinite(c["ipi_ms"]) and c["ipi_clarity"] >= 0.20]
                med_ipi = round(float(np.median(valid_ipis)), 3) if valid_ipis else None
                mean_ai = round(float(np.mean([c["vowel_ai_db"] for c in u_clicks])), 2)
                mean_cent = round(float(np.mean([c["centroid_khz"] for c in u_clicks])), 3)
                tdoa_med = (
                    tuple(round(float(x), 3) for x in np.median([c["tdoa_ms"] for c in u_clicks], axis=0))
                    if u_clicks[0]["tdoa_ms"]
                    else ()
                )

                candidate_units.append({
                    "file": file_id,
                    "source": source,
                    "ocean": ocean,
                    "unit_kind": ukind,
                    "is_anchor_coda": is_anchor,
                    "caller_track_id": f"{file_id}:T{tr_idx}",
                    "n_clicks": m_c,
                    "start_s": round(t_vec[0], 6),
                    "end_s": round(t_vec[-1], 6),
                    "dur_s": round(t_vec[-1] - t_vec[0], 6),
                    "click_times_s": t_vec,
                    "icis_s": icis,
                    "icis_ms": [round(g * 1000.0, 2) for g in icis],
                    "p_coda_max": round(p_coda_max, 4),
                    "p_coda_mean": round(p_coda_mean, 4),
                    "p_click_mean": round(p_click_mean, 4),
                    "p_sonar_max": round(sonar_max, 4),
                    "p_vessel_max": round(max(c["p_vessel"] for c in u_clicks), 4),
                    "mean_snr_db": round(mean_snr, 2),
                    "mean_level_db": round(mean_lvl, 2),
                    "median_ipi_ms": med_ipi,
                    "mean_centroid_khz": mean_cent,
                    "vowel_ai_db": mean_ai,
                    "tdoa_ms": list(tdoa_med),
                    "n_channels": n_ch,
                    "sr_hz": sr,
                    "is_coda_echo": False,
                    "coda_echo_of_start_s": None,
                    "coda_echo_lag_ms": None,
                    "detector_version": DETECTOR_VERSION,
                })

        # Anchor-Gated Conversation Filter:
        # Group candidate units into provisional bouts (<= 90 s gap) and keep ONLY bouts anchored
        # by at least one high-certainty Sperm Whale Anchor Coda!
        if not anchor_coda_times:
            veto_reasons["unanchored_non_sperm_bout"] += len(candidate_units)
            return {"units": [], "echo_units": [], "conversations": [], "veto_summary": dict(veto_reasons), "dur_s": dur_s}

        candidate_units.sort(key=lambda u: u["start_s"])
        prov_bouts: list[list[dict]] = [[candidate_units[0]]]
        b_end = candidate_units[0]["end_s"]
        for u in candidate_units[1:]:
            if u["start_s"] - b_end > CONV_MAX_GAP_S:
                prov_bouts.append([u])
                b_end = u["end_s"]
            else:
                prov_bouts[-1].append(u)
                b_end = max(b_end, u["end_s"])

        contextual_units: list[dict] = []
        for pb in prov_bouts:
            if any(u["is_anchor_coda"] for u in pb):
                coda3_spans = [(u["start_s"], u["end_s"]) for u in pb if u["unit_kind"] == "coda_3plus"]
                for u in pb:
                    if u["unit_kind"] == "coda_3plus" or u["p_coda_max"] >= 0.32:
                        contextual_units.append(u)
                    elif any(a - 14.0 <= u["start_s"] <= b + 14.0 for a, b in coda3_spans):
                        contextual_units.append(u)
                    else:
                        veto_reasons["distant_isolated_foraging_click"] += 1
            else:
                veto_reasons["unanchored_non_sperm_bout"] += len(pb)

        flag_coda_level_echoes(contextual_units)
        clean_units = [u for u in contextual_units if not u["is_coda_echo"]]
        echo_units = [u for u in contextual_units if u["is_coda_echo"]]
        if echo_units:
            veto_reasons["suppressed_coda_double_echoes"] += len(echo_units)

        # Reconstruct full conversations & annotate every unit with canonical 3.20 s window + turn role
        conversations = reconstruct_conversations(clean_units, file_id=file_id, source=source, ocean=ocean)

        # Native-rate high-precision IPI refinement (for >96 kHz broadband recordings!)
        for u in clean_units:
            if x_native_ch0 is not None and sr_native > 96000:
                nat_ipis = []
                nat_clars = []
                for tc in u["click_times_s"][:12]:
                    ip_v, cl_v = measure_native_rate_ipi_click(x_native_ch0, sr_native, float(tc))
                    if math.isfinite(ip_v) and cl_v >= 0.18:
                        nat_ipis.append(ip_v)
                        nat_clars.append(cl_v)
                if nat_ipis:
                    u["median_ipi_ms"] = round(float(np.median(nat_ipis)), 3)
                    u["ipi_confidence"] = round(float(np.median(nat_clars)), 3)
                else:
                    u["ipi_confidence"] = 0.0
            else:
                u["ipi_confidence"] = 0.5 if u.get("median_ipi_ms") is not None else 0.0
            u["sr_hz"] = sr_native

        # Stage 4 LISTENER Behavioral Context: pre/post [-60 s, +120 s] foraging/buzz state + caller dTDOA/dt bearing drift
        conv_beh_map: dict[str, dict] = {}
        for conv in conversations:
            cs, ce = float(conv["conv_start_s"]), float(conv["conv_end_s"])
            pre_for = any((b >= cs - 60.0 and a <= cs) for a, b in foraging_spans)
            post_for = any((b >= ce and a <= ce + 120.0) for a, b in foraging_spans)
            pre_bz = sum(1 for tb in buzz_times if cs - 60.0 <= tb <= cs)
            post_bz = sum(1 for tb in buzz_times if ce <= tb <= ce + 120.0)
            conv["pre_60s_foraging_train_active"] = pre_for
            conv["post_60s_foraging_train_active"] = post_for
            conv["pre_60s_buzz_count"] = pre_bz
            conv["post_60s_buzz_count"] = post_bz
            conv_beh_map[conv["conv_id"]] = {
                "pre_60s_foraging_train_active": pre_for,
                "post_60s_foraging_train_active": post_for,
                "pre_60s_buzz_count": pre_bz,
                "post_60s_buzz_count": post_bz,
            }

        by_conv_caller: dict[tuple[str, str], list[tuple[float, float]]] = collections.defaultdict(list)
        for u in clean_units:
            if u.get("tdoa_ms"):
                by_conv_caller[(u["conv_id"], u["caller_label"])].append((float(u["start_s"]), float(u["tdoa_ms"][0])))
        drift_map: dict[tuple[str, str], float | None] = {}
        for ck, pts in by_conv_caller.items():
            if len(pts) >= 2 and (pts[-1][0] - pts[0][0]) >= 2.0:
                ts = np.array([p[0] for p in pts], dtype=np.float64)
                ys = np.array([p[1] for p in pts], dtype=np.float64)
                t_c = ts - ts.mean()
                denom = float(np.sum(t_c * t_c))
                slope_per_min = float(np.sum(t_c * (ys - ys.mean())) / denom) * 60.0 if denom > 1e-6 else 0.0
                drift_map[ck] = round(slope_per_min, 3)
            else:
                drift_map[ck] = None

        for u in clean_units:
            beh = conv_beh_map.get(u["conv_id"], {})
            u["pre_60s_foraging_train_active"] = beh.get("pre_60s_foraging_train_active", False)
            u["post_60s_foraging_train_active"] = beh.get("post_60s_foraging_train_active", False)
            u["pre_60s_buzz_count"] = beh.get("pre_60s_buzz_count", 0)
            u["post_60s_buzz_count"] = beh.get("post_60s_buzz_count", 0)
            u["d_tdoa_ms_per_min"] = drift_map.get((u["conv_id"], u["caller_label"]))

        for eu in echo_units:
            eu["canon_win_s"] = CANON_WIN_S
            eu["canon_t0_s"] = round(eu["start_s"] - CANON_PRE_S, 6)
            eu["canon_t1_s"] = round(eu["start_s"] - CANON_PRE_S + CANON_WIN_S, 6)
            eu["conv_id"] = conversations[0]["conv_id"] if conversations else ""
            eu["conv_mode"] = conversations[0]["conv_mode"] if conversations else "echo_vetoed"
            eu["caller_label"] = "Multipath Echo"
            eu["turn_index"] = -1
            eu["turn_role"] = "echo"

        return {
            "units": clean_units,
            "echo_units": echo_units,
            "conversations": conversations,
            "veto_summary": dict(veto_reasons),
            "dur_s": dur_s,
        }


def _resolve_local_raw_path(subdir: str, orig_path: str) -> Path:
    name = Path(orig_path).name
    p1 = ODH / "raw" / subdir / name
    if p1.exists():
        return p1
    if subdir == "s07":
        p2 = ODH / "raw" / "ext" / f"s07_{name}"
        if p2.exists():
            return p2
    return p1


def _dedup_gt_codas(codas: list[list[float]]) -> list[np.ndarray]:
    cleaned: list[np.ndarray] = []
    for ct in sorted(codas, key=lambda z: z[0] if z else 0.0):
        t = np.asarray(sorted(float(v) for v in ct), dtype=np.float64)
        if len(t) < 3:
            continue
        keep = [t[0]]
        for x in t[1:]:
            if x - keep[-1] >= 0.016:
                keep.append(x)
        t = np.asarray(keep, dtype=np.float64)
        if len(t) < 3:
            continue
        is_dup = False
        for prev in cleaned:
            if len(prev) == len(t) and abs(t[0] - prev[0]) <= 0.005 and np.max(np.abs(t - prev)) <= 0.005:
                is_dup = True
                break
        if not is_dup:
            cleaned.append(t)
    return cleaned


def evaluate_coda_predictions(gt_codas: list[np.ndarray], pred_units: list[dict], tol_s: float = 0.06) -> dict:
    preds = [u for u in pred_units if u["unit_kind"] == "coda_3plus"]
    used_p: set[int] = set()
    matched = 0
    exact_n_clicks = 0
    within1_n_clicks = 0
    ici_mae_ms_list: list[float] = []

    for gt in gt_codas:
        best_pi = -1
        best_shared = 0
        for pi, pu in enumerate(preds):
            if pi in used_p:
                continue
            pt = np.asarray(pu["click_times_s"], dtype=np.float64)
            if pt[-1] < gt[0] - tol_s or pt[0] > gt[-1] + tol_s:
                continue
            shared = sum(1 for gk in gt if np.min(np.abs(pt - gk)) <= 0.018)
            if shared >= max(2, int(math.ceil(0.5 * len(gt)))) and shared > best_shared:
                best_shared = shared
                best_pi = pi
        if best_pi >= 0:
            used_p.add(best_pi)
            matched += 1
            pu = preds[best_pi]
            if pu["n_clicks"] == len(gt):
                exact_n_clicks += 1
                g_gt = np.diff(gt) * 1000.0
                g_pr = np.asarray(pu["icis_ms"], dtype=np.float64)
                ici_mae_ms_list.append(float(np.mean(np.abs(g_gt - g_pr))))
            if abs(pu["n_clicks"] - len(gt)) <= 1:
                within1_n_clicks += 1

    unmarked_preds = len(preds) - len(used_p)
    recall = matched / max(len(gt_codas), 1)
    sheet_precision = matched / max(len(preds), 1)
    return {
        "gt_codas": len(gt_codas),
        "pred_coda_3plus": len(preds),
        "matched_gt": matched,
        "recall": round(recall, 4),
        "sheet_lower_bound_precision": round(sheet_precision, 4),
        "unmarked_candidates": unmarked_preds,
        "exact_click_count_rate": round(exact_n_clicks / max(matched, 1), 4),
        "within_1_click_count_rate": round(within1_n_clicks / max(matched, 1), 4),
        "median_ici_mae_ms": round(float(np.median(ici_mae_ms_list)), 3) if ici_mae_ms_list else None,
    }


def export_seed_units_and_conversations(seg: CodaSegmentatorV1) -> dict:
    """Export fine-grained social units + reconstructed full conversations across all local multi-ocean recordings."""
    seed_rows: list[dict] = []
    conv_rows: list[dict] = []

    # 1. Local Dominica S04 & Remote S62R continuous multi-whale dialogues (rich full conversations!)
    for subdir, src_tag in [("s04", "local_s04_dominica"), ("remote", "local_s62r_dominica")]:
        for fp in sorted((ODH / "raw" / subdir).glob("*.flac")):
            if subdir == "s04" and any(k in fp.name for k in ("_19.", "_21.", "_26.")):
                continue
            try:
                x, sr = sf.read(fp, dtype="float32")
            except Exception:
                continue
            out = seg.segment_waveform(x, sr, file_id=fp.name, source=src_tag, ocean="CARIBBEAN")
            conv_rows.extend(out["conversations"])
            for u in out["units"] + out["echo_units"]:
                u_row = dict(u)
                u_row["source_license"] = "local_eval_only"
                u_row["openwhale_public_eligible"] = False
                seed_rows.append(u_row)

    # 2. Public CC-BY-4.0 WhAM DSWP verified clips (resolved from raw/ext/s07_*.flac!)
    s07_json_p = ODH / "raw" / "s07.json"
    if s07_json_p.exists():
        s07_meta = json.loads(s07_json_p.read_text())
        for r in s07_meta[:260]:
            fp = _resolve_local_raw_path("s07", r["path"])
            if not fp.exists():
                continue
            try:
                x, sr = sf.read(fp, dtype="float32")
            except Exception:
                continue
            out = seg.segment_waveform(x, sr, file_id=fp.name, source="WhAM_DSWP_S07", ocean="CARIBBEAN")
            conv_rows.extend(out["conversations"])
            for u in out["units"] + out["echo_units"]:
                u_row = dict(u)
                u_row["source_license"] = "CC-BY-4.0"
                u_row["openwhale_public_eligible"] = True
                u_row["date"] = str(r.get("date") or "")
                seed_rows.append(u_row)

    # 3. Local NOAA DCLDE 2015 NE Pacific / California Pm recordings (`raw/sperm/*_Pm.flac`)
    for fp in sorted((ODH / "raw" / "sperm").glob("*_Pm.flac"))[:80]:
        try:
            x, sr = sf.read(fp, dtype="float32")
        except Exception:
            continue
        out = seg.segment_waveform(x, sr, file_id=fp.name, source="NOAA_DCLDE2015_HF", ocean="NE_PACIFIC_CA")
        conv_rows.extend(out["conversations"])
        for u in out["units"] + out["echo_units"]:
            u_row = dict(u)
            u_row["source_license"] = "US-Gov-Public-Domain"
            u_row["openwhale_public_eligible"] = True
            seed_rows.append(u_row)

    # 4. Watkins multi-ocean historical sperm whale recordings (`raw/watkins/*.flac`) & Norway (`raw/norway/*.flac`)
    for fp in sorted((ODH / "raw" / "watkins").glob("*.flac"))[:60]:
        try:
            x, sr = sf.read(fp, dtype="float32")
        except Exception:
            continue
        if sr < 16000:
            continue
        out = seg.segment_waveform(x, sr, file_id=fp.name, source="Watkins_MultiOcean", ocean="ATLANTIC_GOM")
        conv_rows.extend(out["conversations"])
        for u in out["units"] + out["echo_units"]:
            u_row = dict(u)
            u_row["source_license"] = "WHOI-Watkins-Public"
            u_row["openwhale_public_eligible"] = False
            seed_rows.append(u_row)

    for fp in sorted((ODH / "raw" / "norway").glob("*.flac")):
        try:
            x, sr = sf.read(fp, dtype="float32")
        except Exception:
            continue
        out = seg.segment_waveform(x, sr, file_id=fp.name, source="Norway_Arctic_S09", ocean="NORWAY_ARCTIC")
        conv_rows.extend(out["conversations"])
        for u in out["units"] + out["echo_units"]:
            u_row = dict(u)
            u_row["source_license"] = "CC-BY-4.0"
            u_row["openwhale_public_eligible"] = True
            seed_rows.append(u_row)

    seed_pq = CL_DIR / "seed_codaseg_units.parquet"
    conv_pq = CL_DIR / "seed_conversations.parquet"
    if seed_rows:
        tmp_u = CL_DIR / ".tmp_seed_codaseg_units.parquet"
        pd.DataFrame(seed_rows).to_parquet(tmp_u, index=False)
        tmp_u.replace(seed_pq)
    if conv_rows:
        tmp_c = CL_DIR / ".tmp_seed_conversations.parquet"
        pd.DataFrame(conv_rows).to_parquet(tmp_c, index=False)
        tmp_c.replace(conv_pq)

    conv_modes = dict(collections.Counter(c["conv_mode"] for c in conv_rows))
    seed_summary = {
        "total_rows": len(seed_rows),
        "clean_units": sum(1 for r in seed_rows if not r["is_coda_echo"]),
        "flagged_echo_units": sum(1 for r in seed_rows if r["is_coda_echo"]),
        "by_unit_kind": dict(collections.Counter(r["unit_kind"] for r in seed_rows if not r["is_coda_echo"])),
        "conversations_total": len(conv_rows),
        "conversations_by_mode": conv_modes,
        "public_eligible_units": sum(1 for r in seed_rows if r["openwhale_public_eligible"] and not r["is_coda_echo"]),
    }
    print("[Seed Exported -> Live Dashboard Ready]", json.dumps(seed_summary, indent=2), flush=True)
    return seed_summary


def run_validation_suite(seed_only: bool = False, skip_seed: bool = False) -> dict:
    t0 = time.time()
    with acquire_compute_device("codaseg_v1_validation") as compute_dev:
        seg = CodaSegmentatorV1(dev=compute_dev)
        print(f"[CodaSeg-v1] Loaded {DETECTOR_VERSION} on {seg.dev}", flush=True)

        if skip_seed and (CL_DIR / "seed_codaseg_units.parquet").exists():
            df_sd = pd.read_parquet(CL_DIR / "seed_codaseg_units.parquet")
            seed_summary = {
                "skipped_existing_seed": True,
                "total_rows": int(len(df_sd)),
                "clean_units": int((~df_sd["is_coda_echo"].fillna(False)).sum()),
            }
        else:
            # Export seed units + full conversations FIRST so Live Dashboard has immediate rich data!
            seed_summary = export_seed_units_and_conversations(seg)
        if seed_only:
            return {"seed_export_summary": seed_summary, "wall_s": round(time.time() - t0, 2)}

        # 1. Stratified Industrial / Navy Sonar / Ottawa / Synthetic Echosounder Gate (<= 2% window FPR)
        all_sonar_files = sorted((ODH / "raw" / "sanct").glob("*sonarpos*.flac"))
        # Stratified sample across all deployments (60 full 60-second files = 3,600 s = ~703 5.12s windows on CPU, or all 247 on MPS)
        step_sf = 1 if seg.dev.type == "mps" else max(1, len(all_sonar_files) // 60)
        sonar_files = all_sonar_files[::step_sf]
        sonar_total_dur_s = 0.0
        sonar_false_windows = 0
        sonar_false_units = 0
        for fp in sonar_files:
            x, sr = sf.read(fp, dtype="float32")
            res = seg.segment_waveform(x, sr, file_id=fp.stem, source="Navy_Sonar_Control")
            sonar_total_dur_s += res["dur_s"]
            sonar_false_units += len(res["units"])
            if res["units"]:
                # Count distinct 5.12 s windows containing any false unit
                win_hit = {int(u["start_s"] // 5.12) for u in res["units"]}
                sonar_false_windows += len(win_hit)

        ottawa_p = ODH / "raw" / "ottawa.flac"
        ottawa_false_units = 0
        ottawa_dur_s = 0.0
        if ottawa_p.exists():
            xo, sro = sf.read(ottawa_p, dtype="float32")
            xo = xo[: min(len(xo), int(180 * sro))]
            ro = seg.segment_waveform(xo, sro, file_id="ottawa", source="Ottawa_Control")
            ottawa_dur_s = ro["dur_s"]
            ottawa_false_units = len(ro["units"])

        rng = np.random.default_rng(2026)
        synth_fp = 0
        t_vec = np.arange(WIN_N, dtype=np.float32) / SR
        for i in range(20):
            w = rng.standard_normal(WIN_N).astype(np.float32) * 0.04
            if i < 10:
                for ct in np.arange(0.25, 5.0, 0.50):
                    w += np.exp(-0.5 * ((t_vec - ct) / 0.0018) ** 2) * np.sin(2 * np.pi * 12000 * t_vec) * 0.85
            else:
                for ct in np.arange(0.5, 4.8, 1.0):
                    w += ((t_vec >= ct) & (t_vec <= ct + 0.16)).astype(np.float32) * np.sin(2 * np.pi * 3500 * t_vec) * 0.9
            rs = seg.segment_waveform(w, SR, file_id=f"synth_{i}", source="Synth_Industrial")
            synth_fp += len(rs["units"])

        sonar_5s_windows = max(1, int(round((sonar_total_dur_s + ottawa_dur_s) / 5.12)))
        industrial_fpr = (sonar_false_windows + ottawa_false_units) / sonar_5s_windows
        industrial_gate = {
            "sonar_files_tested": len(sonar_files),
            "sonar_plus_ottawa_dur_s": round(sonar_total_dur_s + ottawa_dur_s, 1),
            "equivalent_5s_windows": sonar_5s_windows,
            "real_sonar_false_windows": sonar_false_windows,
            "real_sonar_false_units": sonar_false_units,
            "ottawa_false_units": ottawa_false_units,
            "real_industrial_window_fpr": round(industrial_fpr, 5),
            "synth_20win_false_units": synth_fp,
            "gate_pass": (industrial_fpr <= 0.02 and synth_fp == 0),
        }
        print("[1. Industrial Gate]", json.dumps(industrial_gate, indent=2), flush=True)
        assert industrial_gate["gate_pass"], f"Industrial control gate failed: {industrial_gate}"

        # 2. Held-Out S07 Verified Single-Coda & Quiet-Edge Benchmark (Strictly Held-Out Test Split in items.pkl!)
        import pickle as _pickle
        items_p = ODH / "items.pkl"
        items_s07_map: dict[str, dict] = {}
        if items_p.exists():
            for it in _pickle.loads(items_p.read_bytes()):
                if it.get("set") == "codas, single clips 2005-15" and it.get("path"):
                    items_s07_map[Path(it["path"]).name] = it

        s07_meta = json.loads((ODH / "raw" / "s07.json").read_text())
        s07_heldout = []
        for r in s07_meta:
            fp = _resolve_local_raw_path("s07", r["path"])
            if not fp.exists() or r.get("extra", 99) > 2:
                continue
            it_m = items_s07_map.get(fp.name)
            if it_m is not None:
                if it_m["split"][0] != "test":
                    continue
            elif str(r.get("date", "")) <= "2005-02-03":
                continue
            s07_heldout.append((r, fp, it_m))
            if len(s07_heldout) >= 120:
                break

        s07_gt_all, s07_pred_all = [], []
        quiet_edges_tested, quiet_edge_false_alarms = 0, 0
        clean_clips_for_planting: list[tuple[np.ndarray, int, np.ndarray]] = []

        for r, fp, it_m in s07_heldout:
            x, sr = sf.read(fp, dtype="float32")
            out = seg.segment_waveform(x, sr, file_id=f"s07_{r['id']}", source="S07_heldout")
            if it_m is not None and it_m.get("marks", {}).get("click"):
                gt_arr = np.asarray(sorted(float(a) for a, _b in it_m["marks"]["click"]), dtype=np.float64)
                quiet_spans = list(it_m.get("neg", {}).get("coda", []))
            else:
                gt_arr = np.asarray(r["clicks"], dtype=np.float64)
                quiet_spans = list(r.get("quiet", []))
            base_off = len(s07_gt_all) * 20.0
            s07_gt_all.append(gt_arr + base_off)
            for u in out["units"]:
                u_shift = dict(u)
                u_shift["click_times_s"] = [t + base_off for t in u["click_times_s"]]
                s07_pred_all.append(u_shift)
            for qa, qb in quiet_spans:
                if qb - qa >= 0.35:
                    quiet_edges_tested += 1
                    has_fp = any(
                        u["unit_kind"] == "coda_3plus"
                        and any(qa + 0.04 <= ct <= qb - 0.04 for ct in u["click_times_s"])
                        for u in out["units"]
                    )
                    if has_fp:
                        quiet_edge_false_alarms += 1
            if r.get("extra", 99) <= 1 and 4 <= len(gt_arr) <= 9 and (gt_arr[-1] - gt_arr[0]) <= 1.25:
                clean_clips_for_planting.append((x, sr, gt_arr))

        s07_eval = evaluate_coda_predictions(s07_gt_all, s07_pred_all)
        s07_eval["heldout_clips_evaluated"] = len(s07_heldout)
        s07_eval["quiet_edges_tested"] = quiet_edges_tested
        s07_eval["quiet_edge_false_alarms"] = quiet_edge_false_alarms
        s07_eval["quiet_edge_specificity"] = round(
            1.0 - quiet_edge_false_alarms / max(quiet_edges_tested, 1), 4
        )
        print("[2. Held-Out S07 Clean & Quiet-Edge Eval]", json.dumps(s07_eval, indent=2), flush=True)

        # 3. Held-Out S04 Multi-Whale Continuous Dialogue Fold (Held-Out Date 2018-05-23 `sw143a_*`)
        s04_meta = json.loads((ODH / "raw" / "s04.json").read_text())
        s04_heldout = [r for r in s04_meta if "sw143a" in r["id"]]
        s04_gt_pooled, s04_pred_pooled = [], []
        s04_unit_kinds = collections.Counter()
        s04_conv_modes = collections.Counter()
        s04_echoes_suppressed = 0
        for idx_r, r in enumerate(s04_heldout):
            fp = _resolve_local_raw_path("s04", r["path"])
            if not fp.exists():
                continue
            x, sr = sf.read(fp, dtype="float32")
            out = seg.segment_waveform(x, sr, file_id=r["id"], source="S04_heldout_2018_05_23")
            s04_echoes_suppressed += len(out["echo_units"]) + out["veto_summary"].get("suppressed_click_echoes", 0)
            for c in out["conversations"]:
                s04_conv_modes[c["conv_mode"]] += 1
            for u in out["units"]:
                s04_unit_kinds[u["unit_kind"]] += 1
            off = idx_r * 1000.0
            for gt in _dedup_gt_codas(r["codas"]):
                s04_gt_pooled.append(gt + off)
            for u in out["units"]:
                u_s = dict(u)
                u_s["click_times_s"] = [t + off for t in u["click_times_s"]]
                s04_pred_pooled.append(u_s)

        s04_eval = evaluate_coda_predictions(s04_gt_pooled, s04_pred_pooled)
        s04_eval["heldout_files"] = len(s04_heldout)
        s04_eval["segmented_unit_kinds"] = dict(s04_unit_kinds)
        s04_eval["conversation_modes"] = dict(s04_conv_modes)
        s04_eval["multipath_echoes_suppressed"] = s04_echoes_suppressed
        print("[3. Held-Out S04 2018-05-23 Dialogue Eval]", json.dumps(s04_eval, indent=2), flush=True)

        # 4. Planted Multipath Echo Suppression Test
        n_echo_trials = min(25, len(clean_clips_for_planting))
        surf_echo_clean, coda_double_clean = 0, 0
        for ti in range(n_echo_trials):
            x_base, sr_b, gt_b = clean_clips_for_planting[ti]
            lag_surf = int(round(0.0135 * sr_b))
            x_surf = x_base.copy()
            x_surf[lag_surf:] += 0.53 * x_base[:-lag_surf]
            out_s = seg.segment_waveform(x_surf, sr_b, file_id=f"echo_surf_{ti}", include_1click_2click=False)
            c3 = [u for u in out_s["units"] if u["unit_kind"] == "coda_3plus"]
            if len(c3) == 1 and abs(c3[0]["n_clicks"] - len(gt_b)) <= 1:
                surf_echo_clean += 1

            coda_span_s = float(gt_b[-1] - gt_b[0])
            lag_dbl_s = min(1.45, max(0.55, coda_span_s + 0.14))
            lag_dbl = int(round(lag_dbl_s * sr_b))
            pad_len = len(x_base) + lag_dbl + int(round(0.25 * sr_b))
            x_dbl = np.zeros(pad_len, dtype=np.float32)
            x_dbl[: len(x_base)] += x_base
            # Extract tight coda slice around [gt_b[0]-0.05, gt_b[-1]+0.08] so seafloor echo doesn't double background noise
            ca = max(0, int(round((gt_b[0] - 0.05) * sr_b)))
            cb = min(len(x_base), int(round((gt_b[-1] + 0.08) * sr_b)))
            x_dbl[ca + lag_dbl : cb + lag_dbl] += 0.48 * x_base[ca:cb]
            out_d = seg.segment_waveform(x_dbl, sr_b, file_id=f"echo_dbl_{ti}", include_1click_2click=False)
            c3_d = [u for u in out_d["units"] if u["unit_kind"] == "coda_3plus"]
            if len(c3_d) == 1 and len(out_d["echo_units"]) >= 1:
                coda_double_clean += 1

        echo_bench = {
            "trials": n_echo_trials,
            "surface_13ms_echo_clean_recovery_rate": round(surf_echo_clean / max(n_echo_trials, 1), 4),
            "seafloor_double_coda_veto_rate": round(coda_double_clean / max(n_echo_trials, 1), 4),
        }
        print("[4. Planted Multipath Echo Benchmark]", json.dumps(echo_bench, indent=2), flush=True)

        # 5. Planted 2-Whale Stereo/Array Overlap & Dyadic Conversation De-Interleaving Benchmark
        n_ov_trials = min(20, len(clean_clips_for_planting) // 2)
        both_recovered = 0
        dyadic_identified = 0
        for ti in range(n_ov_trials):
            xa, sra, gta = clean_clips_for_planting[2 * ti]
            xb, srb, gtb = clean_clips_for_planting[2 * ti + 1]
            if sra != srb:
                continue
            # Extract tight coda B snippet and plant it overlapping coda A at `gta[0] + 0.18 s` from opposite stereo TDOA!
            cb0 = max(0, int(round((gtb[0] - 0.04) * srb)))
            cb1 = min(len(xb), int(round((gtb[-1] + 0.08) * srb)))
            snip_b = xb[cb0:cb1]
            target_b0_s = float(gta[0] + 0.18)
            ins_b = max(4, int(round((target_b0_s - (gtb[0] - cb0 / float(srb))) * sra)))
            L = max(len(xa), ins_b + len(snip_b)) + int(0.3 * sra)
            stereo = np.zeros((L, 2), dtype=np.float32)
            da = int(round(0.0012 * sra))
            db = int(round(0.0014 * sra))
            stereo[: len(xa), 0] += xa
            stereo[da : da + len(xa), 1] += xa
            stereo[ins_b : ins_b + len(snip_b), 0] += 0.62 * snip_b
            stereo[max(0, ins_b - db) : max(0, ins_b - db) + len(snip_b), 1] += 0.62 * snip_b

            gtb_planted = gtb - gtb[0] + target_b0_s
            out_ov = seg.segment_waveform(stereo, sra, file_id=f"overlap_{ti}", include_1click_2click=False)
            ev_ov = evaluate_coda_predictions([gta, gtb_planted], out_ov["units"])
            if ev_ov["matched_gt"] == 2:
                both_recovered += 1
            if out_ov["conversations"] and out_ov["conversations"][0]["n_callers"] >= 2:
                dyadic_identified += 1

        overlap_bench = {
            "trials": n_ov_trials,
            "two_whale_simultaneous_overlap_both_recovered_rate": round(both_recovered / max(n_ov_trials, 1), 4),
            "dyadic_dialogue_2caller_attribution_rate": round(dyadic_identified / max(n_ov_trials, 1), 4),
        }
        print("[5. Planted 2-Whale Overlap & Dialogue Benchmark]", json.dumps(overlap_bench, indent=2), flush=True)

    report = {
        "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "detector_version": DETECTOR_VERSION,
        "wall_s": round(time.time() - t0, 2),
        "industrial_control_gate": industrial_gate,
        "heldout_s07_clean_and_quiet_edges": s07_eval,
        "heldout_s04_2018_05_23_dialogues": s04_eval,
        "planted_multipath_echo_benchmark": echo_bench,
        "planted_2whale_overlap_benchmark": overlap_bench,
        "seed_export_summary": seed_summary,
    }
    out_p = CL_DIR / "codaseg_v1_eval.json"
    out_p.write_text(json.dumps(report, indent=2))
    print(f"=== CodaSeg-v1 Validation Saved -> {out_p} ({report['wall_s']}s) ===", flush=True)
    return report


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-only", action="store_true", help="Export seed units & conversations immediately")
    ap.add_argument("--skip-seed", action="store_true", help="Skip re-exporting existing seed_codaseg_units.parquet")
    args = ap.parse_args()
    run_validation_suite(seed_only=args.seed_only, skip_seed=args.skip_seed)
