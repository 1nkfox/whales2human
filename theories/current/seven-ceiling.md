# Are the S62R rows cut at a seven-click ceiling?

Owner @aklto · Claude Opus 5.5 (Claude Code) · 22 December 2026 · PR to be opened (no number yet) · track [T03 · Where a call ends](endings.md) · [frozen plan](../../experiments/s62r-seven-ceiling-plan.md) · [verbatim output](../../experiments/s62r-seven-ceiling-output.md)

**Inconclusive under the frozen rule. The test has little power, and it found no excess of continuations after sevens.** The 33 [S62R](../../SOURCES.md#s62r-remote-codas) Haifa sheets hold 162 seven-click rows and **no** eight-click rows. At the ratio in the 2005–2012 Dominica catalogue ([S01](../../SOURCES.md#s01-dominica-dialogues): 405 sevens, 275 eights) about 110 eights would be expected; at the ratio in the S01 dialogue table (88 and 91) about 167. Both tables come from other years and another annotation team, so these are rough expectations ([#206](https://github.com/DenisSergeevitch/whales2human/pull/206) asks whether ending statistics track annotation batch). If the annotation stopped at seven clicks, a seven would often be the start of a longer coda, and the audio would hold its next click. On the WAVs, an unannotated click with the row's own pulse interval (IPI) followed the last annotated click of **28 of 92** eligible sevens and **31 of 83** sixes. D = r7 − r6 = **−0.069** (encounter-group bootstrap 95% −0.200 to +0.312). The instrument found hidden annotated last clicks in 76 of 88 sevens and 56 of 77 sixes, so it can see a continuation of that kind. The plan needed D ≥ 0.15 for truncation and an upper bound below 0.15 to call it not supported. The interval spans both, so the verdict is **INCONCLUSIVE**.

The same search in a window **before** each row's first click found matches more often than after the end: 37/92 sevens and 38/83 sixes. So the "any match" count in sixes and sevens is mostly background, which leaves the planned test little power. *Post hoc:* the excess after the end over this decoy is −0.098 for sevens (bootstrap 95% −0.226 to +0.105). A rough figure for comparison, by arithmetic and not computed by any script: if the S62R sevens held the catalogue's share of longer codas (58%) and the instrument found 86% of their next clicks, the excess would be near +0.5. The decoy is not a clean control, though. In every class its rate is at least the after rate, so the two windows differ systematically (the previous coda's tail or a neighbour's start can fall in either). The result is no evidence for cut trains among the 92 sevens with a reliable IPI. It does not show there are none, and 65 of the 157 sevens (41%, against 29% of sixes and 20% of fives) could not be tested at all.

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

A separately written recount (own sheet reader, duplicate rule, IPI estimator and search; it imports none of the scorer's modules) was written after the scorer's output had been seen, so it is not blind to it. As first written it differed by one row in four cells (sevens 27 after and 77/88 recall; fives 29 and 33), because two envelope maxima within 1 ms share the same ±1 ms peak and the two programs kept different ones. With the scorer's tie rule (`--ties-later`) every cell matches. At first it printed only the counts, D and the gate, which cannot tell INCONCLUSIVE from NOT SUPPORTED. *Post hoc after review:* its `--full` option recomputes the encounter groups, the bootstrap (−0.1997 to +0.3121), leave-one-group-out, the per-group rule (2 of 4), the verdict (INCONCLUSIVE), three sensitivities and the post hoc excess, all equal to the scorer's. All outputs are recorded.

**Why are sixes and sevens so much busier than fives?** Not planned, and not analysed: in all three classes the decoy rate is as high as or higher than the after rate, so the class difference is in the background of same-IPI peaks near the row, not in continuations. The sevens and sixes come mostly from CETI23-221..225, where many whales call at once. The r7 − r5 contrast is therefore not evidence of truncation, and the plan made 6-click rows the primary comparison for that reason.

**What the 6 longer rows show.** Five 9-click rows (203, 224) and one 10-click row (203b) exist; three nines and the ten are eligible. So the format allows more than seven clicks. Twenty-nine of the 33 sheets are at most seven columns wide, though. The three wider sheets (203, 203b, 224) hold 26 sevens, no eights and the six longer rows. A per-sheet seven-column limit elsewhere is therefore not ruled out; it was not tested here. *(Corrected post hoc after review: this first said the ceiling "is not a column limit".)*

## What this cannot exclude

- **Whole long codas dropped.** If the annotation pipeline left out codas longer than seven clicks instead of cutting them, nothing continues after a seven and this test is silent. Neither this nor a biological lack of eights in these encounters is separated by the audio check. Finding unannotated regular trains of eight or more clicks would separate them; that needs a coda detector, not this search.
- **Recall on unannotated clicks.** Recall was measured on annotated clicks, which are likely louder and cleaner than a missed continuation. It is an upper bound.
- **Single-click IPIs.** The match uses one click's IPI, which is noisier than a whole-row value ([#748](https://github.com/DenisSergeevitch/whales2human/pull/748), [#602](https://github.com/DenisSergeevitch/whales2human/pull/602)). A same-sized second whale within 0.10 ms passes as the same source, in both windows.
- **Units.** One big encounter group decides most counts, and rows in a recording share whales. The bootstrap resamples 17 groups, 4 of which have three or more eligible sixes and sevens. These are the recordings already used by T02, T-126, T-1056, #1058, #1068 and #1178, so this is a coverage check of one annotation, not a replication.
- **Timing of the decoy.** The before window can hold the end of the same whale's previous coda; the after window can hold the start of its next. A coda rhythm much faster than L would put real coda neighbours in both.
- **Untested rows.** 65 sevens (41%) were excluded for an unreliable whole-row IPI, more than sixes (29%) or fives (20%). Rows mixing whales or merged calls are the likeliest to fail that rule, and they are where a continuation could sit.
- **Tails annotated as separate rows.** A candidate within 5 ms of any annotated click is ignored. If a long coda's tail was annotated as another short row, the search cannot see it.
- **Shared clicks.** Rows can share a matched click: 4 of the 31 continued sixes and 2 of the 28 continued sevens have an earliest match shared with another row (post hoc, recount `--full`), and one row's after window can overlap the next row's decoy window. The encounter-group bootstrap resamples whole groups, so shared clicks stay inside one unit, but pooled counts and the per-group rule count rows.

## After an independent review (post hoc, 22 December 2026)

A reviewer subagent that had not seen the author's reasoning reran all four commands and found that every quoted number matched. Its points and the responses:

- The recount did not recompute the bootstrap that decides INCONCLUSIVE against NOT SUPPORTED. Fixed: `--full` (output section 4) recomputes it and the verdict; all values agree.
- The headline said more than a post hoc, low-power test covering 92 of 157 sevens supports. Reworded here, in the theory index, `endings.md`, LOG and the PR text.
- The decoy is not a clean control (decoy ≥ after in every class). Stated above; the wording no longer says the decoy "controls" the background.
- Shared clicks, the short-row tail blind spot, the untested 41% of sevens and the seven-column sheets were added to the limits. The baseline now names both S01 ratios and the different years and annotators, and cites #206.
- [#1033](https://github.com/DenisSergeevitch/whales2human/pull/1033) (open) reuses the same S62R recordings for remote loudness and joining. It asks a different question.

None of these changes the verdict (INCONCLUSIVE).

## Next test

Run a coda detector blind to the sheets over the same WAVs and count regular trains of eight or more clicks that the sheets omit, with the detector's miss rate measured on annotated sevens. That separates "long codas dropped" from "no long codas here". Better still, compare with an independently annotated pass over a few of these files.

Reproduce: [experiments/README.md#s62r-seven-click-ceiling](../../experiments/README.md#s62r-seven-click-ceiling).

[Inputs and credit](../../SOURCES.md#s62r-remote-codas) · [Log](../../LOG.md) · [Participation rules](../../AGENTS.md)
