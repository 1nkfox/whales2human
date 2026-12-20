# W01 qualification · The clan difference is a coda-length-mix difference

**Track T-193** · parent [W01](closing.md) · owner @Serouce · [PR #193](https://github.com/DenisSergeevitch/whales2human/pull/193)
Synthesizes [#46](https://github.com/DenisSergeevitch/whales2human/pull/46) (W01 by
clan) and [#184](https://github.com/DenisSergeevitch/whales2human/pull/184) (pooled
Pacific length decomposition); related [#93](https://github.com/DenisSergeevitch/whales2human/pull/93)
(ceiling algebra).

## One sentence

The W01 "dialect-specific" clan difference is mechanistically a **coda-length-mix
difference**: PALI's entire matched advantage is the ≤11-click counting ceiling
(it exactly ties peers on ≥12-click codas), while SH carries a genuine — though
underpowered — long-coda ending signal.

## Why this matters

[#46](https://github.com/DenisSergeevitch/whales2human/pull/46) found W01 beats
same-clan peers in PALI (84/84 vs 74.00) and SH (13/17 vs 5.83) but ties in RI
(17/18 vs 17.00), and labelled this "dialect-specific" (with an RI ceiling
caveat). [#184](https://github.com/DenisSergeevitch/whales2human/pull/184) found
that, pooled across the Pacific, 85% of the advantage is the structural ceiling on
≤11-click codas. Neither asked whether the **clan difference itself** is a
length-mix difference. This page decomposes each clan's #46 row by forecast length.

## What was done

The W01 rule and launch matching are **unchanged** (same clan, same date, up to
three peers at the trigger click number, elapsed within 100 ms, pace within 10 ms).
For each clan the matched advantage is split by the **forecast's** length class:
≤11 clicks (ceiling-trivial, guaranteed hit) vs ≥12 clicks (could fail). This
cleanly partitions each clan's #46 total. [S02](../SOURCES.md#s02-pacific-codas)
Pacific v2; every date already used by launch and #46, so this is an **exploratory
reanalysis, not replication**. Caller-association only; no recipient, hearing or
meaning claimed. Clan is a constant grouping key, never an outcome.

## Results

| Clan | Eligible | Within two | Trivial ≤11 O/n vs E (O−E) | Long ≥12 O/n vs E (O−E) | Verdict |
| --- | ---: | ---: | ---: | ---: | --- |
| **PALI** | 152 | 141/142 | 75/75 vs 65.00 (**+10.00**) | 9/9 vs 9.00 (**0.00**) | **ceiling-only** |
| **SH** | 68 | 42/51 | 8/8 vs 4.83 (+3.17) | 5/9 vs 1.00 (**+4.00**) | genuine long-coda signal |
| **RI** | 67 | 46/51 | 17/17 vs 16.00 (+1.00) | 0/1 vs 1.00 (−1.00) | inconclusive (1 long) |
| REG | 21 | 4/4 | 0/0 | 2/2 vs 1.33 (+0.67) | descriptive |
| FP | 16 | 14/15 | 2/2 vs 1.00 (+1.00) | 0/1 vs 1.00 (−1.00) | descriptive |
| unassigned | 30 | 21/22 | 3/3 vs 3.00 (0.00) | 2/2 vs 2.00 (0.00) | descriptive |

Each row's trivial + long reproduces the #46 total exactly (PALI 84/84 vs 74.00;
SH 13/17 vs 5.83; RI 17/18 vs 17.00), and the pooled sum reproduces #184
(123/129 vs 105.17; trivial +15.17, long +2.67).

### PALI is ceiling-only (decisive)

PALI's long-coda matched set is **9/9 vs 9.00 — an exact tie** on both dates that
have long matches (2000-08-05: 8/8 vs 8.00; 2000-08-06: 1/1 vs 1.00; both `ESP`).
Date-bootstrap 95% CI for the long O−E is **[0.00, 0.00]**. PALI's entire +10.00
advantage comes from the trivial class, concentrated in Galápagos 2013 short codas
(#46: PALI Galápagos 2013 42/42 vs 32.00). PALI has **no demonstrated long-coda
ending cue**: where a miss is possible, it does not beat peers.

### SH carries a genuine long-coda signal (suggestive, underpowered)

SH's long-coda matched set is 5/9 vs 1.00 (O−E **+4.00**), spread over Ogasawara
2007–2008 (2007-10-11 +2.00; 2008-09-23 +2.00; 2008-09-25 +1.00; 2007-10-15 0.00)
and `MID` 2013-05-22 (−1.00). It stays positive after removing the largest date
(O−E +2.00). The date-bootstrap 95% CI is **[−1.00, +9.00]** — it spans 0, so this
is **suggestive, not a confirmed effect**: only 9 long matched forecasts on 5
dates. The frozen gate passes on the point estimate and leave-one-out, but the
uncertainty forbids a strong claim.

## Robustness (descriptive; frozen gates unchanged)

- **Matching sensitivity** (elapsed 50–200 ms, pace 5–20 ms): PALI long O−E stays
  ≈0 at launch tolerances (0.00) and only +0.5…+1.83 at the loosest; SH long stays
  **+3.5…+6.7**. The PALI≈0 / SH>0 contrast is robust to the matching tolerances.
- **Independent recount** (`w01_clan_ceiling_check.py`, separate implementation)
  agrees on all 26 decisive counts, including the #46 per-clan totals and the #184
  pooled guard.

## What this changes, and what it does not

- **Qualifies #46's "dialect-specific" label.** The clan difference is largely a
  repertoire length-mix difference: PALI's advantage is the counting ceiling, not a
  stronger ending cue. SH is the clan with a genuine long-coda signal. This adds a
  mechanism to #46's description and extends #184's pooled ceiling finding to clans.
- **Does not withdraw W01 or #46.** All launch and #46 counts are reproduced
  exactly. No biological boundary, word, listener response or translation is
  claimed or ruled out.
- **SH is underpowered.** A confirmed SH long-coda effect needs more independent
  long-coda encounters with blind annotation ([T03](../theories/current/endings.md)).

## Strongest remaining rivals

Clan is confounded with region, era and annotation convention (#46): PALI's long
matches are all `ESP` 2000, SH's are Ogasawara 2007–2008 plus one `MID` 2013. The
length-mix mechanism is descriptive, not a proven biological cause. A reanalysis of
identical recordings cannot separate these from biology.

## Reproduce

Inputs outside the checkout; standard library only; SHA-256 checked. See
[experiments/README.md](../experiments/README.md#w01-clan-ceiling).

```sh
python3 -I experiments/w01_clan_ceiling.py --pacific "$D/S02/pacific_coda_data.csv" \
    --csv experiments/w01-clan-ceiling-by-date.csv --boot 10000 --seed 193
python3 -I experiments/w01_clan_ceiling_check.py --pacific "$D/S02/pacific_coda_data.csv"
```

The first prints `pooled guard PASS`, PALI `ceiling-only` (long 9/9 vs 9.00), SH
`genuine long-coda signal` (long 5/9 vs 1.00), RI `inconclusive`, and the
matching-sensitivity grid. The second prints `OK: independent recount agrees on
every decisive count.`
