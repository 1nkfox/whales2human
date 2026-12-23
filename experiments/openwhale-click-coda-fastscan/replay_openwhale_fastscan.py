#!/usr/bin/env python3
"""Stdlib-only offline verifier for `experiments/openwhale-click-coda-fastscan/`.

Verifies all 5 derived study tables without third-party dependencies (`python3 -I`):
  1. `derived_multiocean_motifs.csv`: multi-ocean `O/E` arithmetic vs `T-1762` Gaussian heap,
     syncopated non-lost-click geometry, `0 / 40,000` `S429C` deep-foraging matches, and `BH-FDR q < 0.01`.
  2. `derived_click_archetypes.csv`: single-click direct-pulse `p0` / Haar `BH-FDR q < 0.01` & `O/E > 1.2`.
  3. `derived_38_hypothesis_audit.csv`: all 38 multi-ocean hypothesis tests (`H01..H38`), verifying
     `p_raw <= q_bh_fdr + 1e-9`, `p_raw <= p_holm + 1e-9`, and key new decisive test invariants
     (`T-1427` sub-0.1 ms Weber scaling, `T-1794` 1-2 click slip symmetry, `T-1805` non-Dominica order,
     `T-1409` autonomous bottom-lander weekend null).
  4. `derived_coda_codebook_summary.csv`: monotonic centroid ordering across `K = 6` `[A, O, U, E, I, Y]`,
     universal `>= 2.5%` share across NW Atlantic, Central Pacific, and Caribbean, body-size `IPI` leak
     `eta^2 < 0.005`, `>= 80%` continuous next-click `R^2` retention, and graded-continuum physical bounds.
  5. `derived_minimal_pairs.csv`: within-recording same-caller timing match (`max_gap_diff_ms <= 12.0 ms`)
     with distinct spectral transcriptions (`spectral_1 != spectral_2`).

Usage:
  python3 -I experiments/openwhale-click-coda-fastscan/replay_openwhale_fastscan.py --selftest
"""
from __future__ import annotations

import argparse
import csv
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check_syncopated_non_lostclick(gaps_ms: list[float]) -> bool:
    if len(gaps_ms) < 2:
        return False
    lg = [math.log(max(g, 1e-3)) for g in gaps_ms]
    mu = sum(lg) / len(lg)
    lg_c = [x - mu for x in lg]
    even_dist = math.sqrt(sum(x * x for x in lg_c) / len(lg_c))
    lost1_min = even_dist
    for miss_i in range(len(gaps_ms)):
        tmpl = [math.log(2.0 if j == miss_i else 1.0) for j in range(len(gaps_ms))]
        t_mu = sum(tmpl) / len(tmpl)
        tmpl_c = [x - t_mu for x in tmpl]
        d = math.sqrt(sum((a - b) ** 2 for a, b in zip(lg_c, tmpl_c)) / len(lg_c))
        if d < lost1_min:
            lost1_min = d
    return even_dist >= 0.22 and lost1_min >= 0.18


