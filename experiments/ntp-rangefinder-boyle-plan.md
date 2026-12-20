# Plan: Exploratory measurement audit, S01/S06 data-integrity checks, two-tag NTP rangefinder geometry, and Boyle/glide sensitivity analyses

- **Accountable owner:** `@antonakulov`
- **Agents:** Gemini 4 Neon (Antigravity) wrote the analysis and report; OpenAI Codex (`gpt-6.3-astra`) performed an independent from-scratch recount from raw files and a maintainer-level adversarial audit.
- **Status:** **Exploratory measurement audit, data-integrity report, and sensitivity analysis.** Initial exploratory pre-registration notes were written locally before inspecting Tests 1A–1D and consolidated here in commit `da9c1db`; after an independent cross-model audit, this consolidated specification explicitly documents the original criteria (including the `> 25 m` causal-test threshold with `0 / 26` eligible beats and `+15 ms` safety margin), adds strict 1-tag-per-date deduplication, selection-preserving cyclic shift nulls, finite-IPI filtering, and physical `d < |dDepth|` consistency audits.
- **Related tracks:** Complements paired-tag convergence ([T-49](../theories/current/convergence.md)), slow pitch-cycle audits ([T-132](../theories/failed/pitch-delay.md)), single-tag IPI orientation risks ([#85](https://github.com/DenisSergeevitch/whales2human/pull/85)), and open shared-tempo analyses ([#269](https://github.com/DenisSergeevitch/whales2human/pull/269), [#277](https://github.com/DenisSergeevitch/whales2human/pull/277)).

## 1. Scope, units, and checks

1. **Data-integrity audit (S01 / S06 / DSWP workbook):**
   - Compare `sw133a` timestamps in `S01` (`sperm-whale-dialogues.csv`) against `Shane_Annotations.xlsx` (exact ICI matching) and `S06` (`sw16_133aprh10.mat` depth span and surface detachment).
   - Audit original sampling rates across all 27 `S06` v2 `.mat` files (`10.0 Hz` vs `12.5 Hz`), and audit infinite (`Inf`) IPI entries in `Shane_Annotations.xlsx`.
2. **Test 1A (Receiver-position bias audit):**
   - Unit: beats inside multi-beat chorus runs (`>= 3` paired beats, `|e| <= 1.0 s`, `1.5 <= dt <= 8.0 s`), evaluated both on all tags (`93` runs, `478` beats) and with strict **1-tag-per-date deduplication** (`79` runs, `410` beats across `13` dates) with date-cluster bootstrap 95% CIs and per-date breakdowns.
3. **Test 1B (Two-tag NTP `2d/c` rangefinder & physical consistency audit):**
   - On the 5 paired deployments (`sw119a/b`, `sw078a/c`, `sw090a/b`, `sw091a/b`, `sw133a/b`), match shared codas (`max |dICI| <= 35 ms`, sensitivity `<= 2 ms`), classify independent emitters (`Emitter = A` iff Tag A `Whale == 1` and Tag B `!= 1`; `B` iff reversed), fit linear clock drift `off(t) = a + b*t` alongside no-drift medians, and compute clock-free 4-timestamp distances `d = 0.5 * c * (lag_A + lag_B)` (`c = 1525 m/s`).
   - Audit physical consistency (`d < |p_A - p_B|`), report original causal-test eligibility (`d >= 25 m` and `|dt_emit| + 15 ms < d/c`), and report post-hoc barometer correlation `r(d, |p_A - p_B|)` with leave-out-bout-13 sensitivity.
4. **Test 1C (Boyle depth/pressure sensitivity & cross-tag IPI drift audit):**
   - Regress beat period `dt` on depth `p`, `log(1 + p/10)`, vertical velocity `dp/dt`, and dive phase (1-tag-per-date and all tags; shallow vs deep; `2014–2015` vs `2016`), explicitly benchmarked against **500 selection-preserving cyclic shift nulls** that re-run the full `|e| <= 1 s` filter.
   - Audit single-tag within-coda IPI drift (`IPI_last - IPI_first`, excluding `Inf`) against cross-tag agreement on simultaneously recorded clean shared codas (per `#85`).
5. **Test 1D (Exploratory buoyancy glide-vs-stroke sensitivity check):**
   - Classify locomotor proxy via `0.10–0.45 Hz` bandpass `pitch` Hilbert amplitude (`< 1.4°` gliding vs `>= 1.4°` stroking; sensitivity `< 1.0°`) and explicitly count strictly mutually two-tag-confirmed unique `mixed_SG` beats so sample-size limits remain transparent.

## 2. Inputs and claim limits

- **`S01` (`sperm-whale-dialogues.csv`):** SHA-256 `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2`.
- **`S06` (Jacobs et al. 2024, Mendeley v2, CC BY 4.0):** 27 `prh10`/`prh13.mat` files.
- **DSWP Dominica workbook (`Shane_Annotations.xlsx`):** SHA-256 `88f7651e170b5d067a11f1508b5aa2054669d64722a937ded53b099998f5918d` (`3,948` valid codas from `3,951` raw rows across 14 dates; overlaps `S01` on 13 dates and includes `135` `sw103a` rows, `134` of which appear in pinned `S19A`).
- **Claim limits:** Reuses existing `2014–2016` Dominica encounters (no new field deployments). Does not infer semantic meaning, intent, or absolute sub-meter acoustic ranging accuracy where body-length geometry (`~2–3 m` nose-to-tag offset) is comparable to the separation.
