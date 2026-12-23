# T-1852 · Deterministic call order, A-B-A return, and time reversibility across three non-Pacific catalogues and single callers

**Across three non-Pacific catalogues scored with zero random clustering, strict click-count order beyond repeats and `±1`-click neighbors is mixed (`Inconclusive` overall):** Eastern Caribbean 2018–2020 (`S28V`) retains both `A-B-A` return (`+0.0336`, `p = 0.0010`) and sequence order (`LZ +0.0379` bits, `p = 0.0250`; bigram `H₂ +0.0602` bits, `p = 0.0010`), Galápagos 2023 (`S03`) retains `A-B-A` return (`+0.0500`, `p = 0.0180`) without `LZ` compression (`-0.0326`, `p = 0.840`), and the Mediterranean (`S782M`) collapses completely to null (`A-B-A +0.0020`, `p = 0.4695`; by individual file `-0.0108`, `p = 0.769`).

**On time reversibility, removing `k-means` resolves [T-1805](https://github.com/DenisSergeevitch/whales2human/pull/1805)'s undecided Dominica single-caller test cleanly:** with deterministic click-count (`COUNT`) and rhythm-shape (`RHYTHM_DET`) alphabets and whole-day flips, `S19A` single callers show **no detectable arrow of time** (`p = 0.256` to `0.443`; exploratory reanalysis of spent dates), matching the reversible Mediterranean (`p = 0.900`–`0.981`) and Galápagos (`p = 0.179`–`0.914`) catalogues. Eastern Caribbean 2018–2020 is `Inconclusive` on direction (`RHYTHM_DET p = 0.0225`, losing significance at `p = 0.0998` without one Martinique day, and driven entirely by `±1`-click step-downs; `COUNT no_repeat p = 0.155`, `strict_no_pm1 p = 0.600`).

**Two methodological findings carry beyond these catalogues.** First, greedy left-to-right `±1`-click collapsing breaks time-reversibility mathematically on 100%-reversible chains, creating a spurious arrow of time in `S782M` (`p = 0.0060`) that disappears (`p = 0.1904`) when raw days are reversed *before* collapsing. Second, speaker decomposition inside `S19A` separates two mechanisms: single whales genuinely generate strong rhythm and `±1`-click `A-B-A` return (`Focal == 1` exceeds pooled voices in `RHYTHM_DET` and `COUNT no_repeat`), whereas **66.5% (`155/233`) of pooled `strict_no_pm1` (`≥2`-click) `A-B-A` returns are literal two-whale alternations (`W1-W2-W1`)** rather than one whale switching (`6.9%`, `16/233`).

2026-12-23 · Primary Test 1: **Inconclusive** · Primary Test 2a (`S19A` exploratory reanalysis): **No time direction detected (reversible)** · Primary Test 2b: **Reversible** (`S782M`, `S03`), **Inconclusive** (`S28V`) · @Against61 · [#1852](https://github.com/DenisSergeevitch/whales2human/pull/1852) · Parent: [T-1805](https://github.com/DenisSergeevitch/whales2human/pull/1805) (`@boris-timofeenko`) & [T-1459](https://github.com/DenisSergeevitch/whales2human/pull/1459) · [Frozen plan](../../experiments/coda-order-reversibility-plan.md) & [SHA-256 manifest](../../experiments/coda-order-reversibility.sha256) committed before downloading `S782M`, `S28V`, or `S03` · [Primary scorer](../../experiments/coda_order_reversibility.py) committed before scoring · [Blind verifier](../../experiments/coda_order_reversibility_check.py) · [Post-hoc diagnostics](../../experiments/coda_order_reversibility_diagnostics.py) · [Checks & reconciliation](../../experiments/coda-order-reversibility-checks.md)

**Scope and progress bar:** This study tests statistical call-sequence structure and time reversibility; it does not forecast a recipient's behavior or establish a new call-ending rule. **No published discovery changes and no translation progress-bar check moves.**

---

## 1. Scientific question and competing explanations

[T-1805](https://github.com/DenisSergeevitch/whales2human/pull/1805) showed on seven Pacific clans ([S02](../../SOURCES.md#s02-pacific-codas)) and 14 Dominica days ([S19A](../../SOURCES.md#s19a-retagged-deployment)) that sperm whale coda sequences hold predictability beyond exact repeats (`+0.056` to `+0.222` bits/coda), partly through local `A-B-A` return, while showing no forward-vs-backward asymmetry in the pooled Pacific (`p = 0.52`). Two decisive gaps remained open:

1. **Non-Pacific transfer with zero random clustering and `±1`-click protection:** `T-1805` proposed freezing **click counts as the only letters** (removing `k-means` seed dependence), stripping both exact repeats and `±1`-click neighbors (`strict_no_pm1`), and testing `A-B-A` return, residual order, and time reversibility on unseen non-Pacific catalogues.
2. **Deterministic resolution of Dominica single-caller direction & single-whale vs. two-whale decomposition:** In `T-1805`, whole-day reversal on `S19A` single callers swung from `p = 0.002` to `0.185` across 40 `k-means` starts (`15/40 < 0.025`). Replacing `k-means` with deterministic click-count (`COUNT`) and deterministic rhythm-shape (`RHYTHM_DET`) alphabets eliminates seed variance completely, while scoring `Focal == 1`, `by-Whale`, and `All-voices-pooled` on the exact same recordings quantifies how much `A-B-A` return comes from one whale versus two whales taking turns (`H_two_whales`).

| Hypothesis / Rival | Prediction for `strict_no_pm1` order (`BLOCK = 10` & `4`) | Prediction for whole-day reversal (`p_dir`) | Disagreement test |
| --- | --- | --- | --- |
| `H_return` (Reversible local motif / `A-B-A`) | Positive `ABA` & `LZ` gain (`p ≤ 0.01`), survives L1O | Reversible (`p_dir ≥ 0.025`) | Primary Test 1 + Test 2 across `S782M`, `S28V`, `S03` |
| `H_grammar` (Directed asymmetric transition rules) | Positive `LZ` gain | Asymmetric (`p_dir < 0.025`), L1O `< 0.05`, consistent across alphabets | Primary Test 2 (`10,000` whole-day flips) |
| Rival 1 (`H_miscount`: `±1`-click miscounts) | Collapses once `\|c_i − c_{i−1}\| ≤ 1` removed | Null | Contrast `COUNT no_repeat` vs `strict_no_pm1` (`S1b`) |
| Rival 2 (`H_two_whales`: two callers with fixed types) | Strong in pooled voices, absent inside single callers | Null (`A-B-A-B` is reversible) | Paired `Focal == 1` vs `by-Whale` vs `All-pooled` (`S4`) + D5 |
| Rival 3 (`H_sort` / `H_drift`: sorted tables or slow drift) | Collapses after sort audit & `BLOCK = 10` / `4` | Null once sorted days excluded | Pre-scoring `down/shuffled < 0.50` guard ([T-1459](https://github.com/DenisSergeevitch/whales2human/pull/1459)) + `S1` |

---

## 2. Data provenance, overlap audit, and chronological sort guard

All 31 external files were pinned by SHA-256 in [coda-order-reversibility.sha256](../../experiments/coda-order-reversibility.sha256) and verified `31/31` before scoring. **Zero bytes of `S782M`, `S28V`, or `S03` were downloaded or inspected before the frozen plan (`51a2709d9`) and pre-scoring script (`781b6ec31`) were committed.**

| Source ID | Collection & Window | Chronological Key & Overlap Audit | Prior Exposure (Disclosed) |
| --- | --- | --- | --- |
| [S782M](../../SOURCES.md#s782m-mediterranean-dialects) | Mediterranean (`Balearic` & `Hellenic`, Hersh et al. 2026, CC BY-SA 4.0) | `codacontam == "clean"`, integer `codanum` within `(loc, date)` (plus by `file` sensitivity `S2`). Separate sea from `S02` and `S19A`. | Used in `T-782`, `T-805`, `T-840`, `T-1459`, `T-1762`. **Never scored for sequence entropy, `A-B-A`, or reversibility.** |
| [S28V](../../SOURCES.md#s28v-caribbean-repertoires) | Eastern Caribbean `2018–2020` (Vachon et al. 2022, CC BY 4.0, sheet `FULL`) | Sheet row order within `(LocName, Year, Month, Day)`. Excludes click-sorted `2005–2010` ([T-1459](https://github.com/DenisSergeevitch/whales2human/pull/1459)) and `2014–2016` Dominica years overlapping `S19A`. Historical `1981–1995` and `2011–2012` reported separately (`S3`). | Used in `T-28`, `T-358`, `T-1459`, `T-1489`, `T-1762`. **Never scored for sequence entropy, `A-B-A`, or reversibility.** |
| [S03](../../SOURCES.md#s03-galapagos-codas) | Galápagos `2023-02-15` to `2023-05-04` (Beguš 2026, OSF) | Numeric suffix of `codanum` within `date`. **Zero date overlap with `S02`** (published 2022 from `1978–2017` Pacific recordings). | Used in `W01`, `T-203`, `T-229`, `T-560`, `T-769`. **Never scored for sequence entropy, `A-B-A`, or reversibility.** |
| [S19A](../../SOURCES.md#s19a-retagged-deployment) | Dominica retagged deployments `2014–2016` (Assayag et al. 2026) | Drop `sw133b`, parse Hebrew/numeric dates (`מרץ=03`, `אפר=04`, `מאי=05`) to 14 ISO dates, keep single richest tag per date, sort by `TsTo`. | **Already scored in `T-1805`** (40 `k-means` starts) and reused across Dominica tracks. **Explicitly labeled exploratory reanalysis / deterministic resolution.** |
| [S04](../../SOURCES.md#s04-may-recordings) | Dominica May 2018 tags (`20` & `23 May 2018`, Gubnitsky et al. 2025) | `27` launch `.xls` `Sheet1`, strip header whitespace, exclude `8` blank-role + `2` source-uncertain sheets (`#33`), sort by click-1 time. Secondary check (2 dates only). | Used in `W03`, `T-493`, `T-1297`. **Never scored for sequence entropy, `A-B-A`, or reversibility.** |

### Pre-scoring chronological sort audit (`obs_down / shuf_down < 0.50`)

Before scoring any sequence metric, every group with `≥ 20` raw codas was checked with [T-1459](https://github.com/DenisSergeevitch/whales2human/pull/1459)'s descending-step ratio against `200` permutations (cross-checked against exact analytical `E[shuf_down]` by the blind verifier):

| Collection | Raw rows | Valid codas | Candidate groups (`≥ 20`) | Excluded (`< 0.50`) | Retained groups (codas) | Excluded groups & ratios |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `S782M` by `(loc, date)` | 5,291 | 4,878 (412 contam, 1 bad ICI) | 69 | 4 | 65 (4,390) | `BAL 7/22/2005` (0.000), `BAL 7/20/2008` (0.111), `HEL 7/14/2008` (0.414), `BAL 9/12/2021` (0.425) |
| `S28V 2018–2020` by `(LocName, date)` | 18,063 (all yrs) | 7,395 (`2018–2020`; excl. 4,017 `2005–2010`, 3,933 `2014–2016`/other, 5 `<3` clicks, 8 bad ICI) | 66 | 7\* | 59 (6,346) | `DOM 2020-03-10` (0.227), `STV 2020-03-13` (0.301), `GUA 2020-01-18` (0.302), `MNT 2020-01-17` (0.374), `STV 2019-02-27` (0.448), `MAR 2020-02-26` (0.493), `DOM 2019-04-16` (0.497\*) |
| `S28V 1981–1995` (sensitivity `S3`) | — | 2,040 | 16 | 3 | 13 (1,888) | `BEQ 1983-11-11` (0.000), `DOM 1990-10-19` (0.196), `DOM 1994-05-05` (0.300) |
| `S28V 2011–2012` (sensitivity `S3`) | — | 665 | 4 | 0 | 4 (650) | None |
| `S03` Galápagos by `date` | 687 | 685 (2 `<3` clicks) | 21 | 2 | 19 (601) | `2023-05-02` (0.404), `2023-04-10` (0.466) |
| `S19A` Dominica (14 parsed dates, richest tag) | 3,933 | 3,068 (157 `sw133b`, 696 2nd tag, 12 bad ICI) | 33 whale / 11 focal / 14 pooled | 7 / 1 / 0 | 26 (1,920) / 10 (1,070) / 14 (3,068) | Single-whale: 7 series `< 0.50` (`2015-03-19 F1` = 0.469); pooled: 0 excluded |
| `S04` May 2018 (17 retained sheets) | 399 | 399 (10 sheets excl. per `#33`) | 5 role / 2 focal / 8 pooled | 1 / 1 / 0 | 4 (127) / 1 (35) / 8 (295) | `sw143a_Coda_7 F1` (0.402) |

\*`DOM 2019-04-16` (`n = 79`) sits on the `0.50` boundary (exact analytical ratio `0.4986`; `0.497` excluded in primary vs `0.5014` kept in blind verifier). It collapses below 8 symbols in `strict_no_pm1` anyway (zero effect on Primary Test 1), and changes `S28V` `RHYTHM_DET` `p_dir` only from `0.0225` to `0.0228` ([reconciliation](../../experiments/coda-order-reversibility-checks.md)). As a sanity check on [T-1459](https://github.com/DenisSergeevitch/whales2human/pull/1459), the excluded `S28V 2005–2010` window triggers `49/52` (`94%`) days `< 0.50` (median ratio `0.129`).

---

## 3. Primary Test 1 — Order and `A-B-A` return beyond repeats and `±1`-click neighbors

Deterministic `COUNT` alphabet, `strict_no_pm1` collapse (`|c_i − c_{i−1}| > 1`), `1,000` constrained MCMC block shuffles (`BLOCK = 10`), `≥ 20` raw codas and `≥ 8` collapsed symbols per sequence:

| Collection (Independent non-Pacific) | Days / Seqs | Syms / Triples | `A-B-A` obs vs null (excess) | `p_aba` (L1O min) | `LZ` obs vs null (gain, bits) | `p_lz` (L1O min) | Bigram `H₂` gain (`p`) | Indiv. bar (`p ≤ 0.025` both) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **`S782M` Mediterranean** | 29\* / 29 | 538 / 480 | 0.4188 vs 0.4168 (**+0.0020**, `z=+0.16`) | **0.4695** (−0.0037) | 1.6448 vs 1.6732 (+0.0283) | 0.0529 (+0.0117) | +0.0103 (0.262) | **Fail** |
| **`S28V 2018–2020` Caribbean** | 30 / 30 | 704 / 644 | 0.4938 vs 0.4602 (**+0.0336**, `z=+3.10`) | **0.0010** (+0.0292) | 1.7267 vs 1.7646 (+0.0379) | **0.0250**\*\* (+0.0244) | **+0.0602 (0.001)** | **Pass** (borderline in verifier\*\*) |
| **`S03` Galápagos 2023** | 14 / 14 | 218 / 190 | 0.3000 vs 0.2500 (**+0.0500**, `z=+2.27`) | **0.0180** (+0.0418) | 2.2165 vs 2.1839 (−0.0326) | 0.8402 (−0.0429) | −0.0364 (0.807) | **Fail** (`ABA` only) |
| **Equal-collection pool (3/3 supported)** | 73 / 73 | 1,460 / 1,314 | **+0.0285** (`z=+3.04` in verifier) | **0.0030** | **+0.0112** bits | **0.2058** | +0.0123 (0.228) | **1/3** (0/3 in verifier\*\*) |

\*`28` unique calendar dates (`1` date has both `BAL` and `HEL` recordings); grouping by calendar date gives identical values.
\*\*Global Kontoyiannis `LZ` depends weakly on the concatenation order of sequences (`(LocName, date)` gives `S28V` `LZ +0.0379`, `p = 0.0250`; chronological `(date, LocName)` in the blind verifier gives `LZ +0.0336`, `p = 0.0490`), whereas sequence-order-invariant `A-B-A` (`0.4938`, `p = 0.0010`/`0.0030`) and `Bigram H₂` (`+0.0602`/`+0.0600`, `p = 0.0010` in both) agree to four decimal places.

**Frozen Verdict (Primary Test 1): `Inconclusive`.**
Pooled `A-B-A` return is clearly positive (`+0.0285`, `p = 0.0030`; raw-pooled `p = 0.0020`), driven by `S28V 2018–2020` (`p = 0.0010`) and `S03` (`p = 0.0180`), while pooled `LZ` gain misses (`+0.0112` bits, `p = 0.206` / verifier `0.282`) and only one collection (`S28V`) clears both `A-B-A` and order metrics.

### What the pre-registered sensitivities (`S1`, `S1b`, `S2`, `S3`, `S5`, `S6`) show

| Sensitivity | `S782M` Mediterranean | `S28V 2018–2020` Caribbean | `S03` Galápagos 2023 |
| --- | --- | --- | --- |
| **`S1` (`BLOCK = 4`, `COUNT strict_no_pm1`)** | `ABA −0.0033` (`p=0.659`), `LZ +0.0239` (`p=0.055`) | **`ABA +0.0243` (`p=0.004`)**, `LZ +0.0237` (`p=0.033`), `H₂ +0.0372` (`p=0.003`) | **`ABA +0.0369` (`p=0.030`)**, `LZ −0.0179` (`p=0.738`) |
| **`S1b` (`COUNT no_repeat`, `BLOCK = 10`)** | **`ABA +0.0443` (`p=0.001`)**, **`LZ +0.0502` (`p=0.001`)** (53 seqs, 1,582 syms) | **`ABA +0.0371` (`p=0.001`)**, **`LZ +0.0880` (`p=0.001`)** (51 seqs, 1,877 syms) | `ABA +0.0325` (`p=0.036`), `LZ +0.0125` (`p=0.299`) (18 seqs, 369 syms) |
| **`S5` (`RHYTHM_DET no_repeat`, `BLOCK = 10`)** | **`ABA +0.0457` (`p=0.001`)**, **`LZ +0.0827` (`p=0.001`)**, `H₂ +0.0842` (57 seqs, 1,896 syms) | **`ABA +0.0458` (`p=0.001`)**, **`LZ +0.1400` (`p=0.001`)**, `H₂ +0.1935` (58 seqs, 3,081 syms) | **`ABA +0.0323` (`p=0.014`)**, **`LZ +0.0639` (`p=0.007`)**, `H₂ +0.1069` (`p=0.002`) (19 seqs, 447 syms) |
| **`S6` (`non_aba_strict_no_pm1`, `BLOCK = 10`, verifier)** | `LZ −0.0088` (`p=0.632`), `H₂ +0.0135` (`p=0.274`) (22 seqs, 314 syms) | `LZ +0.0457` (`p=0.031`), `H₂ +0.0310` (`p=0.124`) (21 seqs, 398 syms) | `LZ +0.0339` (`p=0.215`), `H₂ −0.0065` (`p=0.530`) (9 seqs, 133 syms) |
| **`S6` (`RHYTHM_DET non_aba_no_repeat`, verifier)** | **`LZ +0.0941` (`p=0.001`)**, **`H₂ +0.0656` (`p=0.001`)** | **`LZ +0.1052` (`p=0.001`)**, **`H₂ +0.1542` (`p=0.001`)** | `LZ −0.0105` (`p=0.658`), `H₂ +0.0604` (`p=0.067`) |

- **`S2` (`S782M` by file & dialect):** Restricting `S782M` to individual recording files (`25` files, `20` days, `361` symbols) drives `strict_no_pm1` order fully to zero (`ABA −0.0108, p = 0.769`; `LZ +0.0015, p = 0.453`), and `dialect=fast` (`Hellenic`-dominated, `24` days, `467` symbols) is likewise null (`ABA −0.0005, p = 0.550`; `LZ +0.0086, p = 0.320`). `dialect=slow` (`Balearic`-dominated) has only `5` days / `71` symbols (`Insufficient support`).
- **`S3` (`S28V` historical eras & island/unit splits):** Historical `1981–1995` (`7` days, `199` symbols) is weak/null in `strict_no_pm1` (`ABA +0.0156, p = 0.265`; `LZ +0.0160, p = 0.278`) while strong in `COUNT no_repeat` (`ABA +0.0648, p = 0.001`) and `RHYTHM_DET` (`ABA +0.0781, LZ +0.1366, p = 0.001`). `2011–2012` has `4` days (`Insufficient support`). Inside `2018–2020`, the `strict_no_pm1` signal is carried specifically by **non-Dominica islands** (`MAR/SLU/STV/...`, `21` days, `543` symbols: `ABA +0.0368 p = 0.0020`, `LZ +0.0625 p = 0.0090`, `H₂ +0.0534 p = 0.0070`) — including `FVUnit = 12` alone (`5` days, `147` symbols: `ABA +0.0445 p = 0.0230`, `LZ +0.0843 p = 0.0090`) — whereas Dominica-only `2018–2020` days (`9` days, `161` symbols) are weaker (`ABA +0.0232 p = 0.181`, `LZ +0.0028 p = 0.441`).
- **Heterogeneity mirrors [T-1805](https://github.com/DenisSergeevitch/whales2human/pull/1805):** Just as 3 of 7 Pacific clans (`SH`, `SI`, `FP`) retained `strict_no_pm1` order while `PO`, `REG`, and `RI` collapsed near zero, Eastern Caribbean multi-island repertoires (`S28V 2018–2020`, diverse 3–11 click codas) retain robust `strict_no_pm1` order while the 4-click-dominated Mediterranean (`S782M`) loses all `strict_no_pm1` `A-B-A` return — even though **all three collections** show strong order under `RHYTHM_DET (no_repeat)` (equal-collection pool `ABA +0.0421`, `LZ +0.1023`, `H₂ +0.1284`, all `p = 0.0010`).

---

## 4. Primary Test 2 — Deterministic whole-day time reversibility (`10,000` flips)

### 4.1 Test 2a: Dominica `S19A` single callers (exploratory reanalysis resolving `T-1805` `k-means` instability) & `S04`

| Series & Alphabet (Zero random starts) | Support | Days / Seqs | Transitions | `T_obs` vs null | `p_dir` | L1O `p_dir` range (most influential day) |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `S19A by-Whale` (`COUNT no_repeat`) | Supported | 10 / 15 | 376 | 45.47 vs 43.35 | **0.4074** | `0.2253–0.7553` (`2015-03-02`) |
| `S19A by-Whale` (`COUNT strict_no_pm1`) | Insufficient | 4 / 6 | 110 | 26.75 vs 23.76 | **0.2558** | `0.2558–1.0000` (`2015-03-02`) |
| `S19A by-Whale` (`RHYTHM_DET no_repeat`) | Supported | 13 / 23 | 774 | 147.28 vs 143.69 | **0.3230** | `0.1033–0.7878` (`2015-04-10`) |
| `S19A Focal == 1` (`COUNT no_repeat`) | Supported | 7 / 7 | 204 | 27.12 vs 26.81 | **0.4393** | `0.3747–0.6231` (`2015-03-26`) |
| `S19A Focal == 1` (`RHYTHM_DET no_repeat`) | Supported | 9 / 9 | 429 | 84.65 vs 83.50 | **0.4429** | `0.3256–0.9048` (`2015-04-10`) |
| `S04 by-role` (`COUNT` / `RHYTHM_DET`) | Insufficient | 1 / 2 | 40 / 53 | 8.40 / 20.03 | 1.0000 | Only 1–2 qualifying days |

**Frozen Verdict (Primary Test 2a — `S19A` exploratory reanalysis): `No time direction detected (reversible)`.**
Replacing `k-means` with deterministic alphabets eliminates the `p = 0.002..0.185` seed instability reported in `T-1805`: every single-caller variant sits squarely in the null (`p = 0.256` to `0.443`; blind verifier `0.259` to `0.435`). Power bounds are reported in [Diagnostic D4](#64-d4-empirical-length-directional-power-curves): `S19A by-Whale RHYTHM_DET` rules out a `≥25%` directed cycle at `93%` power, whereas `Focal == 1 COUNT` (`7` days, `204` transitions) has only `18%` power at `q = 30%`.

### 4.2 Test 2b: Independent non-Pacific collections

| Collection & Alphabet | Days\* / Seqs | Transitions | `T_obs` vs null | `p_dir` (L1O range) | Top asymmetric pair | Frozen Verdict |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| **`S782M` (`COUNT no_repeat`)** | 53 / 53 | 1,529 | 10.10 vs 19.02 | **0.9810** (`0.930–0.996`) | `3↔6`: 4 vs 8 | **No time direction detected (reversible)** |
| **`S782M` (`RHYTHM_DET no_repeat`)** | 57 / 57 | 1,839 | 142.76 vs 153.77 | **0.9003** (`0.722–0.981`) | `(5,L3)↔(7,L4)`: 0 vs 4 | |
| `S782M` (`COUNT strict_no_pm1` — biased post-collapse\*\*) | 29 / 29 | 509 | 20.40 vs 9.44 | `0.0060` (`0.001–0.023`) → **unbiased raw-rev `0.1904`**\*\* | `3↔8`: 7 vs 1; `3↔6`: 5 vs 11 | *(Artifact proven in D1)* |
| **`S28V 2018–2020` (`COUNT no_repeat`)** | 51 / 51 | 1,826 | 29.31 vs 24.81 | **0.1553** (`0.057–0.354`) | `6↔7`: 46 vs 65; `9↔10`: 38 vs 55 | **Inconclusive** |
| **`S28V 2018–2020` (`COUNT strict_no_pm1`)** | 30 / 30 | 674 | 15.32 vs 16.46 | **0.5998** (`0.270–0.820`; raw-rev `0.9680`) | `4↔9`: 0 vs 3 | |
| **`S28V 2018–2020` (`RHYTHM_DET no_repeat`)** | 58 / 58 | 3,023 | 268.81 vs 245.91 | **0.0225** (`0.006–0.0998`, drop `MAR 2020-02-23`) | `(9,E)↔(10,E)`: 28 vs 49 | |
| **`S03` Galápagos (`COUNT no_repeat`)** | 18 / 18 | 351 | 35.03 vs 37.70 | **0.7245** (`0.471–0.841`) | `6↔7`: 5 vs 1 | **No time direction detected (reversible)** |
| **`S03` Galápagos (`COUNT strict_no_pm1`)** | 14 / 14 | 204 | 30.80 vs 36.40 | **0.9142** (`0.712–0.966`; raw-rev `0.8929`) | `8↔12`: 2 vs 0 | |
| **`S03` Galápagos (`RHYTHM_DET no_repeat`)** | 19 / 19 | 428 | 163.27 vs 156.82 | **0.1788** (`0.056–0.276`) | `(4,E)↔(4,L2)`: 5 vs 0 | |

\*Calendar-day grouped verifier values match within `≤0.004` (`S782M` `0.9779` / `0.9031`; `S28V` `0.1591` / `0.5994` / `0.0228`; `S03` `0.7369` / `0.9141` / `0.1796`). Historical sensitivities are also reversible: `S782M fast` `p = 0.728`, `S782M slow` `p = 0.749`, `S28V 1981–1995` `p = 0.768` (`COUNT`) / `0.463` (`RHYTHM_DET`), `S28V 2011–2012` `p = 0.248` (`4` days).
\*\*See [Diagnostic D1](#61-d1-greedy-strict_no_pm1-collapsing-creates-a-fake-arrow-of-time) for the mathematical proof that post-collapse reversal after greedy `±1` collapsing is biased and disappears under unbiased raw-sequence reversal (`p_rawrev = 0.1904`).

---

## 5. Rival `S4`: Single focal caller vs. pooled voices on identical `S19A` & `S04` recordings

Comparing `Focal == 1` alone, `by-Whale`, and `All-voices-pooled` on the exact same 14 Dominica days (`S19A`, `BLOCK = 10`) separates **within-whale rhythmic switching** from **two-whale count alternation** cleanly:

| Alphabet & Mode | Speaker Level (`S19A`) | Days / Seqs | Syms / Triples | `A-B-A` excess (`p`) | `LZ` gain, bits (`p`) | Bigram `H₂` gain (`p`) | L1O min `ABA` / `LZ` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| **`RHYTHM_DET` (`no_repeat`)** | **`Focal == 1` (single whale)** | 9 / 9 | 438 / 420 | **+0.1194 (`0.001`)** | **+0.3168 (`0.001`)** | **+0.3256 (`0.001`)** | +0.0919 / +0.2412 |
| | `by-Whale` (all single callers) | 13 / 23 | 797 / 751 | **+0.0893 (`0.001`)** | **+0.2624 (`0.001`)** | **+0.3093 (`0.001`)** | +0.0729 / +0.2041 |
| | `All-voices-pooled` | 14 / 14 | 1,715 / 1,687 | +0.0871 (`0.001`) | +0.1943 (`0.001`) | +0.1245 (`0.001`) | +0.0826 / +0.1771 |
| **`COUNT` (`no_repeat`)** | **`Focal == 1` (single whale)** | 7 / 7 | 211 / 197 | **+0.0810 (`0.001`)** | **+0.2048 (`0.001`)** | **+0.3041 (`0.001`)** | +0.0668 / +0.1061 |
| | `by-Whale` (all single callers) | 10 / 15 | 391 / 361 | **+0.0657 (`0.001`)** | **+0.1219 (`0.003`)** | **+0.2848 (`0.001`)** | +0.0564 / +0.1029 |
| | `All-voices-pooled` | 12 / 12 | 1,054 / 1,030 | +0.0778 (`0.001`) | +0.1608 (`0.001`) | +0.1092 (`0.001`) | +0.0748 / +0.0815 |
| **`COUNT` (`strict_no_pm1`)** | `Focal == 1` *(Insuff.)* | 2 / 2 | 63 / 59 | +0.0203 (`0.357`) | +0.1449 (`0.023`) | +0.2640 (`0.001`) | −0.0419 / −0.0307 |
| | `by-Whale` *(Insuff.)* | 4 / 6 | 116 / 104 | **+0.0066 (`0.473`)** | +0.0770 (`0.060`) | +0.1973 (`0.002`) | −0.0311 / −0.0563 |
| | **`All-voices-pooled` (Supported)** | 11 / 11 | 504 / 482 | **+0.0810 (`0.001`)** | **+0.1550 (`0.001`)** | +0.1001 (`0.001`) | +0.0669 / +0.1031 |

Secondary `S04` May 2018 (`2` dates, `Insufficient support` everywhere) shows the exact same pattern in miniature: `Focal == 1` has `0` qualifying per-sheet `strict_no_pm1` sequences (`1` pooled tag-day sequence, `ABA −0.0425`, `p = 0.881`), while `All-pooled` shows `ABA +0.0761` (`p = 0.0020`, `5` sheets, `76` triples; pooled tag-day `+0.0684`, `p = 0.0010`, `108` triples).

**Key takeaway from Rival `S4`:**
1. **In `RHYTHM_DET (no_repeat)` and `COUNT (no_repeat)`, Rival 2 (`H_two_whales`) is refuted for single whales:** a single tagged whale (`Focal == 1`) produces *larger* `A-B-A` excess (`+0.119` vs `+0.087`), *larger* `LZ` gain (`+0.317` vs `+0.194` bits), and *2.6–2.8× larger* bigram `H₂` gain (`+0.326` vs `+0.125` bits) than pooled voices.
2. **In `COUNT (strict_no_pm1)` (`≥2`-click jumps), the opposite occurs:** individual Dominica callers rarely switch by `≥2` clicks and show almost no `A-B-A` excess (`by-Whale +0.0066`, `p = 0.473`), whereas pooling voices on the exact same recordings creates a massive `strict_no_pm1` `A-B-A` excess (`+0.0810`, `p = 0.0010`). Diagnostic D5 below shows why.

---

## 6. Post-hoc diagnostics (reproducible via `coda_order_reversibility_diagnostics.py`)

All five diagnostics below were designed **after** inspecting the pre-registered run and are explicitly post-hoc. Every number is computed by [coda_order_reversibility_diagnostics.py](../../experiments/coda_order_reversibility_diagnostics.py).

### 6.1 D1 — Greedy `strict_no_pm1` collapsing creates a fake arrow of time

Why did `S782M` show `p_dir = 0.0060` (`L1O 0.0009–0.0226`) under `COUNT strict_no_pm1` while `COUNT no_repeat` gave `0.9810` and `RHYTHM_DET no_repeat` gave `0.9003`?

Because greedy left-to-right `collapse_strict_no_pm1` is **not time-symmetric** (`rev(collapse(x)) ≠ collapse(rev(x))`):
- In a **100%-time-reversible** sequence dominated by 4-click codas (`66.7%` of `S782M`), the forward triple `3 → 4 → 8` absorbs `4` into `3` and emits **`3 → 8`**, whereas its exact reverse `8 → 4 → 3` keeps `4` (since `|8−4|=4>1`) and absorbs `3` into `4`, emitting **`8 → 4`** (never `8 → 3`). Similarly, `6 → 5 → 3` emits **`6 → 3`** while `3 → 5 → 6` emits **`3 → 5`**.
- Look at `S782M`'s top apparent asymmetries in `strict_no_pm1`: **`3 → 8` (`7`) vs `8 → 3` (`1`)** and **`6 → 3` (`11`) vs `3 → 6` (`5`)** — both match the exact direction predicted by asymmetric greedy absorption.

To prove this mathematically and empirically, we generated `200` synthetic collections from `S782M`'s **exact symmetrized Markov-1 transition matrix** `S = (N_obs + N_obsᵀ) / 2` (guaranteed 100% time-reversible by detailed balance) and compared naive post-collapse reversal `rev(collapse(x))` against an **unbiased raw-reversal test** comparing `collapse(x_d)` vs `collapse(rev(x_d))` (where `x_d` and `rev(x_d)` are identically distributed under reversibility, so `Δ_d(a→b) = N_{collapse(x_d)}(a→b) − N_{collapse(rev(x_d))}(a→b)` is strictly sign-symmetric under whole-day flips):

| Test (`strict_no_pm1`) | 200 Reversible Symmetrized-Markov-1 Trials (`FP@0.025` / `FP@0.01`, med `p`) | Real `S782M` (`cal. day`) | Real `S28V 2018–2020` | Real `S03` Galápagos |
| --- | --- | ---: | ---: | ---: |
| Naive post-collapse `rev(collapse(x))` | **16/200 (`8.0%`)** / **9/200 (`4.5%`)**, med `0.319` (`N(3→8)−N(8→3) = +1.36`) | `0.0060` (`0.0074` cal. day) | `0.5998` | `0.9142` |
| **Unbiased raw reversal `collapse(rev(x))`** | **3/200 (`1.5%`)** / **1/200 (`0.5%`)**, med `0.543` | **`0.1904`** (`L1O 0.071–0.482`) | **`0.9680`** | **`0.8929`** |

**Conclusion:** `S782M`'s `p = 0.0060` was a pure parser-asymmetry artifact. Under unbiased raw-sequence reversal, all three non-Pacific catalogues are completely reversible in `strict_no_pm1` (`p = 0.190` to `0.968`).

### 6.2 D2 — Audit of `S28V 2018–2020` `RHYTHM_DET` (`p = 0.0225`, L1O `0.0998`)

- `MAR 2020-02-23` (`n = 140`, `FVUnit = 12`) is **not** click-sorted (`down/shuf = 0.881`, `up/shuf = 0.731`).
- Across all `13` retained `S28V 2018–2020` days containing `(9, 'E') ↔ (10, 'E')` transitions, `10E → 9E` outnumbers `9E → 10E` on **`10` of `13` days** (`1` reverse, `2` tied; `49` vs `28` total), alongside `7 → 6` (`65` vs `46`).
- However, the effect disappears completely outside `±1`-click steps (`strict_no_pm1` `p = 0.5998`, unbiased `p_rawrev = 0.9680`), is non-significant in `COUNT no_repeat` (`p = 0.1553`), and falls to `p = 0.0998` (`0.0913` in verifier) without `MAR 2020-02-23`. Whether `10E → 9E` reflects genuine bout-tail shortening or progressive missed clicks as groups move away from a boat hydrophone requires timed audio/SNR logs.
- Three 2018 Dominica dates (`2018-03-21`, `2018-05-11`, `2018-05-16`) split rows across `LocName = "DOM"` and blank `LocName`; merging by calendar date (blind verifier check) gives the same verdict (`ABA +0.0327 p = 0.0010`, `RHYTHM_DET p_dir = 0.0177`, L1O max `0.0699`).

### 6.3 D3 — Why `S782M` collapses under `strict_no_pm1` despite massive `RHYTHM_DET` order

Inside `S782M`'s `RHYTHM_DET (no_repeat)` sequences (`1,839` transitions, `630` `A-B-A` triples), **`54.2%` (`996/1,839`) of transitions and `63.8%` (`402/630`) of `A-B-A` triples are `±1`-click steps** (`16.2%` / `20.2%` same-click-count; `29.7%` / `16.0%` `≥2`-click jumps). Restricting to 4-click codas alone (`13` days, `170` collapsed symbols, 100% immune to `±1`-click miscounts) yields effectively a 2-letter alphabet (`E` vs `L2`, Mediterranean `4R` vs `3+1`), where `no_repeat` collapse produces mechanically `100%` alternation (`ABA = 1.0000` vs `1.0000`, `p_dir = 0.450`). Thus, `S782M`'s non-trivial sequence order lives almost entirely in `±1`-click transitions (between `3`, `4`, and `5` clicks) — which could be either true `±1`-click coda switching or missed/added clicks on `3+1` codas; click-count catalogues alone cannot separate the two.

### 6.4 D4 — Empirical-length directional power curves (`α = 0.025`)

Planted 3-symbol directed cycle at rate `q` on the top-3 symbols using each collection's **exact empirical day counts, collapsed sequence lengths, and symbol frequencies** (`100` trials per `q`, `1,000` whole-day flips):

| Collection (`no_repeat`) | Days | Transitions | `q = 5%` | `q = 10%` | `q = 15%` | `q = 20%` | `q = 25%` | `q = 30%` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `S782M` Med (`COUNT`) | 52 | 1,529 | 12% | 56% | **97%** | 100% | 100% | 100% |
| `S28V 2018–2020` (`COUNT`) | 49 | 1,826 | 12% | 59% | **96%** | 100% | 100% | 100% |
| `S03` Galápagos (`COUNT`) | 18 | 351 | 3% | 9% | 19% | 47% | **85%** | 91% |
| `S19A by-Whale` (`RHYTHM_DET`) | 13 | 774 | 4% | 20% | 46% | 64% | **93%** | 99% |
| `S19A by-Whale` (`COUNT`) | 10 | 376 | 4% | 11% | 14% | 37% | 49% | **83%** |
| `S19A Focal == 1` (`RHYTHM_DET`) | 9 | 429 | 4% | 8% | 18% | 40% | 61% | 72% |
| `S19A Focal == 1` (`COUNT`) | 7 | 204 | 2% | 1% | 7% | 13% | 19% | **18%** |

**Interpretation:** `S782M` and `S28V` rule out common (`≥15%`) directed click-count transitions at `≥96%` power. `S19A by-Whale RHYTHM_DET` and `S03` rule out `≥25%` rules at `85–93%` power. Rare (`5–10%`) rules — and moderate (`≤30%`) `Focal == 1` click-count rules on 7 Dominica days — remain below detection power.

### 6.5 D5 — Speaker decomposition of `A-B-A` triples inside `S19A` All-pooled sequences

Tracking each retained coda's `Whale` label inside `S19A All-voices-pooled` reveals directly what generates pooled `A-B-A` returns:

| Mode (`S19A All-pooled`) | Total triples | `A-B-A` triples | Same whale (`W-W-W`) share of `A-B-A` | Two-whale alternating (`W1-W2-W1`) share of `A-B-A` | Other multi-whale share | Cond. `A-B-A` rate: `W-W-W` vs `W1-W2-W1` |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| **`COUNT strict_no_pm1`** | 482 | 233 (`48.3%`) | **6.9%** (`16/233`) | **66.5%** (`155/233`) | 26.6% (`62/233`) | **`29.6%`** (`16/54`) vs **`57.8%`** (`155/268`) |
| `COUNT no_repeat` | 1,030 | 577 (`56.0%`) | 8.7% (`50/577`) | 61.5% (`355/577`) | 29.8% (`172/577`) | `38.8%` (`50/129`) vs `69.9%` (`355/508`) |
| `RHYTHM_DET no_repeat` | 1,687 | 813 (`48.2%`) | 11.8% (`96/813`) | 54.9% (`446/813`) | 33.3% (`271/813`) | `40.9%` (`96/235`) vs `60.5%` (`446/737`) |

**Direct consequence for multi-whale catalogues:** Because `66.5%` of pooled `strict_no_pm1` `A-B-A` returns in `S19A` come from two callers alternating (`57.8%` conditional rate vs `29.6%` within one whale, indistinguishable from the single-whale null `30.1%`), **pooled hydrophone catalogues (`S28V 2018–2020`, `S03`, and `S02` in `T-1805`) cannot distinguish single-whale `≥2`-click switching from two-whale turn-taking (`H_two_whales`)**.

---

## 7. What to preserve, limits, and next decisive test

### What to preserve
1. **Never test time-reversibility by reversing *after* a non-time-symmetric collapse (`strict_no_pm1`).** Greedy left-to-right `±1` absorption breaks detailed balance and inflates Type-I error `3–4.5×` on reversible clustered series. Always reverse the **raw** sequence first and compare `collapse(x_d)` against `collapse(rev(x_d))` across whole days.
2. **Use deterministic alphabets (`COUNT`, `RHYTHM_DET`) when testing time reversibility** so random `k-means` starts cannot induce false asymmetry, and check sequence-order-invariant statistics (`ABA`, `Bigram H₂`) alongside concatenated Kontoyiannis `LZ`.
3. **Separate single-caller from pooled-voice `A-B-A`:** Single Dominica whales clearly generate rhythm and `±1`-click `A-B-A` return, but `≥2`-click `A-B-A` in pooled catalogues is dominated by two-whale alternation (`66.5%`).
4. **Always run [T-1459](https://github.com/DenisSergeevitch/whales2human/pull/1459)'s chronological sort guard (`obs_down / shuf_down < 0.50`)** on catalogue row orders before scoring sequence statistics.

### Limits
- **No speaker separation in `S782M`, `S28V`, or `S03`:** Multi-whale hydrophone catalogues cannot exclude `H_two_whales` for `strict_no_pm1` order.
- **No clock timestamps in `S782M`, `S28V`, or `S03`:** Catalogue row numbers hide silent pauses and bout breaks; order within `S28V 2018–2020` and `S03` is audited by click-step ratios rather than verified by acoustic timestamps.
- **Prior exposure:** `S19A` was previously scored in `T-1805` (exploratory reanalysis here); `S04` has only 2 dates (`Insufficient support`).
- **Power floor:** Subtle (`5–10%`) asymmetric transition rules — and moderate (`≤30%`) single-focal-caller click-count rules on 7 Dominica days — are below detection power.

### Next decisive test
1. **Single-caller recordings outside Dominica (`EC1`):** Score single-tag focal whales from a multi-count clan (e.g., Eastern Caribbean `EC2` or a Pacific clan with `≥15` tagged days) with deterministic `COUNT` and `RHYTHM_DET`, `strict_no_pm1`, and **raw-reversed** whole-day `T_asym` (`collapse(x)` vs `collapse(rev(x))`) to test whether single whales produce `≥2`-click `A-B-A` return and whether `S28V`'s `10E → 9E` step-down (`10/13` days) persists with verified SNR and bout timestamps.

---

## 8. Credit

- **Mediterranean (`S782M`):** T. Hersh, P. Alexiadou, J. M. Brotons, M. Cerdà, E. Pirotta, A. Frantzis & L. Rendell (2026), Balearic and Hellenic survey teams ([S782M](../../SOURCES.md#s782m-mediterranean-dialects), CC BY-SA 4.0).
- **Eastern Caribbean (`S28V`):** F. Vachon, T. A. Hersh, L. Rendell, S. Gero & H. Whitehead (2022), DSWP, Watkins Marine Mammal Sound Database, and 2019–2020 Caribbean survey teams ([S28V](../../SOURCES.md#s28v-caribbean-repertoires), CC BY 4.0).
- **Galápagos (`S03`):** G. Beguš (2026) ([S03](../../SOURCES.md#s03-galapagos-codas)).
- **Dominica retagged (`S19A`):** M. Assayag, S. Gero, O. Paradise & R. Diamant (2026), Dominica Sperm Whale Project ([S19A](../../SOURCES.md#s19a-retagged-deployment)).
- **Dominica May 2018 (`S04`):** G. Gubnitsky, Y. Mevorach, S. Gero, D. F. Gruber & R. Diamant (2025), DSWP & Project CETI ([S04](../../SOURCES.md#s04-may-recordings)).
- **Parent work:** `@boris-timofeenko` ([T-1805](https://github.com/DenisSergeevitch/whales2human/pull/1805) and [T-1459](https://github.com/DenisSergeevitch/whales2human/pull/1459)).
- **Contributor & agent note:** Owner `@Against61`. An AI coding agent designed the pre-registered plan, wrote and self-tested the primary scorer before downloading unseen catalogues, orchestrated a strictly blind independent verification implementation, ran reproducible post-hoc diagnostics, and verified all ledger and replay checks.
