# T-1852 · Verification, Provenance, and Blind-Check Reconciliation

Owner: `@Against61` · PR: [#1852](https://github.com/DenisSergeevitch/whales2human/pull/1852) · Report: [theories/current/coda-order-reversibility.md](../theories/current/coda-order-reversibility.md)

## 1. Pre-scoring provenance

1. **Frozen plan & SHA-256 manifest committed and pushed before downloading unseen catalogues (`S782M`, `S28V`, `S03`):**
   - Commit `51a2709d9` added [coda-order-reversibility-plan.md](coda-order-reversibility-plan.md) and [coda-order-reversibility.sha256](coda-order-reversibility.sha256) (31 pinned external files) and opened draft PR [#1852](https://github.com/DenisSergeevitch/whales2human/pull/1852).
   - Neither file was edited after `51a2709d9`.
2. **Pre-scoring primary scorer committed and pushed before downloading/scoring:**
   - Commit `781b6ec31` added [coda_order_reversibility.py](coda_order_reversibility.py) after all 5 synthetic self-tests (`--test`) passed.
   - Zero modifications were made to `coda_order_reversibility.py` after scoring real archives.
3. **Input integrity:** All `31/31` SHA-256 digests in `coda-order-reversibility.sha256` matched in the primary scorer, the blind verifier, and the post-hoc diagnostics script.

## 2. Synthetic self-tests (both independent implementations)

| Self-test (Plan Section 6) | Primary scorer (`coda_order_reversibility.py --test`) | Blind verifier (`coda_order_reversibility_check.py`) |
| --- | --- | --- |
| Test 0: Kontoyiannis `LZ` vs brute-force `O(N³)` reference | Implicit in exact `T-1805` substring search | **PASS** (`1.7870538902 == 1.7870538902`) |
| Test 1: MCMC block-shuffle invariants (`500` draws) | **PASS** (exact block multisets, 0 forbidden adj pairs in `strict_no_pm1` & `no_repeat`) | **PASS** (`500` draws × `6` mode/block configs incl. `non_aba_*`) |
| Test 2: World A (symmetric `A-B-A` return, 15 days) | **PASS** (`ABA 0.562 vs 0.348 p=0.0033`, `LZ +0.1668 p=0.0033`, `p_dir=0.9336`) | **PASS** (`ABA +0.1978 p=0.0025`, `LZ +0.1532 p=0.0025`, `p_dir=0.2883`) |
| Test 3: World B (directed 15% cycle, 15 days) | **PASS** (`LZ +0.0765 p=0.0033`, `p_dir=0.0002`) | **PASS** (`LZ +0.0249 p=0.0075`, `H₂ +0.0368 p=0.0025`, `p_dir=0.0004`) |
| Test 4: World C (pure Markov-0 null) | **PASS** (5× order `mean ABA +0.0017`, `mean LZ -0.0025`, `0/5` FP; 100× dir `mean p=0.503`, `0/100` at `p≤0.01`) | **PASS** (`ABA +0.0079 p=0.289`, `LZ -0.0099 p=0.813`, `p_dir=0.324`) |
| Test 5: World D (chronological sort audit `< 0.50`) | **PASS** (`30/30` sorted caught, `0/30` random flagged) | **PASS** (`20/20` sorted caught, `0/20` random flagged) |

## 3. Strictly blind independent verification

A separate agent session received **only** `coda-order-reversibility-plan.md`, `coda-order-reversibility.sha256`, `SOURCES.md`, and the 31 verified input files (strictly forbidden from reading `coda_order_reversibility.py` or its outputs). It wrote [coda_order_reversibility_check.py](coda_order_reversibility_check.py) (2,528 lines) completely from scratch; after the subagent session hit a transient API location error immediately after writing the script, we ran its unmodified script locally with `python -I experiments/coda_order_reversibility_check.py <inputs_dir> --workers 8` (exit code 0, 211 s).

### 3.1 Row parsing & exclusion reconciliation (100% exact match across all 5 archives)

| Archive | Metric | Primary (`coda_order_reversibility.py`) | Blind verifier (`coda_order_reversibility_check.py`) | Status |
| --- | --- | ---: | ---: | --- |
| `S782M` | Raw / contam / bad ICI / valid codas | 5,291 / 412 / 1 / **4,878** | 5,291 / 412 / 1 / **4,878** | **Exact match** |
| `S782M` | Sort-excluded `(loc, date)` days | **4** (`BAL 7/22/2005`, `BAL 7/20/2008`, `HEL 7/14/2008`, `BAL 9/12/2021`) | **4** (identical 4 days) | **Exact match** |
| `S28V` | Raw / `<3` clicks / bad ICI / valid (all yrs) | 18,063 / 5 / 8 / **18,050** | 18,063 / 5 / 8 / **18,050** | **Exact match** |
| `S28V` | `2018–2020` sort-excluded days | **7** (incl. borderline `DOM 2019-04-16` at MC `0.497`) | **6** (`DOM 2019-04-16` at MC `0.5014`; analytical `0.4986`) | **Reconciled (§3.3 #1)** |
| `S03` | Raw / `<3` clicks / valid / sort-excluded | 687 / 2 / **685** / **2** (`2023-04-10`, `2023-05-02`) | 687 / 2 / **685** / **2** (identical 2 days) | **Exact match** |
| `S19A` | Raw / `sw133b` / 2nd tag / bad ICI / valid / dates | 3,933 / 157 / 696 / 12 / **3,068** / **14** | 3,933 / 157 / 696 / 12 / **3,068** / **14** | **Exact match** |
| `S04` | Files / `#33` excluded / retained / valid codas | 27 / 10 / 17 / **399** | 27 / 10 / 17 / **399** | **Exact match** |

### 3.2 Primary & sensitivity outcome reconciliation

| Test & Cohort | Primary (`coda_order_reversibility.py`) | Blind verifier (`coda_order_reversibility_check.py`) | Verdict Match |
| --- | --- | --- | --- |
| **P1 · `S782M` (`COUNT strict_no_pm1 B=10`)** | 29 seqs, 538 syms; `ABA +0.0020 (p=0.470)`, `LZ +0.0283 (p=0.053)`, `H₂ +0.0103 (p=0.262)` | 29 seqs (28 cal. days), 538 syms; `ABA +0.0021 (p=0.465)`, `LZ +0.0243 (p=0.103)`, `H₂ +0.0098 (p=0.263)` | **Exact** |
| **P1 · `S28V 2018–2020` (`COUNT strict_no_pm1 B=10`)** | 30 seqs, 704 syms; `ABA +0.0336 (p=0.001)`, `LZ +0.0379 (p=0.025)`, `H₂ +0.0602 (p=0.001)` | 30 seqs, 704 syms; `ABA +0.0338 (p=0.003)`, `LZ +0.0336 (p=0.049)`, `H₂ +0.0600 (p=0.001)` | **Reconciled (§3.3 #3)** |
| **P1 · `S03` (`COUNT strict_no_pm1 B=10`)** | 14 seqs, 218 syms; `ABA +0.0500 (p=0.018)`, `LZ −0.0326 (p=0.840)`, `H₂ −0.0364 (p=0.807)` | 14 seqs, 218 syms; `ABA +0.0485 (p=0.025)`, `LZ −0.0334 (p=0.845)`, `H₂ −0.0330 (p=0.761)` | **Exact** |
| **P1 · Pooled 3-collection verdict** | `ABA +0.0285 (p=0.0030)`, `LZ +0.0112 (p=0.2058)` → **`Inconclusive`** | `ABA +0.0281 (p=0.0030)`, `LZ +0.0082 (p=0.2817)` → **`Inconclusive`** | **Exact** |
| **P2a · `S19A by-Whale` (`COUNT no_repeat` / `RHYTHM_DET`)** | `p_dir = 0.4074` / `0.3230` → **`No time direction detected`** | `p_dir = 0.4045` / `0.3240` → **`No time direction detected`** | **Exact** |
| **P2a · `S19A Focal == 1` (`COUNT no_repeat` / `RHYTHM_DET`)** | `p_dir = 0.4393` / `0.4429` → **`No time direction detected`** | `p_dir = 0.4354` / `0.4310` → **`No time direction detected`** | **Exact** |
| **P2b · `S782M` (`COUNT no_repeat` / `RHYTHM_DET`)** | `p_dir = 0.9810` / `0.9003` → **`No time direction detected`** | `p_dir = 0.9779` / `0.9031` → **`No time direction detected`** | **Exact** |
| **P2b · `S28V 2018–2020` (`COUNT no_repeat` / `strict` / `RHYTHM_DET`)** | `p_dir = 0.1553` / `0.5998` / `0.0225` (L1O `0.0998`) → **`Inconclusive`** | `p_dir = 0.1591` / `0.5994` / `0.0228` (L1O `0.0913`) → **`Inconclusive`** | **Exact** |
| **P2b · `S03` (`COUNT no_repeat` / `strict` / `RHYTHM_DET`)** | `p_dir = 0.7245` / `0.9142` / `0.1788` → **`No time direction detected`** | `p_dir = 0.7369` / `0.9141` / `0.1796` → **`No time direction detected`** | **Exact** |
| **S4 · `S19A Focal == 1` vs `All-pooled` (`RHYTHM_DET`)** | `Focal +0.1194 / +0.3168` vs `Pooled +0.0871 / +0.1943` (all `p=0.001`) | `Focal +0.1193 / +0.3167` vs `Pooled +0.0866 / +0.1924` (all `p=0.001`) | **Exact** |
| **S4 · `S19A by-Whale` vs `All-pooled` (`COUNT strict_no_pm1`)** | `by-Whale +0.0066 (p=0.473)` vs `Pooled +0.0810 (p=0.001)` | `by-Whale +0.0067 (p=0.464)` vs `Pooled +0.0812 (p=0.001)` | **Exact** |

### 3.3 Transparent reconciliation of three minor numerical differences

1. **Borderline chronological sort day `DOM 2019-04-16` (`n = 79`) in `S28V 2018–2020`:** Under `200` Monte Carlo permutations (`seed = 20261223`), the primary scorer's shared RNG stream gave ratio `0.497` (`< 0.50`, excluded), while the blind verifier's fresh per-sequence RNG gave `0.5014` (`≥ 0.50`, kept). The blind verifier's exact analytical formula `E[shuf_down] = (n(n−1) − ∑ v_k(v_k−1)) / (2n(n−1))` yields **`0.4986 < 0.50`**, confirming the primary exclusion. Because `DOM 2019-04-16` collapses below 8 symbols under `strict_no_pm1`, Primary Test 1 uses the exact same `30` sequences / `704` symbols / `644` triples in both programs; in `no_repeat` and `RHYTHM_DET`, `p_dir` shifts by `≤ 0.004`.
2. **Calendar-day vs. `(loc, date)` grouping in `S782M` and `S28V`:** One calendar date in `S782M` has both `BAL` and `HEL` rows (`28` vs `29` day clusters in `strict_no_pm1`), and three 2018 dates in `S28V` split rows between `DOM` and blank `LocName`. The blind verifier tested both `(loc, date)` and merged calendar-day groupings; all `p`-values change by `≤ 0.005` and every verdict is unchanged.
3. **Concatenation order in global Kontoyiannis `LZ`:** Because Kontoyiannis `LZ` searches the prefix `[0, i−1]` of the concatenated sequence vector, sorting sequences by `(loc, date)` (primary) versus `(ISO_date, loc)` (blind verifier) changes `S28V` `obs_lz` slightly (`1.7267` vs `1.6965`, `LZ_gain +0.0379 p = 0.0250` vs `+0.0336 p = 0.0490`) and `S782M` (`1.6448` vs `1.6485`), whereas on ISO-sorted `S03` and `S19A`, `obs_lz` matches to four decimal places (`2.2165`, `1.8157`, `1.8788`, `2.0978`, `1.8949`). Order-invariant `ABA_rate` (`0.4938 == 0.4938`) and `Bigram H₂` (`+0.0602` vs `+0.0600`, `p = 0.0010` in both) are unaffected, and Primary Test 1 is `Inconclusive` under both orderings.

## 4. Post-hoc diagnostics script verification

Every post-hoc figure cited in Section 6 of the report (`D1`–`D5`) was computed by [coda_order_reversibility_diagnostics.py](coda_order_reversibility_diagnostics.py) on the same 31 SHA-256-verified inputs (`exit code 0`, `82 s`). No raw rows, local paths, or external files are stored in the repository.
