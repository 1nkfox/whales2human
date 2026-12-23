#!/usr/bin/env python3
"""Locality-Sensitive 2,048-Bit Click-Combination & Multi-Coda Phrase Fingerprinter.

Shared across Phase 1 (curated multi-ocean tables + 7-sea DTAG clicks) and Phase 4
(>1,000,000 OpenWhale segmented social units).

Mathematical design:
  - Output format: N x 32 little-endian uint64 words (256 bytes = 2,048 bits per item),
    directly compatible with `coda-language/fastscan_coda`.
  - 64 disjoint 32-bit blocks (64 * 32 = 2,048 bits). In each block b in [0..63],
    a deterministic random projection u_b ~ N(0, (1/df) * I_D) projects the feature
    vector v in R^D onto (u_b . v) / scale + phase_b, quantizes mod 32, and lights
    3 cyclic-adjacent bits {q, (q+1)%32, (q+2)%32}.
  - Exact properties:
      1. Every valid print has EXACTLY 64 * 3 = 192 active bits.
      2. Unrelated items or different structural signatures `(gram_kind, n_clicks)`
         have independent uniform phases across all 64 blocks:
         E[shared_bits] = 64 * (9 / 32) = 18.0 bits (SD = 3.58 bits).
      3. Items with the same `(gram_kind, n_clicks)` have expected shared bits:
         E[shared_bits(v, v')] = 64 * E[max(0, 3 - (RMSE(v, v') / scale) * |Z|)],
         which is strictly dimension-invariant across 2-click pairs, 3..15-click codas,
         sub-coda k-grams, 1-skip combinations, and multi-coda phrases.

Views:
  - FP_ABS:    Absolute log-ICI vector `ln(gap_s)` (preserves absolute tempo; works for
               2-click pairs m=1 as well as m>=2 codas and sub-grams).
  - FP_RUBATO: Tempo-invariant mean-centered log-ICI `ln(gap_i) - mean(ln(gap))`
               (removes clan/individual speed accent T-1709; works for m>=2 gaps and
               multi-coda phrases normalized by mean within-coda ICI).
  - FP_PHONO:  Joint rhythm + spectral/IPI phonology (`FP_RUBATO` or `FP_ABS` concatenated
               with per-click or per-unit vowel/spectral/IPI features).
"""
from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Iterable

import numpy as np

W_WORDS = 32          # 32 x uint64 = 2048 bits
N_BLOCKS = 64         # 64 x 32-bit blocks = 2048 bits
BITS_PER_BLOCK = 32
ACTIVE_PER_BLOCK = 3  # 64 * 3 = 192 active bits per fingerprint

# Precompute 32 uint32 bitmasks for 3 cyclic-adjacent bits in a 32-bit block
_TRI_MASKS_U32 = np.array(
    [
        ((1 << q) | (1 << ((q + 1) & 31)) | (1 << ((q + 2) & 31))) & 0xFFFFFFFF
        for q in range(32)
    ],
    dtype=np.uint32,
)

_PROJ_CACHE: dict[tuple[str, str, int, int], tuple[np.ndarray, np.ndarray, np.ndarray]] = {}


