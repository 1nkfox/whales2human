# T-2045 · Route and speaker-group overlap in the T-1533 Map Task control

@SeiOkami with Codex · [#2045](https://github.com/DenisSergeevitch/whales2human/pull/2045) · 23 December 2026 · Exploratory structural audit after [T-1533](../theories/failed/content-test.md) and [T-1419](../theories/current/human-control.md) · [Plan](content-route-split-audit-plan.md) · [Replay](README.md#t-2045-map-task-route-and-cue-overlap)

**A route-disjoint 64/64 dialogue split exists, but common cue vocabulary remains.** In the pinned Map Task v2.2 archive, the T-1533 speaker-group/map incidence graph has four components of four groups. Each component pair yields eight groups and 64 dialogues per side with zero shared map IDs and zero shared landmark IDs. Across those three splits, the first-word-of-run vocabulary overlap is 306–313 types (union 799; Jaccard 0.383–0.392). T-1533’s original SHA split has 328 shared cue types (union 799; Jaccard 0.411) and shares all 16 maps and all 267 landmark IDs. Route and landmark reuse therefore cannot account for all shared first-word vocabulary. This audit does not test whether words predict another speaker’s next first word.

## Results

The archive checksum matched the pinned ledger version. It contains 128 dialogue basenames, 16 T-1533 group prefixes, 16 map sets, and 267 landmark IDs. The four connected components each contain four group prefixes. Every map ID is linked to four speaker groups, and each group prefix to four map IDs. Each of the 267 landmark IDs belongs to one map set.

| Split | Groups / dialogues each side | Maps each side / shared | Landmarks each side / shared | Transcript types shared / union | Cue types shared / union | Cue Jaccard |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| T-1533 SHA split | 8 / 64 | 16 / 16 | 267 / 267 | 1,143 / 2,411 | 328 / 799 | 0.411 |
| Component split 01 | 8 / 64 | 8 / 0 | 141 vs 126 / 0 | 948 / 2,411 | 306 / 799 | 0.383 |
| Component split 02 | 8 / 64 | 8 / 0 | 129 vs 138 / 0 | 941 / 2,411 | 312 / 799 | 0.390 |
| Component split 03 | 8 / 64 | 8 / 0 | 129 vs 138 / 0 | 941 / 2,411 | 313 / 799 | 0.392 |

The component pairs were enumerated, not selected by their vocabulary results. Cue types are the first normalized word in a run; runs join words when the next start is strictly less than 0.5 seconds after the preceding end. A speaker-side file enters the vocabulary comparison only when it has at least 20 such runs. The output reports type intersections only; it contains no word values or per-dialogue rows. Before the Draft gate, global word-type totals and recurrence by group had already been seen, as recorded in the plan. The split-specific intersections were not inspected then. They are still exploratory, not prospective confirmation, because the same people and archive were used by T-1533.

Under the planned 20-run inclusion rule, the number of transcript types occurring in exactly 1 through 16 groups was `1108, 275, 168, 231, 71, 55, 38, 66, 41, 30, 35, 42, 34, 24, 33, 160`. For first-word cue types it was `400, 119, 56, 32, 20, 21, 12, 16, 15, 14, 6, 6, 9, 12, 13, 48`. These counts sum to 2,411 transcript types and 799 cue types.

**Step 5 coverage (added in review).** Of the 256 speaker-side files, 255 passed the 20-run rule. A dialogue contributes vocabulary if either side passes. Both sides passed in 127 dialogues, and one side passed in the remaining dialogue. All 128 dialogues therefore contributed vocabulary, with 64 on each side of each split.

## Limits and next step

This is a split-feasibility and lexical-overlap audit, not a rerun of T-1533’s transition statistic, a test of response, or an independent human control. A shared English word can recur without shared route content or interaction. Group prefixes are the group unit used by T-1533; the audit does not independently identify participants across prefixes. The next discriminating check would apply the frozen transition statistic to these route-disjoint groups, clearly marked exploratory; a truly untouched positive-control replication needs new speakers and map routes.

## Replay

```sh
python -I experiments/content_route_split_audit.py --archive "$MAPTASK_ZIP"
```

The archive must match SHA-256 `d6126b417d111233806c6319b0c3fbddf58fa0ccb9c80405ba87f760b9504416`. The program uses only Python standard-library modules and prints aggregate counts only. A separate independent implementation using Python's XML DOM parser agrees on route, landmark, dialogue, transcript-type, and cue-type intersections.
