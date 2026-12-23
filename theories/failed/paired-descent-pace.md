# T-2126 · Can one whale's early search clicks tell how deep the other will hunt?

**Retire this forecast.** Three minutes into the second whale's search, allowing for both descents and earlier hunting depths gave an average error of **69.65 m**. Adjusting for the first whale's change in click spacing raised it to **70.51 m**. The change helped 25 times and hurt 36 times. Even choosing the best proportional adjustment in the predicted direction *after seeing all 61 answers* could save only **0.34 m**, below the planned 1 m.

@Waland2 with OpenAI Codex · [#2126](https://github.com/DenisSergeevitch/whales2human/pull/2126) · 23 December 2026 · Exploratory on reused encounters · [Plan before scoring](https://github.com/Waland2/whales2human/blob/49b5827f74881598135a14b424a85ca3433229d0/experiments/paired-descent-pace/plan.md) · [Conventions](../../experiments/paired-descent-pace/conventions.md) · [Replay](../../experiments/README.md#paired-descent-pace)

## What the forecast could know

Two whales may search the same moving layer of prey. [T-1369](companion-depth.md) found that even a companion's future hunt could predict depth. [T-1827](https://github.com/DenisSergeevitch/whales2human/pull/1827) asked about a whale's own descent beat. Here we asked whether a lengthening of the other whale's search intervals could tell us the layer was deeper, before we saw where the second whale went.

Take the latest qualifying descent on tag A that started 2–60 minutes before B's. Measure each tag's median regular click interval in its third minute and compare with its own preceding opening. A 100 ms increase on A moves the forecast **5 m deeper**. A decrease moves it shallower. B is already descending. The target is the median of minute-average depths at listed clicks 10–20 minutes after B's episode began. These are search clicks, distinct from social codas.

| Information used | Mean absolute error, equal weight per date |
| --- | ---: |
| Repeat B's previous hunting depth | 80.72 m |
| Also use B's early depth, speed and beat changes | 75.50 m |
| Also use A's available hunting depth and change in early descent, the main comparison | **69.65 m** |
| Also adjust for A's change in beat | 70.51 m |

The gain from adding A's movement could reflect a shared environment. It gives no evidence that B heard a signal. With a longer interval on A, 5 of 24 deeper adjustments helped. In 16 the baseline was already too deep and in three the adjustment overshot. With a shorter interval, 20 of 37 helped. This breakdown was made after scoring.

**One miss.** On 16 August 2010, A's seventh opening (228a) suggested moving B's fifth forecast (228b) 30.50 m shallower. B's recorded depth was 32.20 m deeper than forecast before that adjustment. **One success counted twice as a cue.** On 29 April 2014, the same fourth opening on 119b saved 12.66 m in each of openings eight and nine on 119a. The 61 targets used 54 distinct A openings. The replay lists every miss locally.

## Where the rule failed

The [nine dates and clocks](../../experiments/paired-descent-pace/plan.md#recording-audit-before-the-score) are shared with T-1369. Both directions, excerpts, overlapping releases and overnight portions stay together. No fitting for the planned forecast. On 18 tags, 616,098 distinct marks gave 165 episodes and 148 qualifying openings. Exclude 18 first B openings, 35 without A in time, six without an earlier A opening for comparison, then 28 possible copies. All 61 remaining forecasts had depth history and follow-up.

| Date | Candidate pairs | Possible copies excluded | Scored | Helped | Error before → after, m |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2010-08-10 | 9 | 0 | 9 | 5 | 32.15 → 34.17 |
| 2010-08-16 | 25 | 4 | 21 | 5 | 73.74 → 78.49 |
| 2014-04-29 | 7 | 2 | 5 | 4 | 58.30 → 53.26 |
| 2015-03-02 | 8 | 6 | 2 | 1 | 110.52 → 106.46 |
| 2015-03-19 | 4 | 0 | 4 | 1 | 33.78 → 39.05 |
| 2015-03-31 | 5 | 5 | 0 | — | — |
| 2015-04-01 | 11 | 8 | 3 | 1 | 126.77 → 125.11 |
| 2018-05-20 | 9 | 3 | 6 | 1 | 47.67 → 54.86 |
| 2021-08-03 | 11 | 0 | 11 | 7 | 74.26 → 72.70 |

Four dates improved and four worsened. The one-sided date sign-flip reference was 182/256, or 102/128 grouping dates linked by known repeat wearers. Removing one date at a time gave gains from −1.71 to +0.04 m. Only omitting May 2018 turned the average positive. Dropping the largest date left −0.31 m. This small sample cannot exclude a weak effect.

| Attempt to break the result | What happened |
| --- | --- |
| Use the previous change on A, 54 cases | The current change did better on six dates, but both lost to the baseline. Errors were 74.67 m for the current change, 76.30 m for the older change and 74.22 m for the baseline. |
| Use a change starting after the decision, 55 cases | Future 63.73 m, actual 64.59 m, baseline 62.58 m. |
| Predict B's already completed depth with this cue, 39 cases | Repeating the preceding depth gave 78.992 m, adjusting it gave 78.987 m. |
| Move the second clock by ±60 s in 2010 and ±15 s elsewhere | Earlier lost two cases and gained 25, later lost two and gained 29, largely through the copy screen. One retained A assignment changed with the later clock. Losses of 1.32 and 0.72 m. Without 2010, loss of 0.02 m. |
| Admit possible copies | 89 cases, 59.80 → 60.85 m. |

## What looked promising

These [additional checks](../../experiments/paired-descent-pace/challenge.md) followed the score.

- **Closer starts.** The planned 2–20 min split saved 1.88 m on 20 cases across seven dates (longer leads lost 1.91 m). Removing any one date left 0.09–3.27 m. But three winning dates had one case each, and 16 August supplied ten with only two wins. Weight cases equally and the gain becomes a **2.56 m loss**. The older cue lost to the real one here, but on the 17 with a future comparison even the real cue lost to baseline by 1.61 m.
- **When A's depth was known.** In 42 cases A's latest target depth was available. Replacing it with older history reduced the cost of adding the beat from 1.93 to 0.30 m. The 19 still waiting for A's depth gained 1.86 m. These groups differ in elapsed time too. On the 56 cases retaining both assignments at both clock shifts, the update lost 0.49 m.
- **A more flexible adjustment.** A nondecreasing curve through zero could cut error to 62.98 m in hindsight. Learning it on other dates, withholding linked wearers together, gave **82.18 m**. Training across regions gave 74.93 m. A single nonnegative slope gave 69.92 and 69.67 m respectively. Even the best in-sample slope (12.57 m/s) gave 69.31 m. The proportional bound applies only to this baseline and sample.
- **Continuous pressure.** The planned check retained 10 cases on three of four dates. Using all pressure samples for the target gave 98.33 → 94.74 m, the same 3.59 m improvement as sampling at clicks. Adding 078a/b left 1.34 m on 14 cases. Including possible copies too gave a 0.31 m loss on 35 cases. The pressures can come from the same sensors.

## Where interpretation stops

The same five-click sequence on two tags can mean one source. The copy screen also catches chance matches and depends on clocks, especially the nominal 2010 starts. Neither two pressure paths nor an offset recovered from shared sounds identifies who produced each click. Arrival time, echoes, distance and hearing remain unresolved. No absent listing is interpreted as silence.

[Estimated tag releases](https://github.com/boris-timofeenko/whales2human/blob/2b90d12f63c618b9533e124f4f0fb28057d05e9e/experiments/tag-off/README.md) cover both tags in 10 cases and one in four more. All checked windows ended at least 158 s before the estimates. The seventh 061b window ran 111 s past the estimate in the broader checks. The primary copy screen excluded it. Removing it left losses of 1.07 m admitting copies, 0.36 m with pressure on that subset and 0.74 m with the later clocks. Attachment on the other records remains uncertain.

**Next test.** On new synchronized tags with confirmed arrivals and an independently mapped prey layer, test early descents where A's recent beat and the measured layer predict opposite changes in B's depth. Reserve whole encounters before scoring.

**Credit and verification.** Tiago A. Marques and the original Azores and Dominica field and annotation teams, including the Dominica Sperm Whale Project, supplied [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales). Ellen Jacobs and colleagues supplied [S06 v2](../../SOURCES.md#s06-depth-and-posture). Codex designed and ran the test and a separate [reconstruction](../../experiments/paired-descent-pace/verify.py) from the pinned click file. Both agreed on the 61 cases, errors, deletion range and best possible errors. Replacing later marks left all 148 decisions unchanged. Same analyst and recordings throughout.
