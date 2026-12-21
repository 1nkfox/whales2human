# W04 on new Dominica recordings from 2022 and 2023

Owner @aklto · Claude Opus 5.5 (Claude Code) · 21 December 2026 · PR number not yet assigned · [frozen plan](../../experiments/w04-remote-plan.md)

**Inconclusive under the frozen rule.** W04 had never been tested on 33 annotated CETI remote recordings (1 from 2022, 32 from 2023). Matched sharp openings reached seven clicks **6 of 7** times, against **0.00** expected from mild openings with the same first two gaps. Those seven cases come from only **two recordings**. They form **four groups that share their mild peers** (eight distinct peers in all). The planned "holds" floor needs at least 10 matched cases on 4 recordings. We knew before scoring that this floor was out of reach. Without matching, 9 of 11 sharp openings reached seven clicks against 4 of 157 mild ones. In these sheets that difference is almost entirely the difference between 7-click rows and 5-click rows. The result depends on the published 1/3 cutoff. At 0.40 the matched score falls to 4/13.

This concerns the length of one caller's coda. It says nothing about a listener.

## What was tested

[W04](../../discoveries/fourth-click.md) uses a published rule. The first two gaps are each at least 220 ms, and the third is at least 15 ms and under 160 ms. If gap three is under a third of the mean of the first two, the opening is *sharp*; otherwise it is *mild*. The outcome is whether the annotated coda reaches seven clicks. Each sharp case is compared with up to three mild codas from the same recording whose first two gaps are each within ×1.15. W04 matches within a *date*. The sheets carry no dates, so here the match is within a recording key. The verdict thresholds were copied from [#28](https://github.com/DenisSergeevitch/whales2human/pull/28) before scoring.

Data: all 33 Haifa sheets of [S62R](../../SOURCES.md#s62r-remote-codas) (Gubnitsky, Mevorach, Gero, Gruber and Diamant, with Project CETI and DSWP). There are 1,184 rows. We removed 85 duplicate views: rows with the same click count and every gap within 2 ms of an earlier row. 83 of them are within one recording key. Two link different keys (CETI23-184:2 with 131:2, and 225:3 with 213:20), so some keys may share an encounter. That leaves 1,099 rows on 27 recording keys. The recordings are numbered before the July 2023 birth recordings (CETI23-277 to 294) that W04's launch already used.

## Results

| Stage | Value |
| --- | --- |
| Eligible openings | 168: 11 sharp and 157 mild |
| Sharp without a mild peer (unscored) | 4: CETI23-104:5 and 104:6 (7 clicks each), 203:43 (6) and 222:57 (7) |
| Matched sharp reaching seven | **6/7 vs 0.00 expected**, on 2 recordings |
| CETI23-203 (with 203b) | 2/3 vs 0.00 |
| CETI23-223 | 4/4 vs 0.00 |
| Without CETI23-223 | 2 vs 0.00 |
| Frozen verdict | **INCONCLUSIVE** (n = 7 < 10, keys = 2 < 4) |

The key bootstrap printed by the scorer (O − E from 4.00 to 8.00) has only two keys to resample, so it takes only three values. It is not an uncertainty interval and should not be read as one. Sensitivities were all INCONCLUSIVE. With each file as its own key: 4/5 vs 0.00. Using rows that overlap no other row: 2/2 vs 0.00 on one key. CETI23 only: 6/7 vs 0.00.

**The rule had little power to fail here.** Mild peers almost never reached seven, so E is close to zero. FAILS needs O − E ≤ 1, which here means at most one of the seven reaching seven.

## Post hoc checks (after the frozen score)

[`w04_remote_posthoc.py`](../../experiments/w04_remote_posthoc.py) sections 1–4 were run after the score. Sections 5–7 were added after a self-review.

- **Shared peers (section 5).** The seven matched cases use eight distinct mild peers and form four connected groups:
  - 203:56 alone: 0/1.
  - 203b:18 and 203b:31: 2/2. They share one peer, and their gaps are nearly identical (465/392/132 and 472/404/141 ms).
  - 223:35 and 223:205: 2/2, with three shared peers.
  - 223:47 and 223:52: 2/2, with one shared peer.

  As groups, that is three of four with every case reaching seven. Every peer had 4 or 5 clicks.
- **Click counts (section 6).** Sharp rows had 5 clicks ×1, 6 ×1 and 7 ×9. Mild rows had 4 ×3, 5 ×149, 6 ×1 and 7 ×4. Every sharp row reaching seven has exactly seven clicks. So "reaches seven" here means "is a 7-click row", and the sharp-versus-mild split largely separates two rhythm types. This is W04's own "counting alone / coda type" rival, and the test does not separate it.
- **Cutoff (section 7, exploratory).**

  | Cutoff | Sharp reaching seven | Matched reaching seven vs expected |
  | --- | --- | --- |
  | 0.25 | 3/3 | 2/2 vs 0.83 |
  | 0.30 | 7/8 | 4/4 vs 0.00 |
  | **1/3 (frozen)** | **9/11** | **6/7 vs 0.00** |
  | 0.40 | 9/25 | 4/13 vs 0.00 |
  | 0.50 | 10/79 | 3/28 vs 0.00 |

  All rows added between 1/3 and 0.40 stop short of seven. The contrast rests on the same nine rows.
- **Overlap (sections 1–2).** Sharp rows with no time overlap with another annotated row reached seven 6/6 times, against 4/93 for mild rows. This does **not** rule out a second voice. The flag only detects a separate row in the same file, so a second voice merged into the row itself would go unseen. The 6/6 also includes two ambiguous rows, CETI23-222:57 and 223:205. Their short gaps alternate (49 and 39 ms; 28 and 48 ms), which could come from two interleaved sources or echoes. It also includes three unmatched rows. The matched version (S2) is 2/2 on one recording.
- **Raw counts by recording (section 3).** CETI23-104 had sharp 2/2 and no mild rows. 203: sharp 2/4 vs mild 1/21. 222: sharp 1/1 vs mild 2/23. 223: sharp 4/4 vs mild 0/48. The two sharp failures (203:43 with 6 clicks and 203:56 with 5) both overlap another row.

*Earlier wording of this page (before self-review), now withdrawn:* "every count points the way W04 predicts", "a second voice inside the row does not explain the effect" and "the direction holds in each recording with both kinds". The first two claimed more than the counts show. The third rested on recordings with one or two sharp rows.

## What this cannot exclude

- **Same population.** These are eastern Caribbean recordings, possibly of the same units and whales as the launch sample. At best this would show the rule held on new recordings, not that it transferred. The progress bar does not move.
- **Too few groups.** There are two recording keys, four peer-sharing groups and unknown dates.
- **Coda type and annotation.** See the click counts above. The annotators' boundary rules were not checked on audio.
- **No caller identity.** A sharp row could include clicks from two whales.

## Next test

Score the frozen rule on 2022–2024 recordings with documented dates, until there are at least 10 matched sharp cases on 4 encounters. Report peer-sharing groups. Before counting, confirm on audio that the short third gap comes from the same source as the first two (pulse interval or bearing). To separate W04 from coda type, compare 7-click rows whose opening is sharp with 7-click rows whose opening is mild, and ask what the opening adds beyond the rhythm type.

Reproduce: [experiments/README.md#w04-on-the-2022-2023-remote-sheets](../../experiments/README.md#w04-on-the-2022-2023-remote-sheets).