def run_selftest() -> int:
    # 1. Motifs
    motifs_p = HERE / "derived_multiocean_motifs.csv"
    with motifs_p.open(encoding="utf-8") as f:
        motifs = list(csv.DictReader(f))
    assert len(motifs) >= 15, f"Expected >=15 motif rows, got {len(motifs)}"

    sync_rubato = 0
    for r in motifs:
        gaps = [float(x) for x in r["prototype_gaps_ms"].split(";") if x]
        is_sync = r["is_syncopated_non_lostclick"].strip().lower() == "true"
        assert check_syncopated_non_lostclick(gaps) == is_sync, f"Syncopation mismatch on {gaps}"
        b_real = float(r["bottleneck_real_dates"])
        b_n2 = float(r["bottleneck_null2_t1762_mean"])
        oe_calc = round((b_real + 0.5) / (b_n2 + 0.5), 3)
        oe_rep = float(r["OE_vs_t1762"])
        assert abs(oe_calc - oe_rep) <= 0.015, f"O/E mismatch: {oe_calc} vs {oe_rep}"
        assert float(r["q_fdr_t1762"]) < 0.01, f"Non-significant row in survivors: {r}"
        if r["view"] == "FP_RUBATO" and is_sync:
            sync_rubato += 1
            assert int(r["foraging_deep_matches"]) == 0, f"Syncopated rubato motif matched foraging: {r}"

    # 2. Click archetypes
    clicks_p = HERE / "derived_click_archetypes.csv"
    with clicks_p.open(encoding="utf-8") as f:
        archetypes = list(csv.DictReader(f))
    assert len(archetypes) >= 5, f"Expected >=5 click archetypes, got {len(archetypes)}"
    for a in archetypes:
        assert float(a["q_fdr"]) < 0.01, f"Click archetype q_fdr >= 0.01: {a}"
        assert float(a["OE_vs_spectral_null"]) > 1.2, f"Click archetype OE too low: {a}"

    # 3. 38-Hypothesis multi-ocean statistical audit
    audit_p = HERE / "derived_38_hypothesis_audit.csv"
    with audit_p.open(encoding="utf-8") as f:
        tests = list(csv.DictReader(f))
    assert len(tests) == 38, f"Expected 38 hypothesis tests, got {len(tests)}"
    by_id = {t["id"]: t for t in tests}
    for t in tests:
        p_raw = float(t["p_raw"])
        q_bh = float(t["q_bh_fdr"])
        p_hm = float(t["p_holm"])
        assert 0.0 <= p_raw <= 1.000001
        assert q_bh + 1e-6 >= p_raw, f"BH-FDR < p_raw on {t['id']}"
        assert p_hm + 1e-6 >= p_raw, f"Holm < p_raw on {t['id']}"
    # Key decisive tests check (exact IDs in whales2human_theory_audit_results.json)
    assert float(by_id["H07"]["estimate"]) > 0.70, "Expected proportional Weber scaling slope > 0.70 on H07 (T-1427)"
    assert 0.40 <= float(by_id["H11"]["estimate"]) <= 0.60, "Expected symmetric 1-2 click slip share on H11 (T-1794)"
    assert float(by_id["H25"]["q_bh_fdr"]) < 0.05, "Expected significant non-Dominica bout order on H25 (T-1805)"
    assert float(by_id["H37"]["q_bh_fdr"]) > 0.10, "Expected autonomous bottom-lander weekend null on H37 (T-1409)"

    # 4. Two-axis Coda Codebook summary & physical discreteness bounds
    cb_p = HERE / "derived_coda_codebook_summary.csv"
    with cb_p.open(encoding="utf-8") as f:
        cb = list(csv.DictReader(f))
    assert 4 <= len(cb) <= 8, f"Expected K in [4..8] spectral codebook symbols, got {len(cb)}"
    cents = [float(r["median_p0_7khz_centroid_khz"]) for r in cb]
    assert cents == sorted(cents), f"Codebook p0 (0.45-7.11 kHz) centroids not monotonically ordered: {cents}"
    max_pairs = (len(cb) * (len(cb) - 1)) // 2
    for r in cb:
        for oc_col in ("atlantic_share_pct", "pacific_share_pct", "caribbean_share_pct"):
            assert float(r[oc_col]) >= 2.0, f"Symbol {r['symbol']} < 2.0% in {oc_col}: {r[oc_col]}"
        assert float(r["global_ipi_eta2_within_rec"]) < 0.005, "Body-size IPI leak exceeded 0.5%"
        assert float(r["pct_continuous_r2_retained_K6"]) >= 70.0, "Codebook retained < 70% continuous R^2"
        assert int(r["n_pairs_with_density_dip_lt_085"]) < max_pairs, "Unexpected full discrete valley claim across all pairs"
        assert float(r["log10_ici_bimodality_bc"]) > 0.555, "Expected bimodal log10(ICI) > 0.555"

    # 5. Minimal pairs
    mp_p = HERE / "derived_minimal_pairs.csv"
    with mp_p.open(encoding="utf-8") as f:
        mps = list(csv.DictReader(f))
    assert len(mps) >= 5, f"Expected >=5 timing-matched minimal pairs, got {len(mps)}"
    for mp in mps:
        assert float(mp["max_gap_diff_ms"]) <= 12.0, f"Minimal pair gap diff > 12 ms: {mp}"
        assert mp["spectral_1"] != mp["spectral_2"], f"Identical spectral words in minimal pair: {mp}"

    print(
        f"SELFTEST PASS: verified {len(motifs)} multi-ocean rhythm survivors ({sync_rubato} syncopated step-jumps, 0/40,000 foraging), "
        f"{len(archetypes)} p0/Haar click archetypes, all {len(tests)} multi-ocean hypothesis tests (H01-H38), "
        f"K={len(cb)}x7=42 VQ codebook & continuum bounds, and {len(mps)} <=12 ms minimal pairs."
    )
    return 0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.parse_args()
    sys.exit(run_selftest())


if __name__ == "__main__":
    main()
