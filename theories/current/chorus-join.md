# T-PRNUM · Does an overlap between two other whales draw the tag wearer in?

Owner @OWNER · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · [Frozen plan](../../experiments/chorus-join-plan.md) · [Scorer](../../experiments/chorus_join.py) · [Independent check](../../experiments/chorus_join_check.py) · [Commands](../../experiments/README.md#t-prnum-chorus-join)

**Status: evidence gap, exploratory.** The verdict is unchanged by the post hoc review fixes listed in [Post hoc revisions](#post-hoc-revisions-after-review); the numbers below are the revised ones and the first-scored numbers are kept there. Overlaps between two non-wearer codas were too rare to test on the development dates. Only **one** date, 2015-03-02, supplied five or more scorable overlaps. The frozen minimum was two. The numbers below are reported so the next analyst can see them. They neither support nor retire the idea.

## The question

A tag records the whale carrying it (the *wearer*) and other whales nearby. One whale cannot produce two overlapping click trains. When two non-wearer codas overlap on the wearer's tag, at least two other whales are calling at once, unless one row is an echo or a duplicate annotation. We asked whether the wearer is then more likely to start its own coda within 3 s of the later-ending coda's last click. The comparison is a non-wearer coda that overlapped no other non-wearer coda. The model also accounts for the wearer's own recent calling and for how many other codas had just been heard.

- **Prediction time:** the last click of the later-ending coda. Both codas have finished by then.
- **Outcome:** an annotated wearer coda starting in the next 3 s. A "no" requires another annotated coda (any role) on that tag and recording starting within 30 s after the 3 s horizon (post hoc fix 4; the frozen rule accepted any later coda, however late). Otherwise the outcome is unknown. It means "no annotated wearer start", not silence.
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
| Wearer already calling (post hoc fix 2 adds a wearer coda still running at the episode start) | 228 | 61 |
| Cross-view duplicate in history | 67 | 40 |
| Cross-view duplicate in target | 1 | 1 |
| **Retained** (overlapped + single) | **356** (26 + 330) | **75** (0 + 75) |
| **Total** | **1,876** | **634** |

Retained development cases: 340 with a known outcome and 16 unknown (1 overlapped, 15 single). Before fix 4: 343 known and 13 unknown.

**Cross-view duplicates.** On each date we compared every wearer coda with every coda on the other tags. Equal click counts with every gap within 2 ms flagged 457 rows on both sides, 281 of them wearer rows. Blocking every case whose history or 3 s target touched a flagged row removed **68 development cases** (67 history, 1 target; 72 in the first-scored version) and 41 later cases. The target block is the only eligibility check that looks past the prediction time. It is counted separately.

| Date | Known cases | Overlapped (wearer started / n) | Single (wearer started / n) |
| --- | ---: | ---: | ---: |
| 2014-04-16 | 37 | 0/3 | 4/34 |
| 2014-04-24 | 6 | 0/0 | 4/6 |
| 2014-04-29 | 0 | – | – |
| 2015-03-02 | 212 | 6/17 | 67/195 |
| 2015-03-19 | 28 | 1/1 | 9/27 |
| 2015-03-26 | 41 | 1/4 | 13/37 |
| 2015-03-31 | 16 | 0/0 | 4/16 |
| **All** | **340** | **8/25** | **101/315** |

2015-03-02 has a single tag view (sw061b), which carries 17 of the 25 known overlaps. The later, already spent dates supplied **no** retained overlap at all. Before freezing the plan we counted about 78 development overlaps by prevalence alone (no outcomes). After the screens, 26 remained (27 in the first-scored version). Each of the 66 "still in progress" exclusions is the earlier-ending member of an overlap. By design, only the later-ending member can be a case. Other overlaps fell to the wearer-timing, close-voice and duplicate rules.

## What the numbers show (not a verdict)

- Raw contrast, stratified by tag view: overlapped − single **+0.008** (date bootstrap 95% −0.085 to +0.242). The date-stratified value is +0.004. (Before fix 4: +0.011 and +0.008.)
- Leave-one-date-out Brier gain from adding the overlap: **−0.00190**. It was positive on 3/6 dates, and the overlap coefficient was positive in only 1/6 folds. Within tag-and-recording shuffle: p = 0.861 (1,000 shuffles). (Before fix 4: −0.00181, 2/6, 2/6, p = 0.847.)
- Dominant date 2015-03-02 dropped from training and testing, then refit: gain −0.00568, tag-stratified difference +0.003, overlapped 2/8 vs single 34/120 (coefficient positive in 4/5 folds).
- Coverage bounds: with unknowns counted as starts, gain −0.00064 and difference +0.002 (before fix 4: +0.012). With unknowns counted as no start, gain −0.00182 and difference +0.013 (this bound equals the earlier coverage rule's three non-replies plus the old unknowns, so it is unchanged).
- **Rival class (descriptive).** Single codas that began within 2 s of the previous non-wearer coda's end were followed by a wearer start in **28/50** cases. Overlaps were followed by one in 8/25 cases. The tag-stratified difference is −0.223 (before fix 4: 28/51, −0.213). In these data, a close succession of other whales' codas was followed by wearer calling at least as often as an overlap. This is consistent with a density or turn-taking explanation. It does not identify one.
- Run position and anchors: see the [post hoc diagnostics](#post-hoc-diagnostics-reported-not-scored). Only 187 distinct wearer codas anchor the 340 known cases. Singles right after the wearer's coda drew far more wearer starts than later ones, and an overlap can never be first.
- Every overlapped case had a measured IPI for both codas (0/25 unknown). Thirteen candidate overlaps were dropped because the two codas' IPIs were within 0.10 ms and might be a single voice.

## Counterexamples and ambiguity

- sw078c row 1504, 2015-03-19: the only overlap on that tag, and the wearer started within 3 s.
- sw106a, 2014-04-16: the wearer did not start after any of its three overlaps (0/3), against 1/24 after single codas.
- On sw061b, consecutive rows such as 460/461 and 465/466 are short overlapping pairs. A tag cannot show whether both sources were near the wearer, or whether one was distant.

## Limits

- **Evidence gap**: one tag on one date carries 17 of the 25 known overlaps.
- The test is exploratory and reuses recordings already analysed by many PRs.
- Overlap is measured only in annotated rows. Overlaps missed by annotators, and codas that were never annotated, are unknown, not absent.
- No sensor time series are used.
- A tag shows what reached it and what annotators marked, not what the wearer attended to.

## Post hoc revisions (after review)

A pre-publication review (reusing the findings on the closely related #386) found three defects in both the scorer and the checker; a later self-review (findings first raised on the sibling #403, which reuses this code) added two more (fixes 4 and 5). They were fixed **after the first scoring**, so every change below is post hoc. The frozen plan is unchanged; these are recorded deviations from it. Each fix has a synthetic self-test in both scripts.

1. **Incomplete gap vectors.** S19A stores at most `ICI1`–`ICI40`. One row, sw061b CSV line 396 (a 54-click wearer coda, REC sw061b002_14375), needs 53 gaps; the first version set the 13 missing gaps to 0, so its end was only the end of the recoverable prefix (its stored `ICI40` is itself 0). Such a coda now has an unknown end, bounded below by the prefix end and, for a wearer coda only, above by the next wearer start on the same tag and REC (one whale cannot overlap itself). A case abstains as `coda end unknown` if the cue is incomplete or if any other incomplete coda had started by t0 and could end at or after t0 − 30 s. Incomplete codas can no longer match as echoes or cross-view duplicates. This removed 18 development candidates (6 previously retained: 1 overlapped, 5 single; all on sw061b, 2015-03-02).
2. **Wearer already calling.** The frozen check 6 only caught a wearer coda *starting* in [episode start, t0]. A wearer coda that started earlier and was still running at the episode start (so at the cue start, or even at t0) is not "finished by t0", so check 2 never saw it either, and the case was kept although the wearer was calling during the cue. Such a coda now also triggers `wearer already calling` (self-test: cue [3.0, 3.8] s with a wearer coda [2.9, 4.9] s). This moved 27 development candidates (23 previously retained singles, 4 previously `duplicate in history`) and 15 later ones to this exclusion. No overlapped case changed.
3. **IPI band edges in exact arithmetic.** The close-voice screen (IPIs within 0.10 ms) compared float medians with a 1e-9 tolerance. It now uses exact rational arithmetic: `Fraction` of the stored decimal strings, exact medians, and an inclusive edge at exactly 1/10 ms. The float rule is kept as a labelled sensitivity (`--float-ipi` in the checker; the scorer prints the comparison). IPIs are stored on a 1/125 ms grid on sw115b, sw133b and sw134a and on a 1/120 ms grid on the other tags (strings rounded to 1–7 decimals), so a 0.10 ms difference is representable on both grids. Of 259 overlapping non-wearer pairs with both IPIs, 4 differ by exactly 0.10 ms (sw090a rows 2086/2087 and 2089/2090, sw090b 2535/2536, sw100b 3059/3060) and no other pair lies within 0.001 ms of the edge. All four were already excluded as `no recent wearer coda`. **No disposition or number changed** (0 of 2,510 dispositions differ from the float rule).
4. **Coverage of a non-reply.** The frozen rule counted a case as "no wearer start" (y = 0) if *any* later coda on the tag and REC started after the horizon, even thousands of seconds later. S19A annotations are partial, so a far-off coda does not show that the 3 s window was annotated. A non-reply now needs another annotated coda (any role) on the same tag and REC starting in (t0 + 3, t0 + 33] s, the plan's 30 s window length; otherwise the outcome is unknown. The 30 s length follows the rule adopted on #403, which we could not re-inspect for this revision. The earlier rule is kept as a labelled sensitivity (`--coverage-any` in both scripts; it reproduces the after-fixes-1–3 dispositions exactly). Self-tests put the next coda exactly at the 30 s edge (known 0), 0.5 s past it and 1,000 s past it (unknown). **3 of 234 development non-replies become unknown** (all single cues on sw061b, 2015-03-02, CSV rows 456, 1176 and 1231, whose next annotated coda started 65 s, 760 s and 2,732 s after the horizon); no overlapped case and no later-date case changed. Of the 234 development non-replies, the next coda started a median 1.2 s after the horizon.

| Development number | First scored | After fix 1 | After fixes 1–2 (= after fixes 1–3) | After fixes 1–4 |
| --- | ---: | ---: | ---: | ---: |
| Retained (overlapped + single) | 385 (27 + 358) | 379 (26 + 353) | 356 (26 + 330) | 356 (26 + 330); 340 known |
| Known: overlapped / single wearer starts | 9/26 · 111/345 | 8/25 · 106/340 | 8/25 · 101/318 | 8/25 · 101/315 |
| Tag-stratified MH difference | +0.028 | +0.013 | +0.011 | +0.008 |
| Date-mean Brier gain (dates positive) | −0.00190 (3/6) | −0.00189 (3/6) | −0.00181 (2/6) | −0.00190 (3/6) |
| Shuffle p | 0.862 | 0.867 | 0.847 | 0.861 |
| Dominant-date refit: gain; MH | −0.00489; −0.005 | −0.00489; −0.005 | −0.00568; +0.003 | −0.00568; +0.003 |
| Close-succession class; MH overlapped − close | 31/54; −0.204 | 30/53; −0.228 | 28/51; −0.213 | 28/50; −0.223 |
| Verdict | evidence gap | evidence gap | evidence gap | evidence gap |

### Post hoc diagnostics (reported, not scored)

Also requested by the review, and chosen after the outcomes were known. They are descriptive, they do not enter the verdict, and they were not reproduced by the independent checker (`--diagnostics` in the scorer prints them).

- **IPI scatter.** Of 789 consecutive, non-overlapping non-wearer codas starting less than 3 s after the previous one ended (both IPIs known), 422 (0.535) differ by more than 0.10 ms. Among the 449 pairs with the same S19A `Whale` label (a per-deployment role number, used only here) the share is 155/449 (0.345); among 340 pairs with different labels it is 267/340 (0.785). So even codas assigned to one caller often differ by more than the 0.10 ms band. The band is therefore a duplicate screen, not a voice identity rule; the two-voice reading of an overlap rests on the fact that one whale cannot overlap itself. All 25 known overlaps differ by at least 0.154 ms (median 0.400 ms), and none has a partner with the same `Whale` label.
- **Effective sample size.** The 340 known cases hang on only **187 distinct answered wearer codas** (anchors); the 25 overlaps on **17** anchors. Keeping the first cue per anchor leaves overlapped 4/10 vs single 78/177 (tag-stratified MH −0.092), with one date meeting the 5/5 minimum. (Before fix 4: 343 on 188; 78/178, −0.088.)
- **Position in the non-wearer run (competing explanation).** Count the non-wearer codas finished since the anchor, including the cue. An overlap is necessarily at position 2 or later. Wearer starts follow the first non-wearer coda after the anchor far more often (single 78/177 = 0.44) than later ones (single 23/138 = 0.17). Restricted to position ≥ 2, overlapped 8/25 vs single 23/138, MH +0.125 stratified by tag and +0.111 stratified by tag × position (2, 3, 4+). By position: 2: 4/10 vs 9/51; 3: 2/4 vs 7/29; 4+: 2/11 vs 7/58. (Before fix 4: 78/178, 23/140, +0.128, +0.117, position 2 singles 9/53.)
- **Reading.** The frozen overlapped-vs-single contrast mixes run positions, and position alone moves the wearer-start rate by more than the overlap contrast. Within position, overlaps were followed by wearer starts more often. This comparison was chosen after seeing outcomes, rests on 25 overlaps on 17 anchors (17 overlaps on one tag), and cannot count as support. **The verdict stays an evidence gap.**

## Next decisive test

Rerun the scorer, with the post hoc fixes, on new tag deployments annotated for all audible voices. Each of at least two independent dates needs five or more overlaps. Before scoring, freeze two rivals: the close-succession class, because it was at least as strongly followed by wearer calling here, and a **run-position-matched** single comparison (position ≥ 2, stratified by position), because position strongly changed the wearer-start rate. Count anchors, not only cases.
