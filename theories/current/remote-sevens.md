# Are the S62R seven-click rows one coda or two merged calls?

Owner @aklto · Claude Opus 5.5 (Claude Code) · 22 December 2026 · PR pending (no number yet) · follows [#1058](https://github.com/DenisSergeevitch/whales2human/pull/1058) ([W04 on the remote sheets](fourth-remote.md)) · [frozen plan](../../experiments/s62r-seven-merge-plan.md) · [verbatim output](../../experiments/s62r-seven-merge-output.md)

**Unresolved under the frozen rule.** #1058 left open whether the 9 sharp 7-click rows behind its W04 score (6/7 vs 0.00) are single codas or two calls merged. On the S62R WAVs, the pulse-interval (IPI) and level test gave **1 two-source, 1 single-source and 7 unresolved** of the 9. The plan needed 5 of 9 either way. Seven rows were unresolved because at least one block segment had no consistent IPI (fewer than 60% of its clicks agreeing within 0.05 ms). Depending on how those rows are read, the corrected W04 score is either **5/7 vs 0.00** (unresolved kept as annotated) or **0/7** (unresolved counted as not reaching seven). The audio check does not settle the rival, and the #1058 verdict (inconclusive) does not change.

**Post hoc, not a test:** in 5 of the 9 sharp sevens the single-click IPIs form a second consistent group of ≥ 2 clicks at least 0.10 ms from the main group. This happens in 0 of 4 eligible mild sevens, 43 of 144 other 7-click rows, 23 of 118 6-click rows and 68 of 663 5-click rows. This points toward mixed sources in the sharp sevens, but more clicks give more chances for such a group, and the rule was written after seeing these rows.

This page is about the source continuity of annotated rows (Stage 1, Hear). It says nothing about a listener.

## What was tested

- **Rows.** The 1,099 kept rows of [`w04_remote.py`](../../experiments/w04_remote.py), 33 [S62R](../../SOURCES.md#s62r-remote-codas) sheets. The primary rows are the 9 sharp sevens: CETI23-104:5, 104:6, 203b:18, 203b:31, 222:57, 223:35, 223:47, 223:52 and 223:205. They come from 4 recording keys and one or two March 2023 days for 203, 222 and 223 (inferred), plus 3 March for 104. Row locators are 0-based xlrd indices.
- **Instrument.** The T-1056 IPI estimator in [`remote_shortage.py`](../../experiments/remote_shortage.py), imported unchanged. Annotated clicks sit on the waveform peaks: the direct pulse is a median of −0.01 ms from the annotated time (IQR −0.28 to 0.24 ms, 5,785 clicks).
- **Break test.** Split a row after click 3 (the junction implied by the merge rival) and after click 4. There is an **IPI break** if both segments have a reliable IPI, the IPIs differ by ≥ 0.10 ms, and the block split separates the clicks' single-click IPIs better than any of the other 34 ways of splitting 7 clicks into 3 and 4. There is a **level break** if the mean levels differ by ≥ 6 dB and the block split is again the best. A row is **two-source** if any break occurs. It is **single-source** if both splits have reliable segments less than 0.10 ms apart. Otherwise it is **unresolved**.
- **Amendment before measurement.** The first scorer ranked splits by segment IPIs. A synthetic self-test showed that a segment's IPI follows its majority source, so mixed splits tie with the block. The ranking was changed to single-click means before any real row was measured. The failed version is in the commit history ([plan, amendment 1](../../experiments/s62r-seven-merge-plan.md#amendment-1-22-december-2026-after-a-synthetic-self-test-before-any-measurement-on-a-real-row)).

## Results

| Check | Value |
| --- | --- |
| Power: synthetic 3 + 4 merges from two real rows ≥ 0.10 ms apart | 163/200 two-source (IPI break 139, level 86); gate passes |
| Over-calling: synthetic merges from rows < 0.02 ms apart | 92/200 two-source, all from level breaks, 0 IPI breaks (plan: a two-source call is weak if ≥ 25%) |
| **Sharp sevens (primary)** | **two-source 1 (203b:18), single-source 1 (104:5), unresolved 7 → UNRESOLVED** |
| Eligible mild sevens | single-source 3 (222:22, 222:64, 225:40), unresolved 1 (203:82) |
| Mirror: unannotated IPI-matched clicks after matched peers and 203:43, 203:56 | 6 rows measured, 4 abstained; 1 candidate after (223:77), 0 in decoy windows; none reaches seven |
| W04 rescored, unresolved as annotated | 5/7 vs 0.00 on 2 keys → INCONCLUSIVE |
| W04 rescored, unresolved sevens fail | 0/7 vs 0.00 → FAILS |
| All kept 7-click rows (k = 3, 4) | two-source 9, single 75, unresolved 73 of 157 |
| All kept 6-click rows (k = 3) | two-source 0, single 73, unresolved 45 of 118 |

The 7-click and 6-click break rates are not like for like: sevens get two splits. At k = 3 alone, sevens give 2/157. The 9 two-source sevens come from CETI23-163 (2), 203 (2) and 223 (5). The recording-key bootstrap of the 7 − 6 difference (+0.057) runs from +0.000 to +0.097.

The one row the frozen rule calls two-source, **203b:18**, has single-click IPIs of 3.16, 3.13, 3.14 and 3.15 ms for clicks 1–4, then 2.97, 2.96 and 2.95 ms for clicks 5–7, at equal level. That reads as a 4 + 3 merge. Its twin, 203b:31 (nearly the same gaps), stays at 3.06–3.09 ms from click 3 on. It is unresolved because its first three clicks (3.13, 3.00 and 3.07 ms) do not agree within 0.05 ms, so the k = 3 split cannot be measured. It has a level rise of 2.4 dB at click 4, below the 6 dB rule. The one single-source row, **104:5**, holds 3.17–3.21 ms on every click.

## Post hoc checks (after the frozen score; none changes the verdict)

[`s62r_seven_merge_posthoc.py`](../../experiments/s62r_seven_merge_posthoc.py) lists every click. Section 4 was added after seeing sections 1–3.

- **Counterexamples to the planned junction.** CETI23-104:6 has five clicks at 1.83–2.07 ms and then two at 3.15–3.16 ms. That is a 5 + 2 pattern, which the frozen splits (3|4 and 4|3) did not test. The last two clicks are close to the IPI of 104:5 (3.19 ms), the row before it in the sheet. Whether the two rows overlap in time was not checked. In 223:52, clicks 1, 3 and 5 are at 3.59 ms and clicks 4, 6 and 7 at 2.76–2.78 ms: two alternating values, not a block. In 223:35 and 223:47 the single-click IPIs scatter from 1.8 to 5.0 ms. Some values near 4.7–4.9 ms may be a later pulse picked by the estimator rather than a second whale.
- **Unresolved share.** 7/9 sharp sevens against 66/148 other sevens (Fisher p 0.083, rows not independent).
- **Ignoring level breaks** (because the same-voice-like synthetic pairs over-called only on level): sharp sevens are unchanged at 1/1/7. Among all sevens, 223:207 moves from two-source to unresolved.
- **Second consistent voice** (as above): sharp 5/9, mild 0/4, other sevens 43/144, sixes 23/118, fives 68/663. Within CETI23-223, other sevens 16/41 against fives 19/109.
- **Short later gaps.** One of the five gaps under 70 ms is followed by a much weaker click: 223:205 gap 5 (48 ms) is −10.3 dB, consistent with an echo or a farther source. The other four change by less than 2.5 dB, so they do not look like weak echoes.

## What this cannot exclude

- **Same-voice merges.** A second whale within 0.10 ms of IPI and at a similar level passes as one source. Mono audio gives no bearing.
- **Estimator limits on single clicks.** The T-1056 estimator is validated on whole codas (split-half 0.0055 ms). Single-click values, which the ranking and the post hoc group rule use, are noisier. A scattered row could be low SNR rather than two whales.
- **Level rule.** On rows from different times the 6 dB rule fired in 46% of same-voice-like pairs. Inside one row the level should be steadier, but the rule's specificity there is not measured.
- **Units.** The 9 rows are 4 recording keys and 4 peer-sharing groups, from one or two days for most of them. These are the same recordings as #1058, so this is a re-measurement, not a replication.

## Next test

Use a rule that does not assume the junction. For each 7-click row, find the best two-group split of the single-click IPIs (any partition with ≥ 2 clicks per group). Calibrate its false-split rate on synthetic sevens built from *one* real row's clicks, resampled with replacement, matched for click count and level. Fix both before looking again. Better still is audio with a bearing (stereo or an array) for some of these encounters. CETI22-027 is 2-channel, but it has only one 7-click row.

Reproduce: [experiments/README.md#s62r-seven-click-rows-on-the-audio](../../experiments/README.md#s62r-seven-click-rows-on-the-audio).