def _get_projection_bank(
    view: str, gram_kind: str, struct_id: int, dim: int, eff_df: float
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Deterministic `(U, phase, offset_bins)` keyed by `(view, gram_kind, struct_id, dim)`."""
    key = (view, gram_kind, int(struct_id), int(dim))
    cached = _PROJ_CACHE.get(key)
    if cached is not None:
        return cached

    seed_bytes = hashlib.sha256(
        f"OpenWhale-CodaFP-v1|{view}|{gram_kind}|{struct_id}|{dim}".encode("utf-8")
    ).digest()
    seed_int = int.from_bytes(seed_bytes[:8], "little")
    rng = np.random.default_rng(seed_int)

    # Scale projection variance by 1 / eff_df so RMSE tolerance is invariant to click count
    U = rng.normal(0.0, 1.0 / np.sqrt(max(eff_df, 1.0)), size=(dim, N_BLOCKS)).astype(np.float32)
    phase = rng.uniform(0.0, 1.0, size=(1, N_BLOCKS)).astype(np.float32)
    offset = rng.integers(0, BITS_PER_BLOCK, size=(1, N_BLOCKS), dtype=np.int32)
    _PROJ_CACHE[key] = (U, phase, offset)
    return U, phase, offset


def encode_feature_matrix(
    X: np.ndarray,
    view: str,
    gram_kind: str,
    struct_id: int,
    scale: float = 0.065,
    eff_df: float | None = None,
) -> np.ndarray:
    """Encode `(N, D)` float32 feature matrix into `(N, 32)` uint64 fingerprints.

    `scale` is the characteristic per-coordinate log-ICI tolerance (default 0.065 ~ 6.5%,
    yielding ~150-170 shared bits for within-motif jitter <= 4-5% and ~18 bits for unrelated).
    """
    X = np.asarray(X, dtype=np.float32)
    if X.ndim == 1:
        X = X[:, None]
    n, d = X.shape
    if n == 0:
        return np.zeros((0, W_WORDS), dtype=np.uint64)

    df = float(eff_df) if eff_df is not None else float(max(d, 1))
    U, phase, offset = _get_projection_bank(view, gram_kind, struct_id, d, df)

    # Project: (N, D) @ (D, 64) -> (N, 64)
    Z = (X @ U) / np.float32(scale) + phase
    Q = (np.floor(Z).astype(np.int32) + offset) & 31  # (N, 64) in 0..31

    # Map each block index in 0..31 to its 3-adjacent-bit uint32 mask: (N, 64) uint32
    masks_u32 = _TRI_MASKS_U32[Q]  # (N, 64) uint32

    # Pack pairs of 32-bit blocks into 32 uint64 words: word w = low_u32 | (high_u32 << 32)
    lo = masks_u32[:, 0::2].astype(np.uint64)
    hi = masks_u32[:, 1::2].astype(np.uint64)
    words = lo | (hi << np.uint64(32))
    return np.ascontiguousarray(words, dtype="<u8")


def encode_grouped_records(
    records: list[dict],
    view: str = "FP_RUBATO",
    scale: float = 0.065,
) -> tuple[np.ndarray, list[int]]:
    """Encode a list of unit/combination dicts into `(M, 32)` uint64 prints + kept indices.

    Each record dict supports:
      - `gram_kind`: str ('WHOLE', 'SUB_CONTIG', 'SUB_SKIP1', 'PHRASE_2CODA', 'SINGLE_1CLICK')
      - `gaps_s`:    tuple/list of float ICIs in seconds (empty for SINGLE_1CLICK)
      - `inter_gap_s`: optional float gap between coda A end and coda B start (for PHRASE_2CODA)
      - `gaps_b_s`:  optional tuple/list of float ICIs for second coda (for PHRASE_2CODA)
      - `phono_vec`: optional tuple/list of standardized phonological features (vowel/spectral/IPI)
    """
    buckets: dict[tuple[str, int, int], list[tuple[int, np.ndarray]]] = {}

    for idx, rec in enumerate(records):
        gk = rec["gram_kind"]
        gaps = np.asarray(rec.get("gaps_s", ()), dtype=np.float32)

        if gk == "SINGLE_1CLICK":
            if view == "FP_RUBATO":
                continue  # 1-click units have no internal relative rhythm
            pv = np.asarray(rec.get("phono_vec", ()), dtype=np.float32)
            if pv.size == 0 or not np.all(np.isfinite(pv)):
                continue
            feat = pv
            struct_id = 1
            eff_df = float(pv.size)

        elif gk == "PHRASE_2CODA":
            gaps_b = np.asarray(rec.get("gaps_b_s", ()), dtype=np.float32)
            ig = float(rec.get("inter_gap_s", 0.0))
            if gaps.size < 1 or gaps_b.size < 1 or ig <= 0.0:
                continue
            if np.any(gaps <= 0) or np.any(gaps_b <= 0):
                continue
            la = np.log(gaps)
            lb = np.log(gaps_b)
            lig = np.float32(np.log(ig))
            if view == "FP_ABS":
                feat = np.concatenate([la, np.array([lig], dtype=np.float32), lb])
                eff_df = float(feat.size)
            else:
                # Tempo-invariant 2-coda phrase: center coda A + coda B jointly by mean within-coda log-ICI,
                # and express inter-coda pause relative to mean log-ICI (scaled by 0.35 so pause jitter
                # doesn't swamp internal coda rhythm).
                joint_mean = np.float32(0.5 * (la.mean() + lb.mean()))
                rel_ig = np.float32((lig - joint_mean) * 0.35)
                feat = np.concatenate([la - joint_mean, np.array([rel_ig], dtype=np.float32), lb - joint_mean])
                eff_df = float(max(la.size + lb.size - 1, 1))
                if view == "FP_PHONO":
                    pv = np.asarray(rec.get("phono_vec", ()), dtype=np.float32)
                    if pv.size > 0 and np.all(np.isfinite(pv)):
                        feat = np.concatenate([feat, pv * np.float32(0.05)])
            # Cap structural bucket discrimination cleanly by (len_a, len_b)
            struct_id = int(min(gaps.size, 30) * 64 + min(gaps_b.size, 30))

        else:
            # WHOLE, SUB_CONTIG, SUB_SKIP1
            m = gaps.size
            if m < 1 or np.any(gaps <= 0) or not np.all(np.isfinite(gaps)):
                continue
            lg = np.log(gaps)
            if view == "FP_ABS":
                feat = lg
                eff_df = float(m)
            elif view == "FP_RUBATO":
                if m < 2:
                    continue  # 2-click pair (1 gap) has 0 degrees of freedom after mean-centering
                feat = lg - lg.mean()
                eff_df = float(m - 1)
            elif view == "FP_PHONO":
                pv = np.asarray(rec.get("phono_vec", ()), dtype=np.float32)
                if pv.size == 0 or not np.all(np.isfinite(pv)):
                    continue
                base = (lg - lg.mean()) if m >= 2 else lg
                # Weight phonological features so 1 SD shift corresponds to ~1 scale unit
                feat = np.concatenate([base, pv * np.float32(0.045)])
                eff_df = float(max(m - 1, 1) + pv.size)
            else:
                raise ValueError(f"Unknown view: {view}")
            struct_id = int(m)

        bkey = ("WHOLE" if gk == "SUB_SKIP1" else gk, struct_id, int(feat.size))
        buckets.setdefault(bkey, []).append((idx, feat, eff_df))

    total_kept = sum(len(v) for v in buckets.values())
    if total_kept == 0:
        return np.zeros((0, W_WORDS), dtype="<u8"), []

    # Preserve original record relative order forkept items
    out_map: list[tuple[int, np.ndarray]] = []
    for (gk, sid, _dim), items in buckets.items():
        idxs = [it[0] for it in items]
        X = np.stack([it[1] for it in items], axis=0)
        eff_df = items[0][2]
        W_mat = encode_feature_matrix(X, view=view, gram_kind=gk, struct_id=sid, scale=scale, eff_df=eff_df)
        for row_i, orig_idx in enumerate(idxs):
            out_map.append((orig_idx, W_mat[row_i]))

    out_map.sort(key=lambda t: t[0])
    kept_indices = [t[0] for t in out_map]
    fp_mat = np.stack([t[1] for t in out_map], axis=0)
    return np.ascontiguousarray(fp_mat, dtype="<u8"), kept_indices


def extract_click_combinations(
    gaps_s: Iterable[float],
    max_whole_clicks: int = 28,
    sub_gram_clicks: tuple[int, ...] = (3, 4, 5),
    include_pairs: bool = True,
    include_skip1: bool = True,
    phono_vec: tuple[float, ...] = (),
) -> list[dict]:
    """Expand one segmented social unit (2..K clicks, i.e. 1..K-1 gaps) into:
      1. `WHOLE` unit (2-click pair up to `max_whole_clicks`)
      2. `SUB_CONTIG` contiguous k-click sub-codas (e.g., 3-click, 4-click, 5-click prefixes/infixes/suffixes)
      3. `SUB_SKIP1` 1-skip combinations (merging one interior click: g_i + g_{i+1},
         making fastscan invariant to a single missed click T-1762 / T-1805!).
    """
    g = tuple(float(x) for x in gaps_s if x > 0)
    m = len(g)
    if m == 0:
        return []
    n_clicks = m + 1
    combos: list[dict] = []

    # 1. Whole social unit (if 2-click pair and include_pairs, or 3..max_whole_clicks)
    if (n_clicks == 2 and include_pairs) or (3 <= n_clicks <= max_whole_clicks):
        rec = {"gram_kind": "WHOLE", "gaps_s": g, "n_clicks": n_clicks, "offset": 0}
        if phono_vec:
            rec["phono_vec"] = phono_vec
        combos.append(rec)

    # 2. Contiguous sub-coda combinations (sliding window of k clicks = k-1 gaps)
    # Only emit sub-grams strictly shorter than the whole coda so WHOLE isn't duplicated
    for k_clicks in sub_gram_clicks:
        k_gaps = k_clicks - 1
        if m > k_gaps:
            # Cap extreme long codas (e.g. 25 clicks) to first 4, middle 2, last 4 windows to prevent
            # one long buzz/coda from flooding a date's sub-gram counts
            starts = list(range(m - k_gaps + 1))
            if len(starts) > 8:
                starts = starts[:3] + [len(starts) // 2] + starts[-3:]
            for s in starts:
                combos.append({
                    "gram_kind": "SUB_CONTIG",
                    "gaps_s": g[s : s + k_gaps],
                    "n_clicks": k_clicks,
                    "offset": s,
                })

    # 3. 1-skip click combinations (drop 1 interior click -> merge g[j] + g[j+1])
    # Turns an (n)-click coda with 1 extra click into its underlying (n-1)-click skeleton!
    if include_skip1 and 4 <= n_clicks <= 10:
        for drop_idx in range(m - 1):
            merged = g[:drop_idx] + (g[drop_idx] + g[drop_idx + 1],) + g[drop_idx + 2 :]
            combos.append({
                "gram_kind": "SUB_SKIP1",
                "gaps_s": merged,
                "n_clicks": n_clicks - 1,
                "offset": drop_idx,
            })

    return combos


def write_fastscan_inputs(
    fp_mat: np.ndarray,
    oceans: np.ndarray,
    groups: np.ndarray,
    prefix_dir: Path,
    stem: str = "scan",
) -> tuple[Path, Path, Path]:
    """Write `<stem>.fp`, `<stem>.ocean.u16`, `<stem>.group.u32` for `fastscan_coda`."""
    prefix_dir.mkdir(parents=True, exist_ok=True)
    fp_path = prefix_dir / f"{stem}.fp"
    oc_path = prefix_dir / f"{stem}.ocean.u16"
    gr_path = prefix_dir / f"{stem}.group.u32"

    np.ascontiguousarray(fp_mat, dtype="<u8").tofile(fp_path)
    np.ascontiguousarray(oceans, dtype="<u2").tofile(oc_path)
    np.ascontiguousarray(groups, dtype="<u4").tofile(gr_path)
    return fp_path, oc_path, gr_path
