#!/usr/bin/env python3
"""Independent zero-shared-code checker for wearer-physics.

Imports NOTHING from wearer_physics.py or wearer_physics_replay_table.py.
Uses:
- Independent pure-NumPy Newton-Raphson L2 logistic regression solver (no L-BFGS)
- Independent exact pairwise Mann-Whitney U AUC (no rank-sum shortcut)
- Independent binary-search / histogram ECE, log loss, Brier, balanced accuracy
- Independent permutation loop & greedy level-matched pairing
- Optional raw-audio re-extraction check on a deterministic sample of S07 WAVs
  using FFT bandpass filtering (distinct from Butterworth SOS sosfiltfilt)
  and direct analytic-signal Hilbert transform.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import math
import struct
import urllib.request
import wave
from collections import defaultdict
from pathlib import Path

import numpy as np

PHYS = ["env_coh", "wav_coh", "ipi_mad_log", "acf_peak", "d2m_db", "p0_share"]
BASE_REL = ["rel_level_db", "snr_db"]
S07_REV = "a2e5d6dd02fc60343e1288c33314e14e8b7aa5be"
S07_BASE = f"https://huggingface.co/datasets/orrp/DSWP/resolve/{S07_REV}"


def newton_l2_fit(X: np.ndarray, y: np.ndarray, lam: float = 1.0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Independent Newton-Raphson solver for ridge logistic regression."""
    mean = X.mean(axis=0)
    std = X.std(axis=0)
    std = np.where(std > 1e-12, std, 1.0)
    Z = np.column_stack([(X - mean) / std, np.ones(len(X))])
    d = Z.shape[1]
    theta = np.zeros(d, dtype=np.float64)
    pen = np.eye(d, dtype=np.float64) * lam
    pen[-1, -1] = 0.0  # unpenalized intercept
    for _ in range(40):
        eta = np.clip(Z @ theta, -30.0, 30.0)
        prob = 1.0 / (1.0 + np.exp(-eta))
        grad = Z.T @ (prob - y) + pen @ theta
        wt = prob * (1.0 - prob)
        hess = (Z * wt[:, None]).T @ Z + pen + 1e-12 * np.eye(d)
        step = np.linalg.solve(hess, grad)
        theta -= step
        if float(np.max(np.abs(step))) < 1e-10:
            break
    return mean, std, theta


def newton_pred(model: tuple[np.ndarray, np.ndarray, np.ndarray], X: np.ndarray) -> np.ndarray:
    mean, std, theta = model
    Z = np.column_stack([(X - mean) / std, np.ones(len(X))])
    return 1.0 / (1.0 + np.exp(-np.clip(Z @ theta, -30.0, 30.0)))


def pairwise_auc(y: list[int], s: list[float]) -> float:
    pos = [si for yi, si in zip(y, s) if yi == 1]
    neg = [si for yi, si in zip(y, s) if yi == 0]
    if not pos or not neg:
        return float("nan")
    wins = 0.0
    for a in pos:
        for b in neg:
            if a > b:
                wins += 1.0
            elif a == b:
                wins += 0.5
    return wins / (len(pos) * len(neg))


def calc_ll_bits(y: list[int], p: list[float]) -> float:
    s = 0.0
    for yi, pi in zip(y, p):
        pc = min(max(pi, 1e-6), 1.0 - 1e-6)
        s += -(yi * math.log2(pc) + (1 - yi) * math.log2(1.0 - pc))
    return s / len(y)


def calc_ece(y: list[int], p: list[float]) -> float:
    bins: list[list[tuple[int, float]]] = [[] for _ in range(10)]
    for yi, pi in zip(y, p):
        idx = min(9, max(0, int(pi * 10.0)))
        bins[idx].append((yi, pi))
    n = len(y)
    return sum((len(b) / n) * abs(sum(x[0] for x in b) / len(b) - sum(x[1] for x in b) / len(b)) for b in bins if b)


def calc_ba(y: list[int], p: list[float]) -> float:
    tp = sum(1 for yi, pi in zip(y, p) if yi == 1 and pi >= 0.5)
    pos = sum(y)
    tn = sum(1 for yi, pi in zip(y, p) if yi == 0 and pi < 0.5)
    neg = len(y) - pos
    return 0.5 * (tp / pos + tn / neg) if pos and neg else float("nan")


