# T03 · Independent moved-boundary replay

**Owner:** @zom-2018 · **Status:** exploratory sensitivity analysis, not replication.

This implements the frozen plan in [PR #107](https://github.com/DenisSergeevitch/whales2human/pull/107), plan commit `c1fa1c3473e35a43bd2cc1889d13bad1f7daa633`, independently of that branch's code (none was present when this plan was written). The same S01 development encounters and the single S05 birth encounter are reused; no moved-boundary outcome has been inspected.

## Frozen test

- Reuse W01 eligibility, duplicate filtering, the first 100 ms gap from click nine, the two-click allowance and up to three same-date peers. With no joining, reproduce Dominica **71/74**, **52/54 vs 32.67**, and birth **79/84**, **72/76 vs 42.17** before continuing.
- Join the next call by the same local voice when it starts less than **600 ms** after the current last click; repeat until no join qualifies. Calls overlapping the current last click also join. Apply the same rule to forecast calls and peers, and only to clicks after the forecast/click number.
- S01 voice = tag + `Whale`; S05 voice = `Recording` + `SegmentWhale`. Labels are local and retrospective. Joining is restricted to one REC/recording because start times are file-relative.
- Primary score = observed hits minus peer expectation. Launch values are **19.33** (Dominica) and **29.83** (birth). Fail if either falls to half or less; survive only if both retain at least 80% and the any-voice version retains more than half in both; otherwise qualified.
- Challenge with any-voice joining, a no-boundary 1 s window, a 0.1–5 s threshold sweep, missing later marks, short-call ceilings, and planted cuts at the first 100 ms gap. Delete each Dominica date and each S05 recording in turn. Report every hit-to-miss change and use a second implementation for all counts.

## Limits

This tests early annotation cuts only. It cannot recover clicks nobody marked, establish silence, identify a listener, or prove a biological ending. Blind audio annotation on new encounters remains necessary. Source CSVs stay outside the checkout and their pinned hashes are checked.
