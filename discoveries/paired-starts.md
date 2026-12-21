# W03 · Two voices change before the second click

Two voices had been making fairly even five-click patterns. After a pause, both began a different pattern with two long gaps followed by two short ones. **How much of the first new call could the other whale have heard before starting?**

## Put the sounds on one clock

Set the first arrival of the earlier call to zero. A negative margin means the later call had started before click two of the earlier call reached the recorder.

| Encounter | Later voice starts | Earlier voice's second click | Margin |
| --- | ---: | ---: | ---: |
| 26 March 2015 · rows 1917/1918 | 139.0 ms | 254.5 ms | −115.5 ms |
| 20 May 2018 · A6/b6 | 194.6 ms | 271.6 ms | −77.0 ms |
| 26 March 2015 · rows 1784/1785 | 235.8 ms | 284.5 ms | −48.7 ms |

If both signals followed direct paths and were assigned correctly, a response to click two cannot reach a recorder before click two itself. The route from the first whale via the second to the recorder is at least as long as the direct path. That excludes waiting for the first new gap to finish. It leaves room for hearing the first click, noticing an overdue click, following a shared beat or reacting to the same event.

The letters refer to local acoustic tracks. In May the original worksheet grouped several interleaved calls under one role. Our reading of the pressure recording separates two tracks. The third pair in the table has weaker evidence for who produced the calls. The recorder's arrival order alone cannot identify a leader.

## How often did both change?

We found 19 opportunities in five recordings. Select adjacent starts from different roles no more than 1.5 s apart. Each role's previous call must have finished before both starts, begun within 16 s of its own next start and opened with five regular clicks. Require at least two recorded clicks in each new call.

- **Regular opening.** The first five clicks span 360–600 ms. The longest of those four gaps is at most 1.5 times the shortest. Extra clicks are allowed.
- **Split five.** Exactly five clicks. Each of the first two gaps lasts 200–320 ms and each of the last two 100–200 ms. The opening pair takes at least 1.4 times as long as the closing pair.

Within 250 ms, **3 of 4** pairs both changed to split fives. Farther apart, **0 of 15** did. Sliding the outcomes cyclically against start offsets within each recording gives 0.98 joint changes on average in the closer group. Four of 252 rotation combinations reach three. These histories overlap and the observations helped shape the rule.

The close exception was rows 1796/1797. Widen the boundary to 300 ms and the result becomes **3 of 8**. An unchanged pair starts just 250.6 ms apart. This is an exploratory association after hearing both starts. It does not predict whether the other whale will enter.

### Does the short-lag pattern survive without the cutoff?

*Exploratory sensitivity check, 2026-12-21, [plan](../experiments/w03-lag-plan.md) committed before running. Same 19 opportunities, so this tests robustness, not replication.*

- **Without a cutoff.** Across all 48 pairings of a joint change with a non-change, the joint change had the shorter lag in 46 (AUC 46/48 = 0.958). Both exceptions involve the unchanged rows 1796/1797 (160.4 ms), which started sooner than A6/b6 (194.6 ms) and rows 1784/1785 (235.8 ms).
- **Within recordings.** Keeping each recording's number of joint changes fixed, 2 of 126 reassignments score as well (exact one-sided p = 0.016). Dropping any one of the five recordings leaves AUC between 0.900 and 1.000. The planned failure conditions (p ≥ 0.05 or any AUC < 0.75) were not met.
- **The margin is not extra evidence.** Margin is lag minus the earlier call's first gap. The three split-five openings had first gaps of 254–284 ms, the other earlier calls mostly 105–138 ms (one 275 ms, at a 864 ms lag). Given a split-five first gap, three non-change opportunities would also be negative (rows 1796/1797 and 1990/1991 under all three gaps, A2/b2 under two). A negative margin therefore follows from a short lag plus the split-five definition. It still shows that, under direct paths and correct assignment, these later voices began before click two arrived.

Opportunities share calls (rows 1911–1915 in sw085a003_20590, and b4/A4, A4/b5, b5/A5 in sw140b_Coda_27) and come from four dates, so the row-level p-value overstates independence. *Post hoc, after review in [#778](https://github.com/DenisSergeevitch/whales2human/pull/778):* reassigning joint changes over the 14 call-connected components instead of rows gives p = 2/48 = 0.042 (AUC 31/33 on components). With so few components, on rows that shaped W03, both p values are descriptive only. Both voices switching at a shared bout transition, where calls are also denser, would produce the same pattern. [Replay](../experiments/README.md#paired-starts).

Related open work: [#221](https://github.com/DenisSergeevitch/whales2human/pull/221) reports the 3/4 vs 0/15 split at fixed cutoffs; this check removes the cutoff instead. [#36](https://github.com/DenisSergeevitch/whales2human/pull/36) and [#57](https://github.com/DenisSergeevitch/whales2human/pull/57) bound how long the later voice could have waited using the same margins, whose sign follows from the short lag and the split-five first gap.

[Sharma et al. dialogues](../SOURCES.md#s01-dominica-dialogues) · [Gubnitsky et al. May recordings](../SOURCES.md#s04-may-recordings) · [19 opportunities](../experiments/paired-starts.csv) · [Replay](../experiments/README.md#paired-starts) · [A harder prediction](../theories/current/shared-rhythm.md)

A [separate April array test](../theories/failed/vertical-order.md) found a strong waveform match inconsistent with direct arrival on all four channels. It yielded no usable pairs and leaves the examples here unchanged.

[Rebuild tagged paired starts](../experiments/source-replay.md) · [#139](https://github.com/DenisSergeevitch/whales2human/pull/139). 13/13 tagged pairs matched. On 45 fixed trips sound scored 42 vs 43 for movement, or 40 vs 41 excluding two disputed calls. Reproduction only. Verify paths and assignment from synchronized audio.