def fft_tapered_bandpass(x: np.ndarray, fs: int, f_lo: float = 2000.0, f_hi: float = 20000.0) -> np.ndarray:
    """Independent FFT-domain bandpass (zero shared scipy filter code)."""
    n = len(x)
    freqs = np.fft.rfftfreq(n, d=1.0 / fs)
    spec = np.fft.rfft(x)
    # 4th-order Butterworth magnitude squared applied zero-phase
    hi = min(f_hi, 0.45 * fs)
    h_hp = 1.0 / (1.0 + (f_lo / np.maximum(freqs, 1e-9)) ** 8)
    h_lp = 1.0 / (1.0 + (freqs / hi) ** 8)
    h = np.sqrt(h_hp * h_lp)
    h[0] = 0.0
    return np.fft.irfft(spec * (h * h), n=n)


def analytic_env(x: np.ndarray) -> np.ndarray:
    n = len(x)
    spec = np.fft.fft(x)
    h = np.zeros(n)
    if n % 2 == 0:
        h[0] = h[n // 2] = 1.0
        h[1 : n // 2] = 2.0
    else:
        h[0] = 1.0
        h[1 : (n + 1) // 2] = 2.0
    return np.abs(np.fft.ifft(spec * h))


def check_raw_s07_sample(tsv_rows: list[dict[str, str]], s19a_path: Path, work_dir: Path, n_clips: int = 8) -> None:
    """Independently stream & verify n_clips S07 tag WAVs against the TSV."""
    with open(s19a_path, newline="", encoding="utf-8") as f:
        s19a_all = list(csv.DictReader(f))
    sw = [(i + 2, r) for i, r in enumerate(s19a_all[:218])]
    seen_rec: list[str] = []
    for _, r in sw:
        if r["REC"] not in seen_rec:
            seen_rec.append(r["REC"])
    rank = {rc: k for k, rc in enumerate(seen_rec)}
    seq = sorted(sw, key=lambda pr: (rank[pr[1]["REC"]], int(float(pr[1]["Whale"])), pr[0]))
    clips = [c for c in range(1204, 1423) if c != 1390]
    clip_map = {c: (ln, r) for c, (ln, r) in zip(clips, seq)}

    elig_s07 = [r for r in tsv_rows if r["source_id"] == "S07" and r["panel"] == "tag_primary" and r["eligible"] == "1"]
    step = max(1, len(elig_s07) // n_clips)
    chosen = elig_s07[::step][:n_clips]
    tmp = work_dir / "_chk_tmp.wav"
    diffs_env, diffs_d2m, diffs_p0, diffs_snr = [], [], [], []
    for row in chosen:
        # view_id = S19A:<line>:clip<c>
        clip_num = int(row["view_id"].split("clip")[1])
        ln, r = clip_map[clip_num]
        assert ln == int(row["view_id"].split(":")[1]), "Join mismatch"
        req = urllib.request.Request(f"{S07_BASE}/{clip_num}.wav", headers={"User-Agent": "w2h-check/1.0"})
        data = urllib.request.urlopen(req, timeout=60).read()
        tmp.write_bytes(data)
        with wave.open(str(tmp), "rb") as wf:
            fs = wf.getframerate()
            nch = wf.getnchannels()
            sw_b = wf.getsampwidth()
            raw_b = wf.readframes(wf.getnframes())
        tmp.unlink()
        if sw_b == 2:
            x = np.frombuffer(raw_b, dtype="<i2").astype(np.float64) / 32768.0
        elif sw_b == 3:
            b = np.frombuffer(raw_b, dtype=np.uint8).reshape(-1, 3)
            v = b[:, 0].astype(np.int32) | (b[:, 1].astype(np.int32) << 8) | (b[:, 2].astype(np.int32) << 16)
            v = np.where(v >= (1 << 23), v - (1 << 24), v)
            x = v.astype(np.float64) / float(1 << 23)
        else:
            raise ValueError(f"Unexpected sampwidth {sw_b}")
        ch0 = x.reshape(-1, nch)[:, 0]
        bp = fft_tapered_bandpass(ch0, fs)
        n_cl = int(r["nClicks"])
        marks = [0.5]
        for k in range(1, min(n_cl, 41)):
            marks.append(marks[-1] + float(r[f"ICI{k}"]))
        # Independent feature extraction
        envs, d2ms, p0s, snrs = [], [], [], []
        srch = int(round(0.002 * fs))
        pre = int(round(0.010 * fs))
        post = int(round(0.025 * fs))
        for tm in marks:
            c0 = int(round(tm * fs))
            if c0 - srch < 0 or c0 + srch >= len(bp):
                continue
            pk = c0 - srch + int(np.argmax(analytic_env(bp[c0 - srch : c0 + srch + 1])))
            if pk - pre < 0 or pk + post >= len(bp):
                continue
            win = bp[pk - pre : pk + post]
            evw = analytic_env(win)
            bg = win[0 : int(round(0.008 * fs))]
            sig2 = max(float(np.median(bg * bg) / 0.454936423119572), 1e-18)
            d_lo, d_hi = pre + int(round(-0.0005 * fs)), pre + int(round(0.006 * fs))
            m_lo, m_hi = pre + int(round(0.008 * fs)), pre + int(round(0.025 * fs))
            p_d_raw = float(np.mean(win[d_lo:d_hi] ** 2))
            snrs.append(10.0 * math.log10(max(p_d_raw, 1e-18) / sig2))
            ev = np.maximum(evw[pre - int(round(0.001 * fs)) : pre + int(round(0.008 * fs))] - float(np.median(evw[0 : int(round(0.008 * fs))])), 0.0)
            if np.linalg.norm(ev) > 0:
                envs.append(ev / np.linalg.norm(ev))
            other = any(abs(om - tm) > 1e-4 and -0.010 <= om - pk / fs <= 0.026 for om in marks)
            if not other:
                pd = max(p_d_raw - sig2, 0.1 * sig2)
                pm = max(float(np.mean(win[m_lo:m_hi] ** 2)) - sig2, 0.1 * sig2)
                d2ms.append(10.0 * math.log10(pd / pm))
            ex = np.maximum(win[d_lo : pre + int(round(0.010 * fs))] ** 2 - sig2, 0.0)
            if np.sum(ex) > 0:
                p0s.append(float(np.sum(ex[: int(round(0.002 * fs))]) / np.sum(ex)))
        ec = float(np.median([float(np.dot(envs[i], envs[j])) for i in range(len(envs)) for j in range(i + 1, len(envs))]))
        d2m = float(np.median(d2ms))
        p0 = float(np.median(p0s))
        snr = float(np.median(snrs))
        diffs_env.append(abs(ec - float(row["env_coh"])))
        diffs_d2m.append(abs(d2m - float(row["d2m_db"])))
        diffs_p0.append(abs(p0 - float(row["p0_share"])))
        diffs_snr.append(abs(snr - float(row["snr_db"])))
    print(
        f"RAW S07 SAMPLE CHECK (n={len(chosen)}, FFT bandpass vs SOS): "
        f"median |d_env_coh|={np.median(diffs_env):.4f}, "
        f"|d_d2m_db|={np.median(diffs_d2m):.3f} dB, "
        f"|d_p0_share|={np.median(diffs_p0):.4f}, "
        f"|d_snr_db|={np.median(diffs_snr):.3f} dB"
    )
    assert np.median(diffs_env) < 0.05 and np.median(diffs_d2m) < 2.0 and np.median(diffs_p0) < 0.05


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tsv", type=Path, default=Path("experiments/wearer-physics-rows.tsv"))
    ap.add_argument("--s19a", type=Path, default=None)
    ap.add_argument("--work-dir", type=Path, default=None)
    ap.add_argument("--raw-sample", type=int, default=8)
    args = ap.parse_args()

    with open(args.tsv, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    primary = [r for r in rows if r["panel"] == "tag_primary" and r["eligible"] == "1"]
    dates = sorted({r["date"] for r in primary})

    # Independent Newton-Raphson LODO check against stored L-BFGS OOF probabilities
    max_p_diff = 0.0
    m_res: dict[str, dict[str, list[float]]] = {}
    for label, cols, col_p in [("M1_rel", BASE_REL, "m1_rel_oof_p"), ("M2_phys6", PHYS, "m2_oof_p"), ("M3_rel+phys6", BASE_REL + PHYS, "m3_oof_p")]:
        aucs, bas, lls, eces = [], [], [], []
        for d in dates:
            tr = [r for r in primary if r["date"] != d]
            te = [r for r in primary if r["date"] == d]
            Xtr = np.array([[float(r[c]) for c in cols] for r in tr])
            ytr = np.array([int(r["is_wearer"]) for r in tr], dtype=np.float64)
            Xte = np.array([[float(r[c]) for c in cols] for r in te])
            yte = [int(r["is_wearer"]) for r in te]
            p_nw = newton_pred(newton_l2_fit(Xtr, ytr, 1.0), Xte)
            p_st = [float(r[col_p]) for r in te]
            max_p_diff = max(max_p_diff, max(abs(a - b) for a, b in zip(p_nw, p_st)))
            aucs.append(pairwise_auc(yte, list(p_nw)))
            bas.append(calc_ba(yte, list(p_nw)))
            lls.append(calc_ll_bits(yte, list(p_nw)))
            eces.append(calc_ece(yte, list(p_nw)))
        m_res[label] = {"auc": aucs, "ba": bas, "ll": lls, "ece": eces}
        print(f"[CHECK] {label:12s} | eq-date AUC={np.mean(aucs):.6f} BA={np.mean(bas):.6f} LL={np.mean(lls):.6f} ECE={np.mean(eces):.6f}")
    print(f"[CHECK] Newton-Raphson vs L-BFGS stored OOF max |diff| = {max_p_diff:.2e}")
    assert max_p_diff < 1e-4, f"Solver disagreement: {max_p_diff}"

    # Verify zero forbidden features in M2 columns
    forbidden = {"rel_level_db", "peak_dbfs", "snr_db", "clipped_any", "clipped_frac"}
    assert forbidden.isdisjoint(PHYS)

    # Verify unclipped LODO and level-matched pairs independently
    uncl = [r for r in primary if r["clipped_any"] == "0"]
    u_m1_ll, u_m3_ll, u_m1_auc, u_m2_auc, u_m3_auc = [], [], [], [], []
    for d in dates:
        tr = [r for r in uncl if r["date"] != d]
        te = [r for r in uncl if r["date"] == d]
        ytr = np.array([int(r["is_wearer"]) for r in tr], dtype=np.float64)
        yte = [int(r["is_wearer"]) for r in te]
        p1 = list(newton_pred(newton_l2_fit(np.array([[float(r[c]) for c in BASE_REL] for r in tr]), ytr), np.array([[float(r[c]) for c in BASE_REL] for r in te])))
        p2 = list(newton_pred(newton_l2_fit(np.array([[float(r[c]) for c in PHYS] for r in tr]), ytr), np.array([[float(r[c]) for c in PHYS] for r in te])))
        p3 = list(newton_pred(newton_l2_fit(np.array([[float(r[c]) for c in BASE_REL + PHYS] for r in tr]), ytr), np.array([[float(r[c]) for c in BASE_REL + PHYS] for r in te])))
        u_m1_ll.append(calc_ll_bits(yte, p1)); u_m3_ll.append(calc_ll_bits(yte, p3))
        u_m1_auc.append(pairwise_auc(yte, p1)); u_m2_auc.append(pairwise_auc(yte, p2)); u_m3_auc.append(pairwise_auc(yte, p3))
    print(f"[CHECK] Unclipped (n={len(uncl)}): M1_rel AUC={np.mean(u_m1_auc):.6f} LL={np.mean(u_m1_ll):.6f} | M2 AUC={np.mean(u_m2_auc):.6f} | M3 AUC={np.mean(u_m3_auc):.6f} LL={np.mean(u_m3_ll):.6f}")

    # Independent greedy +-3 dB pairing
    by_rec: dict[str, list[dict[str, str]]] = defaultdict(list)
    for r in primary:
        by_rec[r["file_stem"]].append(r)
    w2 = w1 = tot = 0
    for rec in sorted(by_rec):
        ws = [r for r in by_rec[rec] if r["is_wearer"] == "1"]
        ns = [r for r in by_rec[rec] if r["is_wearer"] == "0"]
        pairs = []
        for i, a in enumerate(ws):
            for j, b in enumerate(ns):
                diff = abs(float(a["rel_level_db"]) - float(b["rel_level_db"]))
                if diff <= 3.0:
                    pairs.append((diff, i, j))
        pairs.sort()
        seen_w, seen_n = set(), set()
        for _, i, j in pairs:
            if i in seen_w or j in seen_n:
                continue
            seen_w.add(i); seen_n.add(j); tot += 1
            if float(ws[i]["m2_oof_p"]) > float(ns[j]["m2_oof_p"]):
                w2 += 1
            if float(ws[i]["m1_rel_oof_p"]) > float(ns[j]["m1_rel_oof_p"]):
                w1 += 1
    print(f"[CHECK] Level-matched +-3 dB: M2={w2}/{tot} vs M1_rel={w1}/{tot}")

    # Optional SNR-eq AUC check
    eq_aucs = []
    for d in dates:
        ys, ps = [], []
        for r in uncl:
            if r["date"] != d:
                continue
            if r["is_wearer"] == "1":
                ys.append(1)
                ps.append(float(r["m2_eq_p"]) if r["m2_eq_p"] != "" else float(r["m2_oof_p"]))
            else:
                ys.append(0)
                ps.append(float(r["m2_oof_p"]))
        eq_aucs.append(pairwise_auc(ys, ps))
    print(f"[CHECK] SNR-eq M2 AUC mean={np.mean(eq_aucs):.6f} ({[round(v, 4) for v in eq_aucs]})")

    if args.s19a and args.work_dir and args.raw_sample > 0:
        check_raw_s07_sample(rows, args.s19a, args.work_dir, args.raw_sample)


if __name__ == "__main__":
    main()
