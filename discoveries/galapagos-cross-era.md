# Galápagos coda structure across 36 years and two annotation teams

**Track T-201** · owner @Serouce · [PR #201](https://github.com/DenisSergeevitch/whales2human/pull/201)
Context: [W01](closing.md) and the Pacific ceiling qualifications
[#184](https://github.com/DenisSergeevitch/whales2human/pull/184) /
[#193](https://github.com/DenisSergeevitch/whales2human/pull/193). Sources:
[S02](../SOURCES.md#s02-pacific-codas) Galápagos (`GAL`) 1978–2014 (Hersh et al.) and
[S03](../SOURCES.md#s03-galapagos-codas) Galápagos 2023 (Beguš) — never compared here.

## One sentence

The Galápagos **short-coda structure** that makes W01 ceiling-dominated is a stable
regional signature across 36 years and two annotation teams; the independent 2023
sample (S03) is somewhat shorter and faster-opening but lies **within the S02 clan
envelope**, so its differences are consistent with clan composition rather than a
required temporal shift.

## Why this matters

#184/#193 showed the Pacific W01 advantage is largely a counting ceiling on ≤11-click
codas, and that PALI's Galápagos gain is ceiling-driven. That rests on Galápagos
codas being short. This page asks whether that short-coda structure is stable across
decades and teams, using the independent S03 collection, and applies the unchanged
W01 rule to both eras.

## What was done

Compare all S02 `GAL` rows (10,959 codas, 7 clans, 1978–2014) with all S03 rows (687
codas, 23 dates, 2023). Length = positive-ICI count + 1 (trailing zeros stripped, as
in closing.py). Opening pace = median first gap. The W01 rule is **unchanged**.
Uncertainty resamples recording dates within each collection. Neither table has
individual identity; **no recipient, hearing or meaning claimed**. Both collections
are reused elsewhere, so this is an **exploratory reanalysis, not replication**.

## Results

| Group | n | Median clicks | Mean | ≤5 | ≤7 | ≥9 | Median gap1 (ms) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **S02 GAL** | 10959 | 6 | 6.20 | 0.457 | 0.749 | 0.136 | 195.3 |
| REG | 3813 | 7 | 6.93 | 0.316 | 0.645 | 0.179 | 207.0 |
| PO | 1865 | 6 | 6.43 | 0.397 | 0.751 | 0.108 | 204.0 |
| PALI | 1860 | 5 | 5.99 | 0.520 | 0.767 | 0.138 | 113.7 |
| SH | 1135 | 5 | 5.20 | 0.656 | 0.836 | 0.109 | 137.2 |
| SI | 903 | 4 | 5.23 | 0.672 | 0.896 | 0.086 | 251.0 |
| FP | 659 | 5 | 5.34 | 0.508 | 0.938 | 0.042 | 218.5 |
| RI | 418 | 4 | 5.29 | 0.677 | 0.773 | 0.156 | 65.2 |
| **S03** | 687 | 5 | 5.24 | 0.699 | 0.876 | 0.083 | 114.4 |

### Gate 1 — short-coda signature stable

Both collections have median ≤ 7 clicks and ≥9-click fraction ≤ 0.20. The regional
short-coda structure underlying #184/#193 holds in both eras. **Pass.**

### Gate 2 — S03 within the clan envelope (primary)

S03 median 5 ∈ [4, 7]; ≥9 fraction 0.083 ∈ [0.042, 0.179]; median gap1 114.4 ms ∈
[65.2, 251.0]. All three within the seven-clan range → **consistent with clan mix**.
S03's gap1 (114.4 ms) is strikingly close to PALI (113.7 ms), and its length profile
matches the shorter clans (PALI/SH/FP median 5); S03 may be dominated by a
PALI/SH-like repertoire, but **S03 carries no clan label**, so this is suggestive,
not an assignment.

### Gate 3 — difference from pooled S02 GAL

Date-bootstrap S03 − S02GAL: median clicks −1.0, 95% CI [−1.00, +0.00] (touches 0);
≥9 fraction −0.053, 95% CI **[−0.088, −0.018]** (excludes 0). S03 has a genuinely
thinner long-coda tail than pooled S02 GAL — consistent with a mix skewed toward
shorter clans (pooled S02 GAL includes REG, ≥9 fraction 0.179).

### Gate 4 — W01 ceiling cross-era (unchanged rule)

| Collection | Eligible | Issued | Within two | ≤11 ceiling pool |
| --- | ---: | ---: | ---: | ---: |
| S02 GAL | 164 | 121 | 113/121 | 122/164 (**74.4%**) |
| S03 | 18 | 13 | 10/13 | 13/18 (**72.2%**) |

The ≤11-click ceiling pool is ~72–74% of W01-eligible codas in **both** eras/teams.
The ceiling confound is a stable regional feature, not an annotation artifact of one
team. S03 within-two 10/13 reproduces the launch `closing.py --galapagos` exactly.

## What this changes, and what it does not

- **Supports #184/#193.** The short-coda structure that drives the Pacific ceiling is
  stable across 36 years and two teams, and the ceiling pool share is similar in both
  eras. This strengthens the interpretation of the ceiling as a regional repertoire
  feature.
- **No temporal-shift claim.** S03 is within the clan envelope; the differences are
  consistent with clan composition. A descriptive comparison cannot separate era,
  clan mix, annotation convention and equipment.
- **No new discovery about meaning.** Caller-association structure only; no recipient,
  word or translation claimed. S03 is small (18 W01-eligible) and one collection.

## Strongest remaining rivals

S03 has no clan label, so clan mix cannot be confirmed; annotation boundary
convention (Beguš automated vs Hersh), recording equipment and era are confounded.
The thinner S03 long-coda tail could be annotation splitting ([T03](../theories/current/endings.md))
rather than repertoire. Confirmation needs clan-labelled, independently annotated
Galápagos recordings.

## Reproduce

Inputs outside the checkout; standard library only; SHA-256 checked. See
[experiments/README.md](../experiments/README.md#galapagos-cross-era).

```sh
python3 -I experiments/galapagos_cross_era.py --pacific "$D/S02/pacific_coda_data.csv" \
    --galapagos "$D/S03/codasp.galapagos.20260423.csv" \
    --csv experiments/galapagos-cross-era-by-group.csv --boot 10000 --seed 201
python3 -I experiments/galapagos_cross_era_check.py --pacific "$D/S02/pacific_coda_data.csv" \
    --galapagos "$D/S03/codasp.galapagos.20260423.csv"
```

The first prints `Gate 1 ... True`, `frozen verdict: consistent with clan mix`, the
date-bootstrap intervals and the W01 ceiling shares (74.4% / 72.2%). The second
prints `OK: independent recount agrees on every decisive count.`
