# W01 qualification · Most of the Pacific ending advantage is a counting ceiling

**Track T-184** · parent [W01](closing.md) · owner @Serouce · [PR #184](https://github.com/DenisSergeevitch/whales2human/pull/184)
Related: [#93](https://github.com/DenisSergeevitch/whales2human/pull/93) (the ceiling algebra),
[#154](https://github.com/DenisSergeevitch/whales2human/pull/154) (setting sweep),
[#46](https://github.com/DenisSergeevitch/whales2human/pull/46) (clans).

## One sentence

In the main Pacific collection, **85% of the W01 matched ending advantage comes
from forecasts on codas of ≤11 clicks, where the ≤2 rule cannot miss**. On
≥12-click forecasts the Pacific matched remainder is +2.67, and the restricted
Pacific estimate is inconclusive. On the longer Dominica development rows the
matched result is **49/51 vs 30**; on the birth rows it is **71/75 vs 42.17**.
These are sample decompositions. Annotation effects stay open, and this
comparison does not test a regional difference.

## Why this matters

[W01](closing.md) predicts "at most two more clicks" once a rapid sequence slows
past 100 ms from click nine onward. [#93](https://github.com/DenisSergeevitch/whales2human/pull/93)
showed the trigger fires at click k ≥ 9, so any coda of length ≤ 11 has ≤ 2
clicks left **no matter what its gaps do**. The launch Pacific matched result
(123/129 vs 105.17 expected, O−E = +17.83) therefore mixes genuine forecasts with
trivial counting successes. This page quantifies that mix on the same recordings.

## What was done

The W01 rule is **unchanged** (opening, 100 ms trigger, two-click allowance,
launch matching). Two views are reported on three collections:
[S02](../SOURCES.md#s02-pacific-codas) Pacific v2,
[S01](../SOURCES.md#s01-dominica-dialogues) Dominica development, and
[S05](../SOURCES.md#s05-birth-encounter) the July 2023 birth encounter
(automatically annotated, one encounter):

1. **Restricted pool (primary, pre-registered):** eligible codas *and* peers both
   restricted to ≥12 clicks, so a miss is possible. Frozen gates in the
   [plan](../experiments/w01-long-plan.md).
2. **Decomposition (descriptive):** keep the full launch peer pool and split the
   matched advantage by the *forecast's* length class (≤11 vs ≥12). This cleanly
   partitions the launch row and shows where the advantage lives.

Every S02 date was already used by the launch Pacific result, so this is an
**exploratory reanalysis of the same recordings, not a biological replication**.
Caller-association timing only; S02 has no individual identity and no recipient,
hearing, intention or meaning is claimed.

## Results

### Pacific decomposition of the launch matched advantage (full peer pool)

| Forecast length | Matched O/n | Expected | O−E | Share of +17.83 |
| --- | ---: | ---: | ---: | ---: |
| ≤11 clicks (ceiling-trivial) | 105/105 | 89.83 | **+15.17** | **85%** |
| ≥12 clicks (could fail) | 18/24 | 15.33 | +2.67 | 15% |
| **Total (launch row)** | **123/129** | **105.17** | **+17.83** | 100% |

The 105 trivial forecasts are **all hits by arithmetic** (105/105). Their matched
peers are mostly other ≤11-click codas (also guaranteed hits, contributing nothing
to O−E); only **21% of the peer weight** comes from ≥12-click codas, and that
minority — which keeps going past the trigger about 69% of the time — produces the
entire +15.17. Removing the trivial forecasts leaves +2.67 on 24 long forecasts.

### Restricted pool (≥12 clicks, peers also ≥12)

| Sample | Eligible | Issued | Within two | Matched O/n vs E | O−E | Equal-date | Frozen verdict |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Pacific long | 96 | 63 | 46/63 | 18/22 vs 13.33 | +4.67 | 68.5% vs 51.9% (9 dates) | **inconclusive (underpowered, <30 matched)** |
| Pacific trivial ≤11 | 258 | 222 | 222/222 | 89/89 vs 89.00 | 0.00 | 100% vs 100% | ceiling-driven |
| Dominica dev long | 80 | 71 | 68/71 | 49/51 vs 30.00 | **+19.00** | 93.1% vs 59.1% (4 dates) | **not merely a ceiling** |
| Birth long | 87 | 83 | 78/83 | 71/75 vs 42.17 | **+28.83** | one encounter | **not merely a ceiling** |

The frozen label `not merely a ceiling` means only that those long-coda matched
rows clear the pre-registered numeric gates. It does not settle annotation
effects or a regional difference.

Dominica dev long survives leave-largest-date-out (O−E +5.50) with 4 dates up / 0
down. Its decomposition is long +19.00 vs trivial +0.33. The birth encounter is
mostly long codas (87 of 96 eligible are ≥12 clicks); its decomposition is long
**+28.83** vs trivial +1.00 (only one trivial matched forecast). The longer
Dominica development rows give **49/51 vs 30**; the birth rows give **71/75 vs
42.17**. Manual and automatic annotation can share a boundary convention, so
these two sample results leave annotation effects open. The birth row reproduces
the launch `closing.py --birth` (79/84, matched 72/76 vs 42.17).

### Forecasts with at least three clicks left

Among forecasts where ≥3 clicks could remain after the trigger (`len − k ≥ 3`,
an outcome-dependent descriptive subset), the ≤2 rule records **0/17** Pacific,
**0/3** Dominica development and **0/5** birth hits — **0/25** in total.
Selecting ≥3 clicks left selects exactly the misses under the ≤2 rule, so zero
hits in that subset is guaranteed by construction. These 25 cases are misses of
the W01 forecast. They do not support an inference about truncating
continuations.

## Counterexamples (Pacific long codas that ran ≥3 past the trigger)

From the date breakdown and [#46](https://github.com/DenisSergeevitch/whales2human/pull/46):
Ogasawara 2007-10-15 (16 clicks), 2008-09-23 (17), 2008-09-25 (23); `MID`
2013-05-22 (14); Galápagos 1985-04-16 (13, Rapid-Increasing) and 2013-04-10 (12,
Four-Point). The 2013-05-22 forecast is the one matched Pacific long case below
its peer expectation (0/1 vs 1.00).

## What this changes, and what it does not

- **Qualifies W01's Pacific interpretation.** The Pacific matched advantage is
  dominated by the structural ceiling, not by a demonstrated slowing cue on long
  codas. This is consistent with [#46](https://github.com/DenisSergeevitch/whales2human/pull/46)
  finding the residual Pacific gain concentrated in two field efforts, and with
  the weaker Pacific equal-date fraction (86.3% vs 70.8%).
- **Does not withdraw W01.** The longer Dominica development rows give 49/51 vs
  30 and the birth rows give 71/75 vs 42.17. Those are the observed matched
  results on those samples. Two annotation sources can share a boundary
  convention, so annotation effects remain open. The timing forecast still
  describes the annotations. No biological boundary, word, listener response or
  translation is claimed or ruled out.
- **Primary Pacific gate is inconclusive, not positive.** With only 22 matched
  long forecasts the restricted Pacific test cannot clear the frozen support
  floor. The decomposition is descriptive arithmetic on the launch rows. A
  regional difference is not claimed, because it was not tested.

## Robustness (descriptive; frozen gates unchanged)

[w01_long_robust.py](../experiments/w01_long_robust.py), 10,000 date resamples,
seed 184. Dates are the unit.

- **Ceiling algebra asserted:** 222/222 Pacific ≤11-click forecasts are hits; the
  earliest trigger fires at click 9. The confound is structural, not fitted.
- **Pacific long restricted O−E = +4.67**, date-bootstrap 95% CI **[−0.67, +10.33]**
  (spans 0 → underpowered). Leave-one-date-out range **[+2.67, +5.67]** — always
  positive but small, never clearing the frozen +5 support floor on its own.
- **Decomposition:** trivial O−E +15.17, 95% CI **[+3.33, +34.00]** (excludes 0);
  long O−E +2.67, 95% CI **[−4.00, +9.67]** (spans 0). Trivial share 85%.
- **Dominica dev long O−E = +19.00**, 95% CI **[+3.67, +42.00]** (excludes 0).
  This interval describes the same Dominica development dates.
- **Matching sensitivity:** across 36 settings (elapsed 50–200 ms, pace 5–20 ms,
  peer cap 1/3/5) the trivial share of the advantage stays **80–110%** and the
  trivial O−E stays strongly positive (+8 to +35); the long O−E stays small
  (−0.75 to +6.45) and turns negative at loose pace matching. The ceiling
  dominance is not an artifact of the launch matching tolerances.

## Strongest remaining rivals

Annotation boundary convention and coda-length mix per collection; clan, region
and era confounded (see [#46](https://github.com/DenisSergeevitch/whales2human/pull/46)).
A reanalysis of identical recordings cannot separate these from biology.
Confirmation needs independent encounters with blind annotation and continuous
post-ending coverage ([T03](../theories/current/endings.md)).

## Reproduce

Inputs outside the checkout; standard library only; SHA-256 checked. See
[experiments/README.md](../experiments/README.md#w01-long-codas).

```sh
python3 -I experiments/w01_long.py --pacific "$D/S02/pacific_coda_data.csv" \
    --dominica "$D/S01/sperm-whale-dialogues.csv" --birth "$D/S05/Haifa_annotations.csv" \
    --csv experiments/w01-long-by-date.csv
python3 -I experiments/w01_long_check.py --pacific "$D/S02/pacific_coda_data.csv" \
    --dominica "$D/S01/sperm-whale-dialogues.csv" --birth "$D/S05/Haifa_annotations.csv"
python3 -I experiments/w01_long_robust.py --pacific "$D/S02/pacific_coda_data.csv" \
    --dominica "$D/S01/sperm-whale-dialogues.csv" --boot 10000 --seed 184
```

The first prints `PRIMARY verdict: inconclusive (underpowered)`, the Pacific
decomposition `trivial_le11 ... O-E=+15.1667` / `long_ge12 ... O-E=+2.6667`, and the
birth decomposition `long_ge12 ... O-E=+28.8333`. The second prints `OK:
independent recount agrees on every decisive count.` The third prints the ceiling
algebra (222/222), the date-bootstrap intervals and the matching-sensitivity grid.
