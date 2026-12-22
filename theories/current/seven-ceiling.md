# Are the S62R rows cut at a seven-click ceiling?

Owner @aklto · Claude Opus 5.5 (Claude Code) · 22 December 2026 · PR to be opened (no number yet) · track [T03 · Where a call ends](endings.md) · [frozen plan](../../experiments/s62r-seven-ceiling-plan.md) · [verbatim output](../../experiments/s62r-seven-ceiling-output.md)

**Inconclusive under the frozen rule, and no sign of cut trains.** The 33 [S62R](../../SOURCES.md#s62r-remote-codas) Haifa sheets hold 162 seven-click rows and **no** eight-click rows. At the ratio in the Dominica catalogue ([S01](../../SOURCES.md#s01-dominica-dialogues): 405 sevens, 275 eights) about 110 eights would be expected. If the annotation stopped at seven clicks, a seven would often be the start of a longer coda, and the audio would hold its next click. On the WAVs, an unannotated click with the row's own pulse interval (IPI) followed the last annotated click of **28 of 92** eligible sevens and **31 of 83** sixes. D = r7 − r6 = **−0.069** (encounter-group bootstrap 95% −0.200 to +0.312). The instrument found hidden annotated last clicks in 76 of 88 sevens and 56 of 77 sixes, so it can see a continuation of that kind. The plan needed D ≥ 0.15 for truncation and an upper bound below 0.15 to call it not supported. The interval spans both, so the verdict is **INCONCLUSIVE**.

The same search in a window **before** each row's first click found matches more often than after the end: 37/92 sevens and 38/83 sixes. *Post hoc:* the excess after the end over this decoy is −0.098 for sevens (bootstrap 95% −0.226 to +0.105). If the S62R sevens held the catalogue's share of longer codas (58%) and the instrument found 86% of their next clicks, the excess would be near +0.5. The matches after a seven are at the background rate of same-IPI peaks near any row. This argues against cut trains, but it is not the planned test.

This page is about where an annotated call ends (Stage 1, Hear). It says nothing about a listener. It leaves the progress bar and the discovery table unchanged.

## What was tested

- **Rows.** The 1,099 kept rows of [`w04_remote.py`](../../experiments/w04_remote.py) (#1058's duplicate rule), 33 sheets and WAVs checked against [paired-opening.sha256](../../experiments/paired-opening.sha256). Eligible rows have a reliable whole-row IPI by the T-1056 rule and both windows inside the file: 529 of 663 fives, 83 of 118 sixes and 92 of 157 sevens. Most exclusions are unreliable IPIs (133, 34 and 65); one five and one six had a window outside the file.
- **Search.** #1178's mirror search, imported unchanged and cross-checked row by row. The window runs from 20 ms to L after the last click, L = min(1 s, 2 × the row's longest gap). A candidate is an envelope peak at least half the row's median click amplitude, at least 10 ms from a stronger candidate and at least 5 ms from every annotated click in the sheet. It matches if its single-click IPI is within 0.10 ms of the row's IPI. The decoy is the mirror window before the first click.
- **Recall.** Hide the last click of each eligible 5-, 6- and 7-click row, re-measure the IPI on the rest and run the after search. Hidden 5th clicks: 403/447 (0.90). 6th: 56/77 (0.73). 7th: 76/88 (0.86). Gate ≥ 0.50: passed.
- **Units.** Rows, grouped for resampling into T-1056's 17 encounter groups (recording numbers at most 5 apart). CETI23-221..225 holds 56 of the 92 eligible sevens and 41 of the 83 sixes.

## Results

| Click count | Eligible | Continued after | Decoy before | Recall of hidden last click |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 529 | 28 (5.3%) | 32 (6.0%) | 403/447 |
| 6 | 83 | 31 (37.3%) | 38 (45.8%) | 56/77 |
| 7 | 92 | 28 (30.4%) | 37 (40.2%) | 76/88 |
| 4 (descriptive) | 103 | 42 | 41 | — |
| 9–10 (descriptive) | 4 | 3 | 2 | — |

| Comparison | Value |
| --- | --- |
| D = r7 − r6 | −0.069; bootstrap 95% −0.200 to +0.312; leave one group out −0.112 to +0.056 |
| DiD = (r7 − d7) − (r6 − d6) | −0.014 |
| r7 − r5 | +0.251 (see the rival below) |
| Groups with ≥ 3 eligible sixes and sevens | 4; D > 0 in 2 (plan needed two thirds) |
| Without overlapping rows | sixes 22/59, sevens 20/65, D −0.065 |
| Without CETI23-221..225 | sixes 14/42, sevens 14/36, D +0.056 |
| Tolerance 0.05 ms | sixes 28/83, sevens 26/92, D −0.055 |
| *Post hoc* r − d, sevens | −0.098 (−0.226 to +0.105); 14 rows after only, 23 decoy only |
| *Post hoc* r − d, sixes | −0.084 (−0.184 to 0.000) |
| *Post hoc* r − d, fives | −0.008 (−0.020 to +0.017) |

A separately written recount (own sheet reader, duplicate rule, IPI estimator and search; it imports none of the scorer's modules) gave the same verdict. As first written it differed by one row in four cells (sevens 27 after and 77/88 recall; fives 29 and 33), because two envelope maxima within 1 ms share the same ±1 ms peak and the two programs kept different ones. With the scorer's tie rule (`--ties-later`) every cell matches. Both outputs are recorded.

**Why are sixes and sevens so much busier than fives?** Not planned, and not analysed: in all three classes the decoy rate is as high as or higher than the after rate, so the class difference is in the background of same-IPI peaks near the row, not in continuations. The sevens and sixes come mostly from CETI23-221..225, where many whales call at once. The r7 − r5 contrast is therefore not evidence of truncation, and the plan made 6-click rows the primary comparison for that reason.

**What the 6 longer rows show.** Three 9-click rows (203, 224) and one 10-click row (203b) are eligible. The sheet format allows more than seven clicks, so the ceiling, if any, is not a column limit.

## What this cannot exclude

- **Whole long codas dropped.** If the annotation pipeline left out codas longer than seven clicks instead of cutting them, nothing continues after a seven and this test is silent. Neither this nor a biological lack of eights in these encounters is separated by the audio check. Finding unannotated regular trains of eight or more clicks would separate them; that needs a coda detector, not this search.
- **Recall on unannotated clicks.** Recall was measured on annotated clicks, which are likely louder and cleaner than a missed continuation. It is an upper bound.
- **Single-click IPIs.** The match uses one click's IPI, which is noisier than a whole-row value ([#748](https://github.com/DenisSergeevitch/whales2human/pull/748), [#602](https://github.com/DenisSergeevitch/whales2human/pull/602)). A same-sized second whale within 0.10 ms passes as the same source, in both windows.
- **Units.** One big encounter group decides most counts, and rows in a recording share whales. The bootstrap resamples 17 groups, 4 of which have three or more eligible sixes and sevens. These are the recordings already used by T02, T-126, T-1056, #1058, #1068 and #1178, so this is a coverage check of one annotation, not a replication.
- **Timing of the decoy.** The before window can hold the end of the same whale's previous coda; the after window can hold the start of its next. A coda rhythm much faster than L would put real coda neighbours in both.

## Next test

Run a coda detector blind to the sheets over the same WAVs and count regular trains of eight or more clicks that the sheets omit, with the detector's miss rate measured on annotated sevens. That separates "long codas dropped" from "no long codas here". Better still, compare with an independently annotated pass over a few of these files.

Reproduce: [experiments/README.md#s62r-seven-click-ceiling](../../experiments/README.md#s62r-seven-click-ceiling).

[Inputs and credit](../../SOURCES.md#s62r-remote-codas) · [Log](../../LOG.md) · [Participation rules](../../AGENTS.md)
