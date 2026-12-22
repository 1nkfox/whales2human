# T-268 · When one whale changes coda type, does the next whale change too?

**Retire this cue.** Corrected after review: equal-date gain **−0.00114** on seven development dates (positive on 1/7), p = 0.6054 for a shuffled cue and 0.6993 for a rotated one, against the series threshold 0.0024. Six later dates: +0.00049 (5/6).

[@yesetsissenov](https://github.com/yesetsissenov) · [PR #268](https://github.com/DenisSergeevitch/whales2human/pull/268) · [Frozen plan](../../experiments/switch-contagion-plan.md) · [Replay](../../experiments/README.md#t-268) · Series of 21 tests after [T-240](https://github.com/DenisSergeevitch/whales2human/pull/240)

## The idea

Changing type could prompt a listener to change too, as in a shift of topic. **Rival:** Each whale switches at its own rate, and switching happens in phases of the exchange that its own history already reflects.

- **Cue.** 1 if the cue's click count differs from the caller's previous coda within 60 s, else 0.
- **Outcome.** The recipient's reply has a different click count from the recipient's own last coda.
- Full definitions, baseline and decision rule are in the [frozen plan](../../experiments/switch-contagion-plan.md). The plan and code were committed before any outcome was computed. The code was corrected afterwards, as listed below.

## Corrected after review

The frozen score came first. Review then found errors, and the corrections below were made on 2026-12-22 **after the outcomes were known**. They can withdraw a claim but cannot confirm one. The [frozen report](https://github.com/DenisSergeevitch/whales2human/blob/becdd5df0ee0e8325c583dd83b4e3388d9838237/theories/failed/switch-contagion.md) and [frozen code](https://github.com/DenisSergeevitch/whales2human/blob/becdd5df0ee0e8325c583dd83b4e3388d9838237/experiments/switch_contagion.py) stay available.

- **Overlapping codas.** The plan excludes cues with another role calling during them. The code missed codas that began before the cue and ended inside it. All overlaps are now excluded, in this script and in the recount, which had repeated the error.
- **Cohort.** The plan asks for valid gaps on the cue only. The code also dropped replies and histories shorter than three clicks, although only their click counts are used. They are now kept.
- **Second control.** Each caller's cue sequence is also rotated within its own recording. This keeps recording, role and serial dependence, which the shuffle breaks. Support now needs both.
- **Power claim withdrawn.** The planted-effect check treated outcomes that share the same later onset as independent and reused one cutoff for every simulated data set. It cannot support a detection rate, so `--power` and its numbers are removed. A failure here does not exclude a modest effect.
- **Missing link.** The frozen plan points to a report on the first test of this series that is not in this tree. That test is [PR #240](https://github.com/DenisSergeevitch/whales2human/pull/240). Together with the twenty plans it makes the 21 tests behind the threshold of 0.05/21. The plan itself is unchanged.

| Score | Cases | Gain | Dates better | Coefficient | Shuffle p | Rotation p | Later dates | Verdict |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Frozen, 2026-12-20 | 940 | −0.00107 | 1/7 | +0.0125 | 0.7522 | not run | +0.00005 (6/6) | fail |
| **Corrected, 2026-12-22** | 518 | −0.00114 | 1/7 | +0.0660 | 0.6054 | 0.6993 | +0.00049 (5/6) | fail |
| Corrected, baseline knows when the recording's marks began | 518 | −0.00150 | 1/7 | +0.0666 | 0.6324 | not run | not run | sensitivity |

## Result

Data: [Sharma et al. dialogue table](../../SOURCES.md#s01-dominica-dialogues). Development counts: `{'calls': 2491, 'eligible': 518, 'no caller history': 43, 'no recipient history': 132, 'no reply within 10 s': 569, 'other voice already calling': 1222, 'short or invalid gaps': 7}`. Later counts: `{'calls': 592, 'eligible': 149, 'no caller history': 14, 'no recipient history': 32, 'no reply within 10 s': 168, 'other voice already calling': 228, 'short or invalid gaps': 1}`.

| Tag | Date | Cases | Outcome = 1 | Baseline error | With cue | Gain |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| sw106a | 2014-04-16 | 23 | 17 | 0.20095 | 0.20285 | −0.00190 |
| sw114b | 2014-04-24 | 9 | 0 | 0.01263 | 0.01245 | +0.00018 |
| sw119a | 2014-04-29 | 6 | 2 | 0.17189 | 0.17297 | −0.00109 |
| sw061b | 2015-03-02 | 312 | 89 | 0.28768 | 0.29203 | −0.00435 |
| sw078a | 2015-03-19 | 44 | 5 | 0.12541 | 0.12564 | −0.00023 |
| sw085a | 2015-03-26 | 83 | 19 | 0.11995 | 0.12054 | −0.00059 |
| sw090a | 2015-03-31 | 41 | 2 | 0.07727 | 0.07727 | −0.00000 |
| sw091b | later | 38 | 2 | 0.03165 | 0.03163 | +0.00002 |
| sw097a | later | 8 | 0 | 0.00698 | 0.00702 | −0.00004 |
| sw100b | later | 48 | 15 | 0.19710 | 0.19582 | +0.00128 |
| sw115b | later | 12 | 3 | 0.21502 | 0.21392 | +0.00110 |
| sw133b | later | 32 | 8 | 0.10282 | 0.10240 | +0.00041 |
| sw134a | later | 11 | 3 | 0.23794 | 0.23779 | +0.00015 |

- **Equal-date gain** −0.00114, positive on 1/7 development dates. Dropping each date gives −0.00136 to −0.00060.
- **Shuffled cue** (1,000 permutations within date and stratum): median −0.00082, 95th percentile +0.00323. p = 0.6054.
- **Rotated cue** (1,000 rotations within recording and caller): median −0.00071, 95th percentile +0.00137. p = 0.6993.
- **Pooled coefficient** +0.0660 (expected positive).
- **Later dates** (reuse check): +0.00049, positive on 5/6.

**Reading.** Knowing that the caller changed click count did not improve the forecast of a change by the recipient. This is a statement about the forecast, not about cause. The cue and outcome are the exact complements of #266 (`steady-caller`), which was closed for that reason.

## Individual cases

Held-out cases where adding the cue changed the loss most, at most one per date. Rows count the header as 1. Negative means a better forecast. Every role is a local label, so which animal called, and whether it heard the cue, is unresolved in all of them.

| Cue | Row | Reply row | Tag, role, clicks | Cue value | Outcome | Baseline loss | With cue | Change |
| --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| hurt | 164 | 166 | sw061b, role 2, 4 | +1.000 | 0 | 0.2501 | 0.5798 | +0.3297 |
| hurt | 1758 | 1760 | sw085a, role 1, 7 | +1.000 | 1 | 0.4277 | 0.4486 | +0.0209 |
| hurt | 3210 | 3213 | sw106a, role 1, 4 | +1.000 | 1 | 0.4578 | 0.4753 | +0.0175 |
| helped | 1151 | 1153 | sw061b, role 2, 5 | +1.000 | 1 | 0.7926 | 0.5586 | −0.2340 |
| helped | 3138 | 3139 | sw106a, role 2, 5 | +1.000 | 0 | 0.6920 | 0.6737 | −0.0183 |
| helped | 1686 | 1688 | sw085a, role 1, 6 | +1.000 | 0 | 0.6874 | 0.6747 | −0.0127 |

## Independent check

[switch_contagion_check.py](../../experiments/switch_contagion_check.py) is a standard-library recount. A separate agent wrote it from the plan text alone, without seeing this code. After the corrections it reproduces the case and outcome totals on the development and later dates. It repeats the arithmetic on the same recordings and is not a replication. Both versions once shared the overlap error, so their agreement had not exposed it.

## What this cannot settle

Roles are local labels, not identified animals. The partial annotation cannot prove silence, so a missing start may be an unmarked one. Click count stands in for rhythm type. The seven development dates have been reused by many studies, and the six later dates are spent. The outcome is conditional on a reply within 10 s, so it describes replies that happened, not whether one happens. This is one of 21 tests by one owner on the same data. Treat any nominal success as a lead for new recordings, not as a finding.

## Next decisive test

Freeze the corrected rule and score it once on independent encounters with localized, fully marked voices. For reply tests, include the shared tempo or activity of the preceding minute in the baseline.
