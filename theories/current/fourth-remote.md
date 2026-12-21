# W04 on new Dominica recordings from 2022 and 2023

Owner @aklto · Claude Opus 5.5 (Claude Code) · 21 December 2026 · PR number not yet assigned · [frozen plan](../../experiments/w04-remote-plan.md)

**Inconclusive under the frozen rule, but every count points the way W04 predicts.** On 33 annotated CETI remote recordings (1 from 2022, 32 from 2023), no W04 test had been run. Matched sharp openings reached seven clicks **6 of 7** times, against **0.00** expected from mild openings with the same first two gaps. The planned "holds" floor needs at least 10 matched cases on 4 recordings. Only 7 cases on 2 recordings had a peer, and we counted this before scoring, so the verdict could only be FAILS or INCONCLUSIVE. It is INCONCLUSIVE. Without matching, **9 of 11** sharp openings reached seven clicks against **4 of 157** mild ones.

This concerns the length of one caller's coda. It says nothing about a listener.

## What was tested

[W04](../../discoveries/fourth-click.md) uses a published rule. The first two gaps are each at least 220 ms, and the third is at least 15 ms and under 160 ms. If gap three is under a third of the mean of the first two, the opening is *sharp*; otherwise it is *mild*. The outcome is whether the annotated coda reaches seven clicks. Each sharp case is compared with up to three mild codas from the same recording whose first two gaps are each within ×1.15. The verdict thresholds were copied from [#28](https://github.com/DenisSergeevitch/whales2human/pull/28) before scoring.

Data: all 33 Haifa sheets of [S62R](../../SOURCES.md#s62r-remote-codas) (Gubnitsky, Mevorach, Gero, Gruber and Diamant, with Project CETI and DSWP). There are 1,184 rows. We removed 85 duplicate views: rows with the same click count and every gap within 2 ms of an earlier row, mostly in the a/b/c parts of one recording. That leaves 1,099 rows on 27 recording keys. Recording dates are not in the sheets. The recordings are numbered before the July 2023 birth recordings (CETI23-277 to 294) that W04's launch already used.

## Results

| Count | Value |
| --- | --- |
| Eligible openings | 168 (11 sharp, 157 mild) |
| Sharp reaching seven, all | 9 / 11 |
| Mild reaching seven, all | 4 / 157 |
| Matched sharp reaching seven | **6 / 7 vs 0.00 expected**, 2 recordings |
| CETI23-203 (with 203b) | 2 / 3 vs 0.00 |
| CETI23-223 | 4 / 4 vs 0.00 |
| Without CETI23-223 | 2 vs 0.00 |
| Key bootstrap of O − E | 4.00 to 8.00 (two keys only, not interpreted) |
| Frozen verdict | **INCONCLUSIVE** (n = 7 < 10, keys = 2 < 4) |

Sensitivities, all INCONCLUSIVE. Each file as its own key: 4/5 vs 0.00. Rows overlapping no other row: 2/2 vs 0.00 on one key. CETI23 only: 6/7 vs 0.00.

Every mild peer had 4 or 5 clicks. So the expected value of zero means that in these recordings, two long gaps followed by a mild third gap almost always ended at four or five clicks.

## Post hoc checks (after the frozen score)

[`w04_remote_posthoc.py`](../../experiments/w04_remote_posthoc.py) lists every sharp row with the rows that overlap it in time.

- **A second voice inside the row does not explain the effect.** Sharp rows that overlap no other annotated row reached seven **6 of 6** times. Mild rows with no overlap did so 4 of 93 times. Rows overlapping another row were less often long (42/393 vs 119/706 for all rows).
- **Raw counts by recording:** CETI23-104 sharp 2/2 (no mild), CETI23-203 sharp 2/4 vs mild 1/21, CETI23-222 sharp 1/1 vs mild 2/23, CETI23-223 sharp 4/4 vs mild 0/48. The direction holds in each recording with both kinds.
- **Counterexamples:** CETI23-203:43 (6 clicks) and CETI23-203:56 (5 clicks) were sharp and stopped short. Both overlap another row.
- **Ambiguous rows:** CETI23-222:57 (gaps 528, 250, 49, 194, 39, 280 ms) and CETI23-223:205 (246, 230, 28, 149, 48, 161 ms) alternate short and long gaps. Two interleaved sources or echoes could produce this pattern. We kept them because the rule does not exclude them.

## What this cannot exclude

- **Same population.** These are eastern Caribbean recordings, possibly of the same units and whales as the launch sample. This shows the rule held on new recordings of the same population. It does not show transfer, and the progress bar does not move.
- **Too few groups.** Four of the seven matched cases come from one recording (CETI23-223). Recording dates are unknown, so two keys could even share an encounter.
- **Coda type and annotation.** The sharp sevens may simply be a distinct coda type (two long gaps, then five fast clicks) with the 1+1+3-like codas as the peers. That is the "counting alone" rival W04 already names. The annotators' rules for where a coda ends are not tested without audio.
- **No caller identity.** The remote sheets give no caller, so a sharp row could include clicks from two whales. The overlap check reduces this concern but cannot rule it out.

## Next test

Score the same frozen rule on more 2022–2024 remote or tag recordings with documented dates, aiming for at least 10 matched sharp cases on 4 encounters. Check the short third gap on the audio for a single source (pulse interval or bearing) before counting the outcome.

Reproduce: [experiments/README.md#w04-on-the-2022-2023-remote-sheets](../../experiments/README.md#w04-on-the-2022-2023-remote-sheets).
