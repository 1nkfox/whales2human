# T-PRNUM · Does an overlap between two other whales draw the tag wearer in?

Owner @OWNER · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · [Frozen plan](../../experiments/chorus-join-plan.md) · [Scorer](../../experiments/chorus_join.py) · [Independent check](../../experiments/chorus_join_check.py) · [Commands](../../experiments/README.md#t-prnum-chorus-join)

**Status: evidence gap, exploratory.** The verdict is unchanged by the post hoc review fixes listed in [Post hoc revisions](#post-hoc-revisions-after-review); the numbers below are the revised ones and the first-scored numbers are kept there. Overlaps between two non-wearer codas were too rare to test on the development dates. Only **one** date, 2015-03-02, supplied five or more scorable overlaps. The frozen minimum was two. The numbers below are reported so the next analyst can see them. They neither support nor retire the idea.

## The question

A tag records the whale carrying it (the *wearer*) and other whales nearby. One whale cannot produce two overlapping click trains. When two non-wearer codas overlap on the wearer's tag, at least two other whales are calling at once, unless one row is an echo or a duplicate annotation. We asked whether the wearer is then more likely to start its own coda within 3 s of the later-ending coda's last click. The comparison is a non-wearer coda that overlapped no other non-wearer coda. The model also accounts for the wearer's own recent calling and for how many other codas had just been heard.

- **Prediction time:** the last click of the later-ending coda. Both codas have finished by then.
- **Outcome:** an annotated wearer coda starting in the next 3 s. A "no" requires that annotation continued past the 3 s horizon on that tag and recording. Otherwise the outcome is unknown. It means "no annotated wearer start", not silence.
- **Expected direction:** more wearer starts after an overlap. The opposite direction counts as failure, not support.
- **Strongest rival:** a busy scene. Overlaps occur when many codas are produced, which could raise wearer calling whatever the overlap.

## Data

[S19A](../../SOURCES.md#s19a-retagged-deployment) (Assayag, Gero, Paradise and Diamant 2026, DSWP recordings) gives coda times, click gaps, pulse intervals and the wearer flag. [S01](../../SOURCES.md#s01-dominica-dialogues) (Sharma et al. 2024) `DominicaCodas.csv` supplies only each tag's date. The date-to-tag table is printed by the scorer. For example, sw061b is 2015-03-02, 115b is 2016-04-24, 133a and 133b are 2016-05-12 and 134a is 2016-05-13.

## Counts (development dates)

Each non-wearer coda on a tag is one candidate. Exclusions in the frozen order, with the post hoc "coda end unknown" check (fix 1) placed first:

| Disposition | Development | Later (spent) |
| --- | ---: | ---: |
| No focal label (sw133b) | 0 | 157 |
| Coda end unknown (post hoc, fix 1) | 18 | 0 |
| No wearer coda in the last 30 s | 863 | 234 |
| Cue overlaps a wearer coda | 262 | 64 |
| Another non-wearer coda still in progress at t0 | 66 | 1 |
| Overlap may be an echo (same rhythm) | 0 | 0 |
| Overlap with a voice within 0.10 ms IPI | 13 | 1 |
| Overlap partner overlaps a wearer coda | 2 | 0 |
| Wearer already calling | 201 | 46 |
| Cross-view duplicate in history | 71 | 40 |
| Cross-view duplicate in target | 1 | 1 |
| **Retained** (overlapped + single) | **379** (26 + 353) | **90** (0 + 90) |
| **Total** | **1,876** | **634** |

Retained development cases: 365 with a known outcome and 14 unknown (1 overlapped, 13 single).

**Cross-view duplicates.** On each date we compared every wearer coda with every coda on the other tags. Equal click counts with every gap within 2 ms flagged 457 rows on both sides, 281 of them wearer rows. Blocking every case whose history or 3 s target touched a flagged row removed **72 development cases** (71 history, 1 target) and 41 later cases. The target block is the only eligibility check that looks past the prediction time. It is counted separately.

| Date | Known cases | Overlapped (wearer started / n) | Single (wearer started / n) |
| --- | ---: | ---: | ---: |
| 2014-04-16 | 41 | 0/3 | 5/38 |
| 2014-04-24 | 6 | 0/0 | 4/6 |
| 2014-04-29 | 0 | – | – |
| 2015-03-02 | 231 | 6/17 | 71/214 |
| 2015-03-19 | 29 | 1/1 | 9/28 |
| 2015-03-26 | 42 | 1/4 | 13/38 |
| 2015-03-31 | 16 | 0/0 | 4/16 |
| **All** | **365** | **8/25** | **106/340** |

2015-03-02 has a single tag view (sw061b), which carries 17 of the 25 known overlaps. The later, already spent dates supplied **no** retained overlap at all. Before freezing the plan we counted about 78 development overlaps by prevalence alone (no outcomes). After the screens, 26 remained (27 in the first-scored version). Each of the 66 "still in progress" exclusions is the earlier-ending member of an overlap. By design, only the later-ending member can be a case. Other overlaps fell to the wearer-timing, close-voice and duplicate rules.

## What the numbers show (not a verdict)

- Raw contrast, stratified by tag view: overlapped − single **+0.013** (date bootstrap 95% −0.087 to +0.228). The date-stratified value is +0.013.
- Leave-one-date-out Brier gain from adding the overlap: **−0.00189**. It was positive on 3/6 dates, and the overlap coefficient was positive in only 1/6 folds. Within tag-and-recording shuffle: p = 0.867 (1,000 shuffles).
- Dominant date 2015-03-02 dropped from training and testing, then refit: gain −0.00489, tag-stratified difference −0.005, overlapped 2/8 vs single 35/126.
- Coverage bounds: with unknowns counted as starts, gain −0.00086 and difference +0.013. With unknowns counted as no start, gain −0.00187 and difference +0.016.
- **Rival class (descriptive).** Single codas that began within 2 s of the previous non-wearer coda's end were followed by a wearer start in **30/53** cases. Overlaps were followed by one in 8/25 cases. The tag-stratified difference is −0.228. In these data, a close succession of other whales' codas was followed by wearer calling at least as often as an overlap. This is consistent with a density or turn-taking explanation. It does not identify one.
- Every overlapped case had a measured IPI for both codas (0/25 unknown). Thirteen candidate overlaps were dropped because the two codas' IPIs were within 0.10 ms and might be a single voice.

## Counterexamples and ambiguity

- sw078c row 1504, 2015-03-19: the only overlap on that tag, and the wearer started within 3 s.
- sw106a, 2014-04-16: the wearer did not start after any of its three overlaps (0/3), against 2/27 after single codas.
- On sw061b, consecutive rows such as 460/461 and 465/466 are short overlapping pairs. A tag cannot show whether both sources were near the wearer, or whether one was distant.

## Limits

- **Evidence gap**: one tag on one date carries 17 of the 25 known overlaps.
- The test is exploratory and reuses recordings already analysed by many PRs.
- Overlap is measured only in annotated rows. Overlaps missed by annotators, and codas that were never annotated, are unknown, not absent.
- No sensor time series are used.
- A tag shows what reached it and what annotators marked, not what the wearer attended to.

## Post hoc revisions (after review)

A pre-publication review (reusing the findings on the closely related #386) found three defects in both the scorer and the checker. They were fixed **after the first scoring**, so every change below is post hoc. The frozen plan is unchanged; these are recorded deviations from it. Each fix has a synthetic self-test in both scripts.

1. **Incomplete gap vectors.** S19A stores at most `ICI1`–`ICI40`. One row, sw061b CSV line 396 (a 54-click wearer coda, REC sw061b002_14375), needs 53 gaps; the first version set the 13 missing gaps to 0, so its end was only the end of the recoverable prefix (its stored `ICI40` is itself 0). Such a coda now has an unknown end, bounded below by the prefix end and, for a wearer coda only, above by the next wearer start on the same tag and REC (one whale cannot overlap itself). A case abstains as `coda end unknown` if the cue is incomplete or if any other incomplete coda had started by t0 and could end at or after t0 − 30 s. Incomplete codas can no longer match as echoes or cross-view duplicates. This removed 18 development candidates (6 previously retained: 1 overlapped, 5 single; all on sw061b, 2015-03-02).

| Development number | First scored | After fix 1 |
| --- | ---: | ---: |
| Retained (overlapped + single) | 385 (27 + 358) | 379 (26 + 353) |
| Known: overlapped / single wearer starts | 9/26 · 111/345 | 8/25 · 106/340 |
| Tag-stratified MH difference | +0.028 | +0.013 |
| Date-mean Brier gain (dates positive) | −0.00190 (3/6) | −0.00189 (3/6) |
| Shuffle p | 0.862 | 0.867 |
| Close-succession class; MH overlapped − close | 31/54; −0.204 | 30/53; −0.228 |
| Verdict | evidence gap | evidence gap |

## Next decisive test

Rerun the frozen scorer, unchanged, on new tag deployments annotated for all audible voices. Each of at least two independent dates needs five or more overlaps. Freeze the close-succession class as a second rival before scoring, because it was at least as strongly followed by wearer calling here.
