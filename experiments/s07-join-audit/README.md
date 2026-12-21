# S07 clips at 48 kHz and 44.1 kHz stereo do not contain their annotated codas

**The 48 kHz clips (2008–2010) and the 44.1 kHz stereo clips (March 2005) in the [WhAM release, S07](../../SOURCES.md#s07-wham-clips) are paired with the right [DominicaCodas rows, S01](../../SOURCES.md#s01-dominica-dialogues), but the audio was not cut around those codas.** Each file is exactly one second longer than its row's `Duration`, and clips that share audio pair with rows of one date. Yet the row's clicks sit at the predicted place in **1 of 695** readable 48 kHz clips and **0 of 21** 44.1 kHz stereo clips. With the same detector, 44.1 kHz mono and 120 kHz clips give **94%** and **91%**. Do not read DominicaCodas labels on these 799 clips as labels of their audio.

@egbred · [#PR](https://github.com/DenisSergeevitch/whales2human/pull/PR) · [Frozen plan](PLAN.md) · [Replay](../README.md#s07-clip-crops)

This is a source correction. It tests no whale behaviour and changes no discovery. Clip and row numbers below are locators. Rows are DominicaCodas file lines with the header as line 1.

## What was tested

The release has no per-file metadata. The pairing tested here is the one already in use: a clip is a coda plus 0.5 s on each side, so file length minus one second equals the row's `Duration`, and clip numbers follow row order. [clip-rows.csv](clip-rows.csv) lists the 1,403 pairs: clips 1–1203, and 200 of the 120 kHz tag clips 1204–1422 whose row also agrees with the [S19A](../../SOURCES.md#s19a-retagged-deployment) tag table by `codaNUM2018`. [map_check.py](map_check.py) rebuilds them from file lengths and order alone, and [Zer0dot's join](../../SOURCES.md#s207r-artifact-audit) names the same row for 1,375 of its 1,382 links.

| Block (rate, channels) | Clips | Rows, dates | Platform (inferred) |
| --- | ---: | --- | --- |
| 44.1 kHz mono | 362 | 611–972, 12 dates in Jan–Mar 2005 | boat |
| 44.1 kHz stereo | 25 | 981–1011, 6 and 9 Mar 2005 | boat |
| 48 kHz stereo | 774 | 1040–3537, 19 dates in 2008–2010 | boat |
| 96 kHz stereo | 42 | 1818–3562, 15 Feb 2007 and 24 Jan 2010 | boat |
| 120 kHz stereo | 200 | 4932–5132, 2 Mar 2015 | tag (DTAG) |

For each clip, a fixed detector finds clicks: band-pass 2–20 kHz, envelope, peaks above 15 median absolute deviations and 5% of the clip maximum, at least 5 ms apart. The row's click pattern is then placed with its first click at 0.5 s ± 5 ms (the crop rule), allowing a 1% time-scale error and a 2 ms tolerance per click. The share of row clicks found is f. The same is done for 40 rows with the same click count from other dates (decoys). The detector was tuned on odd-numbered 44.1 kHz mono and 120 kHz clips only.

The [frozen rule](PLAN.md#decision-rule-per-clip):

- **Unreadable:** fewer than three detections, or more than a quarter of the decoys also fit.
- **Supported:** f ≥ 0.8.
- **Contradicted:** f < 0.5, and the pattern also fails to fit anywhere else in the clip.
- **Unclear:** otherwise.

A block is **contradicted** if its date-bootstrap upper bound is below half the positive-control rate and contradicted clips outnumber supported ones.

## Support at the crop

| Block | Supported / readable | Rate, Wilson 95% | Date bootstrap 95% | Decoy chance | Contradicted | Frozen verdict |
| --- | ---: | --- | --- | ---: | ---: | --- |
| 44.1 kHz mono, positive control | 328/348 | 94.3% [91.3, 96.2] | [91.2, 98.5] | 2.3% | 12 | supported |
| 120 kHz, positive control | 181/199 | 91.0% [86.2, 94.2] | one date | 1.6% | 13 | supported |
| 96 kHz | 25/38 | 65.8% [49.9, 78.8] | [0, 67.6], two dates | 2.0% | 10 | unresolved |
| **44.1 kHz stereo** | **0/21** | 0% [0, 15.5] | [0, 0] | 0.0% | 21 | **contradicted** |
| **48 kHz** | **1/695** | 0.14% [0.03, 0.81] | [0.0, 0.3] | 0.2% | 626 | **contradicted** |

The unit is the clip. Clips that share audio are not independent, so the date bootstrap resamples whole dates. At 48 kHz, 18 of 19 dates have no supported clip; the one supported clip is from 4 March 2010. The pattern placed anywhere in a 48 kHz clip fits 6.2% of the time, against 5.9% for decoys. The 96 kHz block is unresolved only because a two-date bootstrap is degenerate. On 15 February 2007, 25 of 40 clips are supported, and 25 of 26 free fits lie within 15 ms of the anchor, so these are coda crops with more noise.

## The crop edges, without any row

The crop rule puts the first and last clicks 0.5 s from the file's start and end. The [edge test](edge_rank.py) needs no table row and no threshold. It ranks the strongest envelope value within 5 ms of each edge against 36 displaced positions (±25 to ±450 ms). A faint coda masked by a loud click elsewhere would still rank high. This test was added after the frozen result (exploratory).

| Clips | Start edge in the top 10% | End | Both |
| --- | --- | ---: | ---: |
| 120 kHz, scored | 93.0% [88.5, 95.8] | 92.0% | 86.4% |
| 44.1 kHz mono, scored | 80.9% [76.6, 84.7] | 83.7% | 71.8% |
| 96 kHz, scored | 61.9% [46.8, 75.0] | 61.9% | 57.1% |
| **48 kHz, scored** | **9.0% [7.2, 11.3]** | **9.9%** | **0.8%** |
| **44.1 kHz stereo, scored** | **8.0% [2.2, 25.0]** | **4.0%** | **0%** |
| 48 kHz without a row (clips 1430–1501) | 8.3% [3.9, 17.0] | 15.3% | 0% |
| 120 kHz without a scored row (20 clips) | 90.0% [69.9, 97.2] | 95.0% | 90.0% |
| Chance | 10% | 10% | 1% |

The 48 kHz and 44.1 kHz stereo files carry clicks, but nothing marks the crop edges. The 48 kHz clips that no row pairs with look the same, so this is a property of the files, not of the pairing. A thresholded version (a detection within 5 ms of the edge) agrees: 7.5% at 48 kHz against 9.5% at displaced positions, and 91–94% against 6–13% in the positive controls.

## Why the pairing itself holds

- **Length.** File length minus one second equals the row's `Duration` within 0.6 ms for all 1,403 pairs (within 0.03 ms outside 48 kHz). Only 46 of the 1,501 clips have a single row of matching length (median 9 candidates), so the pairing rests on order. The longest chain in which clip and row numbers both rise reproduces all 1,403 pairs. On clips 1423–1501, which no row pairs with, such a chain is no longer than with shuffled clip order (36 against 29–40 links).
- **Shared audio.** Using [our overlap finder](overlap.py), we recover the 599 pairs of [#83](https://github.com/DenisSergeevitch/whales2human/pull/83) exactly. Two clips with ≥ 50 ms of identical samples come from one recording. All **349 of 349** such 48 kHz pairs, and 114 of 114 at 44.1 kHz mono, pair with rows of one date. Swapping one member for the clip at the same distance on a random side gives 263 on average (95th percentile 274, maximum 282 of 1,000 draws; p = 0.001).
- **Row order.** Within a date, row order does not follow audio order, even in the positive controls (66 of 112 and 18 of 57 pairs), so it cannot test the pairing.

So the pairs have the right length, date and order, but the audio was not cut around the paired coda. A wrong start time at cutting or a wrong source file would produce this (inferred). The release does not let us tell which.

## Artefact checks

All are reported in [summarize.py](summarize.py) and [group_search.py](group_search.py). None changes the frozen rule.

1. **Several whales and echoes.** Extra detections cannot hide a present coda, since unmatched detections cost nothing. On 478 sparse 48 kHz clips (at most n + 2 detections in the coda window) support is 0%. The sparse positive-control clips give 84% (73 clips) and 76% (38 clips). Repeated constant-delay copies (2–60 ms) are rarer at 48 kHz (37%) than in the positive controls (70% and 81%).
2. **A dead channel.** Each 48 kHz channel alone gives 0.1%. The 87 clips with one channel at least 30 dB down give 0%.
3. **The paired row elsewhere.** Clips that share audio can be laid on one time line. Searched across its whole group (48 kHz median span 3.1 s, up to 9.7 s), the paired row fits in 40 of 774 clips, against 6.1% for decoys. None of the 27 fits inside a 48 kHz clip lies within 15 ms of the anchor. They scatter from −0.47 to +0.49 s. In the positive controls 311 of 336 and 178 of 180 fits lie within 5 ms of the anchor.
4. **Sample rate.** The headers give 48,000 Hz, which fits the length rule. Time scales of 44.1/48, 48/44.1, 0.5, 2 and 0.97–1.03 in steps of 0.005 give 0% anchored support at 48 kHz at every scale, and 1–5% placed freely, the decoy level. The positive controls peak sharply at a scale of 1.000 (91% and 90%).
5. **A shifted pairing.** Rows ±1 to ±20 lines from the paired one reach at most 0.4% at 48 kHz, and 0% within ±3. In the positive controls the paired row gives 92% and 91%, its neighbours 4–22%.

## Can the right coda be found from the audio?

No. The [frozen recovery rule](PLAN.md#phase-2-only-if-a-48k-or-441k-stereo-verdict-is-contradicted) matched every DominicaCodas row of the block's years against each clip, using click times only. A confident match needs at least five clicks, f ≥ 0.9, and every other row at least two clicks lower.

- **Positive controls.** At 44.1 kHz mono, 38 of 362 clips get a confident match: 20 of 20 correct on odd clips and 17 of 18 on held-out even clips. At 120 kHz, 21 of 200, all correct (12/12 and 9/9). Rows from years absent from S07, where no true match exists, give 0 and 1.
- **48 kHz.** 3 of 774 clips get a confident match, none of them the paired row, and none with a `Duration` that fits the clip (515 → 1426, 714 → 2636, 733 → 3967). 44.1 kHz stereo gives 0 of 25.
- **Exploratory variants.** Placing the pattern anywhere gives 8 confident 48 kHz matches. Restricting candidates to the clip's own date gives 1 anchored and 7 free. None of them has a `Duration` that fits the clip. Five of the seven come from one run on 12 February 2010 (clips 514–519) and match the row just before the paired one, but only one of them at the anchor. With own-date candidates the positive controls recover 77 of 78 and 29 of 29.

This is an evidence gap. The correct audio for these rows needs the DSWP source recordings and coda start times, which the public table does not include. No corrected map was written.

## What this changes elsewhere

- **[W04](../../discoveries/fourth-click.md).** Counts unchanged. Its audio example is the 120 kHz clip 1301, and its "older Dominica" row is scored on table rows, not audio. But three of its four historical sharp sevens (rows 1315, 1610 and 1611) pair with 48 kHz clips 490, 655 and 656, whose audio does not contain them. The fourth (row 3842) has no clip. So these historical hits cannot be audited from S07. [Our reimplementation](w04_rows.py) of the W04 rule matches `fourth-by-day.csv` on all 43 historical dates.
- **[T-133](../../theories/failed/window-timing.md) ([#133](https://github.com/DenisSergeevitch/whales2human/pull/133)).** Its near-zero end-pulse excess at 48 kHz (+0.14 points) and 44.1 kHz stereo (+4.03) is what files without a click at the crop edge give. Its "failed cross-format test" therefore coincides with how the clips were cut, rather than with format acoustics alone (inferred). The frozen verdict stands. Post hoc arithmetic on its own table, with formats chosen after this audit, gives 110/304 against 132/10,944 displaced (+35.0 points) on 44.1 kHz mono and 96 kHz. That is not a test and changes nothing on T-133.
- **[Zer0dot's join](../../SOURCES.md#s207r-artifact-audit).** 781 of its 1,382 links (756 at 48 kHz, 25 at 44.1 kHz stereo) point to clips whose audio was not cut around the linked coda. It names the same row as the map here for 775 of them. Its README reads the low exact click count on its 1,183 towed clips (12.2%) as multipath. Those clips include these 781, so the cut is a likelier main cause (inferred). The type CNN and probes of [T-207](../translator/README.md) were fitted on these labels, and those claims are already retired.
- **[#162](https://github.com/DenisSergeevitch/whales2human/pull/162).** Its [lead-runs plan](../lead-runs/PLAN.md) found "no common S01 catalogue solution" for the six long 48 kHz overlap groups. That is expected if these files are not coda crops.
- **[#83](https://github.com/DenisSergeevitch/whales2human/pull/83)** uses no labels, and its overlap counts are reproduced here. The draft [#63](https://github.com/DenisSergeevitch/whales2human/pull/63) has no transfer hit in S07. Its pooled positive control includes 2008–2010 rows, whose clips lack their codas.

## What this cannot show

- It does not show where the annotated codas are, or whether the files hold other codas from the same encounters.
- It cannot separate a wrong start time from a wrong source file.
- It says nothing about the DominicaCodas table itself. The rows' timings and labels are untouched. Only their pairing with these audio files fails.
- The detector can miss faint clicks. The same detector finds 91–94% in the positive controls, and the edge test needs no detector. The 96 kHz block is noisier and not part of the claim.
- Clips sharing audio are not independent, and the 48 kHz block holds 19 dates. All checks reanalyse one public release. Replication would need the source recordings.

## Plan, changes after scoring and checks

- The [plan](PLAN.md) is this branch's first commit. It was written before any 48 kHz, 44.1 kHz stereo or 96 kHz clip was scored, and its last line holds the SHA-256 of the lines above it (`dcc5f1c7…`). The file's SHA-256 is `d0f83ede…`. It was committed unchanged. Before freezing we had seen #133's table, #162's text, an earlier exploratory rhythm check of our own on the same clips, and a sanity look at 40 + 40 positive-control clips. The plan names our working files: "IDS2" is that earlier check, whose pairing is now committed as [clip-rows.csv](clip-rows.csv), and "R2" an independent rebuild of the same pairing. Commit times are consistent with the freeze, but they cannot prove it.
- After the frozen result we added the edge test, the group search, free placement in recovery, the own-date recovery variant and the W04 locator check. All are labelled exploratory. The plan's recovery variant with all DominicaCodas rows as candidates was not run.
- For publication, the scripts now read public inputs (the committed map instead of session files, and the standard-library WAV reader instead of soundfile). Every output kept its bytes. The comparison with Zer0dot's join in [overlap_check.py](overlap_check.py) first converted its `codaNUM` column as `line − 1`. That is wrong from row 4932 on, where `codaNUM2018` equals the line. The fix changes that side output only (120 kHz).
- [check.py](check.py) is a separate implementation of the classes, the support table and the edge test. It imports none of these scripts. It has its own WAV reading, smoothing, peak picking, matching (a full offset grid for free placement), decoy draw and Wilson bounds. It agrees on 1,402 of 1,402 clip classes and 1,501 of 1,501 edge ranks. The same agent wrote it in the same session, so it checks the calculation, not the choices.

## Credit

- **Audio.** Orr Paradise, Pranav Muralikrishnan, Liangyuan Chen, Hugo Flores García, Bryan Pardo, Roee Diamant, David F. Gruber, Shane Gero and Shafi Goldwasser released the clips with [WhAM](https://arxiv.org/abs/2512.02206) ([S07](../../SOURCES.md#s07-wham-clips), CC BY 4.0). The Dominica Sperm Whale Project recorded them.
- **Rows.** `DominicaCodas.csv` comes from Sharma, Gero and colleagues with Project CETI and the Dominica Sperm Whale Project ([S01](../../SOURCES.md#s01-dominica-dialogues)).
- **Earlier links.** Zer0dot's inferred links ([S207R](../../SOURCES.md#s207r-artifact-audit)) and the duration rule used in [#59](https://github.com/DenisSergeevitch/whales2human/pull/59).
- **Earlier symptoms.** [#133](https://github.com/DenisSergeevitch/whales2human/pull/133) (@GusevV1987) recorded the format split, [#162](https://github.com/DenisSergeevitch/whales2human/pull/162) found no catalogue solution for the 48 kHz groups, and [#83](https://github.com/DenisSergeevitch/whales2human/pull/83) (@weals-theater) found the shared audio we used.

No audio, table rows or third-party code are included.
