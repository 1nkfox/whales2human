# T01 · Cross-export S01/S19A record correspondence

[Plan](cross-export-event-correspondence-plan.md) · [PR #2081](https://github.com/DenisSergeevitch/whales2human/pull/2081) · [Closest work: T01 / #1456](../theories/current/paired-descent-sources.md)

## Question

Can a row in S19A be resolved to the same **catalogue annotation row** in S01, and can the dialogue export provide a second exact row key? The answer concerns table records only. A shared catalogue key, recorder label or timestamp does not establish that two views contain the same physical sound, that distinct animals called, or that a biological pair was sampled independently.

## Scope and method

The frozen primary key was exact `(normalized day-first Date, integer codaNUM2018)` from S19A to S01 `DominicaCodas.csv`. The secondary bridge was exact trimmed `(REC, TsTo)` from S19A to the S01 dialogue table. Under rule 6, invalid keys are counted first, valid keys absent from the other table count as unmatched, and shared keys repeated on either side count as ambiguous. Only keys that occur once in each table can link. We compared integer `nClicks` and exact decimal `ICI1`–`ICI9` values on those links. Missing values and zero were distinct. The source dates normalize to 97 S01 coda dates and 14 S19A dates, all 14 of which occur in the S01 coda table. All groups are previously examined and exploratory.

Pinned inputs were S01 dialogue CSV, SHA-256 `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2` (3,840 rows); S01 `DominicaCodas.csv`, `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45` (8,719 rows); and S19A retag table, `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856` (3,933 rows). Both programs verify these hashes before reading. S01 is cited under its article's CC BY 4.0, but table-specific terms are not explicit. S19A's repository LICENSE and README name different licenses and no separate dataset license is stated. The scripts print aggregates only; source rows and record keys stay outside the repository.

## Result

| Bridge | Input rows | Unique key matches | Unmatched rows | Ambiguous rows | Matched rows with metadata differences |
| --- | ---: | ---: | ---: | ---: | ---: |
| S19A → S01 coda catalogue, composite date + coda number | 3,933 S19A; 8,719 S01 | 3,774 (95.96%) | 159 S19A; 4,945 S01 | 0 on either side | 41 of 3,774 |
| S19A → S01 dialogue, exact REC + timestamp | 3,933 S19A; 3,840 dialogue | 2,784 (70.79%) | 1,145 S19A; 1,052 dialogue | 4 rows on either side (two shared duplicate key groups) | 52 of 2,784 |

All rows had parseable keys. For the primary bridge, 3,733 of 3,774 key matches agreed on all compared click fields; there were 147 field disagreements over 41 rows. Counts by `nClicks`, `ICI1` through `ICI9`: `27, 4, 12, 27, 32, 25, 11, 5, 2, 2`. For the secondary bridge, 2,732 of 2,784 matched rows agreed on all compared fields; there were 213 field disagreements over 52 rows. Counts in the same order: `44, 3, 10, 17, 26, 33, 22, 20, 19, 19`.

The primary audit gives a high but incomplete catalogue-key correspondence. The 159 unmatched S19A rows and 41 metadata-disagreeing matches prevent a complete exact cross-export row crosswalk. The dialogue bridge is narrower: exact row keys resolve 2,784 S19A rows, but the dialogue file is partial, so unmatched rows are not evidence of silence or a missing sound. These counts reconcile source table rows; they do not establish acoustic source identity or independent biological events.

The pre-score plan described “seven repeated rows” in each table. Each table has seven duplicate key groups covering 14 rows. Two groups occur in both tables and account for four ambiguous rows in each. The five other groups on each side have keys absent from the opposite table and account for ten unmatched rows per side. The initial implementation applied duplication before absence, giving 1,135 unmatched S19A rows, 1,042 unmatched dialogue rows and 14 ambiguous rows per side. The replay reports these historical counts under `historical_duplicate_first`. Both orders yield 2,784 unique links and 52 links with metadata disagreements. [Review](https://github.com/DenisSergeevitch/whales2human/pull/2081#pullrequestreview-6478896626)

## Replay

From the repository root, with `D` holding the pinned files under `S01/` and `S19A/`:

```sh
python -I experiments/cross_export_event_correspondence.py --s01-dialogues "$D/S01/sperm-whale-dialogues.csv" --s01-codas "$D/S01/DominicaCodas.csv" --s19a-retag "$D/S19A/retag.csv"
python -I experiments/cross_export_event_correspondence_check.py --s01-dialogues "$D/S01/sperm-whale-dialogues.csv" --s01-codas "$D/S01/DominicaCodas.csv" --s19a-retag "$D/S19A/retag.csv"
```

The independent list/set implementation reproduced every aggregate, including the fieldwise mismatch counts, exactly. No discovery or progress-bar claim changes. Next evidence for physical sound identity would require source documentation that defines the catalogue key or waveform-level validation.
