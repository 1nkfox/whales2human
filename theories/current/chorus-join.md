# T-PRNUM · Does an overlap between two other whales draw the tag wearer in?

Owner @OWNER · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · [Frozen plan](../../experiments/chorus-join-plan.md) · [Scorer](../../experiments/chorus_join.py) · [Independent check](../../experiments/chorus_join_check.py) · [Commands](../../experiments/README.md#t-prnum-chorus-join)

**Status: evidence gap, exploratory.** The verdict is unchanged by the post hoc review fixes listed in [Post hoc revisions](#post-hoc-revisions-after-review); the numbers below are the current ones (after fixes 1–5) and every earlier version is kept there. Overlaps between two non-wearer codas were too rare to test on the development dates. After fix 5 only **13** overlaps have a known outcome (the frozen minimum is 20), and only one date, 2015-03-02, supplies five. The frozen minimum was two such dates. **The direction of the raw contrast reversed with fix 5**: overlaps are now followed by wearer starts *less* often than single codas (3/13 vs 61/180, tag-stratified −0.084; it was +0.008 after fixes 1–4). Below the minimum data this is not a failure verdict either. The numbers are reported so the next analyst can see them. They neither support nor retire the idea.

## The question

A tag records the whale carrying it (the *wearer*) and other whales nearby. One whale cannot produce two overlapping click trains. When two non-wearer codas overlap on the wearer's tag, at least two other whales are calling at once, unless one row is an echo or a duplicate annotation. We asked whether the wearer is then more likely to start its own coda within 3 s of the later-ending coda's last click. The comparison is a non-wearer coda that overlapped no other non-wearer coda. The model also accounts for the wearer's own recent calling and for how many other codas had just been heard.

- **Prediction time:** the last click of the later-ending coda. Both codas have finished by then.
- **Outcome:** an annotated wearer coda starting in the next 3 s. A "no" requires another annotated coda (any role) on that tag and recording starting within 30 s after the 3 s horizon (post hoc fix 4; the frozen rule accepted any later coda, however late). Otherwise the outcome is unknown. It means "no annotated wearer start", not silence.
- **Expected direction:** more wearer starts after an overlap. The opposite direction counts as failure, not support.
- **Strongest rival:** a busy scene. Overlaps occur when many codas are produced, which could raise wearer calling whatever the overlap.

## Data

[S19A](../../SOURCES.md#s19a-retagged-deployment) (Assayag, Gero, Paradise and Diamant 2026, DSWP recordings) gives coda times, click gaps, pulse intervals and the wearer flag. [S01](../../SOURCES.md#s01-dominica-dialogues) (Sharma et al. 2024) `DominicaCodas.csv` supplies only each tag's date. The date-to-tag table is printed by the scorer. For example, sw061b is 2015-03-02, 115b is 2016-04-24, 133a and 133b are 2016-05-12 and 134a is 2016-05-13.

## Counts (development dates)

Each non-wearer coda on a tag is one candidate. Exclusions in the frozen order, with the post hoc "coda end unknown" check (fixes 1 and 5) placed first. After fixes 1–4 in brackets:

| Disposition | Development | Later (spent) |
| --- | ---: | ---: |
| No focal label (sw133b) | 0 | 157 |
| Coda end unknown (post hoc, fixes 1 and 5) | 682 [18] | 5 [0] |
| No wearer coda in the last 30 s | 558 [863] | 229 [234] |
| Cue overlaps a wearer coda | 185 [262] | 64 |
| Another non-wearer coda still in progress at t0 | 35 [66] | 1 |
| Overlap may be an echo (same rhythm) | 0 | 0 |
| Overlap with a voice within 0.10 ms IPI | 10 [13] | 1 |
| Overlap partner overlaps a wearer coda | 0 [2] | 0 |
| Wearer already calling (post hoc fix 2 adds a wearer coda still running at the episode start) | 133 [228] | 61 |
| Cross-view duplicate in history | 66 [67] | 40 |
| Cross-view duplicate in target | 1 | 1 |
| **Retained** (overlapped + single) | **206** (14 + 192) [356 (26 + 330)] | **75** (0 + 75) |
| **Total** | **1,876** | **634** |

Retained development cases: 193 with a known outcome and 13 unknown (1 overlapped, 12 single). After fixes 1–4: 340 known and 16 unknown; before fix 4: 343 and 13.

**Why fix 5 removes so much.** 603 of the 682 development `coda end unknown` exclusions rest only on a non-wearer coda with a stored 0 gap that started more than 30 s before the prediction time. Fix 1 leaves the end of an incomplete non-wearer coda unbounded, so it could in principle still be running. Two such rows on sw061b REC `sw061b00` (CSV rows 465 and 555) block 575 and 540 of those cases. A real missing gap of more than 30 s is implausible, but this analysis has no frozen bound on it, so the conservative rule stands. The scorer prints this attribution.

**Cross-view duplicates.** On each date we compared every wearer coda with every coda on the other tags. Equal click counts with every gap within 2 ms flagged 457 rows on both sides, 281 of them wearer rows. Blocking every case whose history or 3 s target touched a flagged row removed **67 development cases** (66 history, 1 target; 68 after fixes 1–4, 72 in the first-scored version) and 41 later cases. The target block is the only eligibility check that looks past the prediction time. It is counted separately.

| Date | Known cases | Overlapped (wearer started / n) | Single (wearer started / n) |
| --- | ---: | ---: | ---: |
| 2014-04-16 | 29 | 0/3 | 3/26 |
| 2014-04-24 | 6 | 0/0 | 4/6 |
| 2014-04-29 | 0 | – | – |
| 2015-03-02 | 75 | 1/5 | 29/70 |
| 2015-03-19 | 28 | 1/1 | 9/27 |
| 2015-03-26 | 39 | 1/4 | 12/35 |
| 2015-03-31 | 16 | 0/0 | 4/16 |
| **All** | **193** | **3/13** | **61/180** |

After fixes 1–4 the total was 340 known cases, 8/25 vs 101/315, with 2015-03-02 at 212 cases (6/17 vs 67/195). 2015-03-02 has a single tag view (sw061b). It now carries 5 of the 13 known overlaps (17 of 25 after fixes 1–4). The later, already spent dates supplied **no** retained overlap at all. Before freezing the plan we counted about 78 development overlaps by prevalence alone (no outcomes). After the screens, 14 remained (26 after fixes 1–4, 27 in the first-scored version). Each of the 35 "still in progress" exclusions is the earlier-ending member of an overlap. By design, only the later-ending member can be a case. Other overlaps fell to the end-unknown, wearer-timing, close-voice and duplicate rules.

## What the numbers show (not a verdict)

After fixes 1–5. The after-fixes-1–4 values are in brackets.

- Raw contrast, stratified by tag view: overlapped − single **−0.084** (date bootstrap 95% −0.1895 to +0.2414) [+0.008]. The date-stratified value is −0.084 [+0.004]. This is the opposite of the predicted direction.
- Leave-one-date-out Brier gain from adding the overlap: **−0.00583** [−0.00190]. It was positive on 2/6 dates [3/6], and the overlap coefficient was positive in only 1/6 folds [1/6]. Within tag-and-recording shuffle: p = 0.981 (1,000 shuffles) [0.861].
- Dominant date 2015-03-02 dropped from training and testing, then refit: gain −0.00691, tag-stratified difference +0.006, overlapped 2/8 vs single 32/110 [−0.00568, +0.003, 2/8 vs 34/120].
- Coverage bounds: with unknowns counted as starts, gain −0.00310 and difference −0.080 [−0.00064, +0.002]. With unknowns counted as no start, gain −0.00609 and difference −0.074 [−0.00182, +0.013].
- **Rival class (descriptive).** Single codas that began within 2 s of the previous non-wearer coda's end were followed by a wearer start in **12/17** cases. Overlaps were followed by one in 3/13 cases. The tag-stratified difference is −0.468 [28/50; −0.223]. In these data, a close succession of other whales' codas was followed by wearer calling more often than an overlap. This is consistent with a density or turn-taking explanation. It does not identify one.
- Run position and anchors: see the [post hoc diagnostics](#post-hoc-diagnostics-reported-not-scored). Only 121 distinct wearer codas anchor the 193 known cases [187 for 340]. Singles right after the wearer's coda drew far more wearer starts than later ones, and an overlap can never be first.
- Every overlapped case had a measured IPI for both codas (0/13 unknown). Ten candidate overlaps were dropped because the two codas' IPIs were within 0.10 ms and might be a single voice [13].

## Counterexamples and ambiguity

- sw078c row 1504, 2015-03-19: the only overlap on that tag, and the wearer started within 3 s.
- sw106a, 2014-04-16: the wearer did not start after any of its three overlaps (0/3), against 1/21 after single codas.
- On sw061b, consecutive rows such as 460/461 are short overlapping pairs. A tag cannot show whether both sources were near the wearer, or whether one was distant. The pair 465/466, which was a case before fix 5, now abstains: row 465 stores a 0 gap, so its end is unknown.

## Limits

- **Evidence gap**: 13 known overlaps on 7 anchors; no date apart from 2015-03-02 reaches five.
- The test is exploratory and reuses recordings already analysed by many PRs.
- Overlap is measured only in annotated rows. Overlaps missed by annotators, and codas that were never annotated, are unknown, not absent.
- Fix 5 treats a stored 0 gap as missing, and the unbounded end of such a non-wearer coda removes most sw061b cases (see above). Rows with tiny but non-zero gaps (a few microseconds, for example sw061b rows 110 and 182) are kept as stored.
- No sensor time series are used.
- A tag shows what reached it and what annotators marked, not what the wearer attended to.

## Post hoc revisions (after review)

A pre-publication review (reusing the findings on the closely related #386) found three defects in both the scorer and the checker; a later self-review (findings first raised on the sibling #403, which reuses this code) added two more (fixes 4 and 5). They were fixed **after the first scoring**, so every change below is post hoc. The frozen plan is unchanged; these are recorded deviations from it. Each fix has a synthetic self-test in both scripts.

1. **Incomplete gap vectors.** S19A stores at most `ICI1`–`ICI40`. One row, sw061b CSV line 396 (a 54-click wearer coda, REC sw061b002_14375), needs 53 gaps; the first version set the 13 missing gaps to 0, so its end was only the end of the recoverable prefix (its stored `ICI40` is itself 0). Such a coda now has an unknown end, bounded below by the prefix end and, for a wearer coda only, above by the next wearer start on the same tag and REC (one whale cannot overlap itself). A case abstains as `coda end unknown` if the cue is incomplete or if any other incomplete coda had started by t0 and could end at or after t0 − 30 s. Incomplete codas can no longer match as echoes or cross-view duplicates. This removed 18 development candidates (6 previously retained: 1 overlapped, 5 single; all on sw061b, 2015-03-02).
2. **Wearer already calling.** The frozen check 6 only caught a wearer coda *starting* in [episode start, t0]. A wearer coda that started earlier and was still running at the episode start (so at the cue start, or even at t0) is not "finished by t0", so check 2 never saw it either, and the case was kept although the wearer was calling during the cue. Such a coda now also triggers `wearer already calling` (self-test: cue [3.0, 3.8] s with a wearer coda [2.9, 4.9] s). This moved 27 development candidates (23 previously retained singles, 4 previously `duplicate in history`) and 15 later ones to this exclusion. No overlapped case changed.
3. **IPI band edges in exact arithmetic.** The close-voice screen (IPIs within 0.10 ms) compared float medians with a 1e-9 tolerance. It now uses exact rational arithmetic: `Fraction` of the stored decimal strings, exact medians, and an inclusive edge at exactly 1/10 ms. The float rule is kept as a labelled sensitivity (`--float-ipi` in the checker; the scorer prints the comparison). IPIs are stored on a 1/125 ms grid on sw115b, sw133b and sw134a and on a 1/120 ms grid on the other tags (strings rounded to 1–7 decimals), so a 0.10 ms difference is representable on both grids. Of 259 overlapping non-wearer pairs with both IPIs, 4 differ by exactly 0.10 ms (sw090a rows 2086/2087 and 2089/2090, sw090b 2535/2536, sw100b 3059/3060) and no other pair lies within 0.001 ms of the edge. All four were already excluded as `no recent wearer coda`. **No disposition or number changed** (0 of 2,510 dispositions differ from the float rule).
4. **Coverage of a non-reply.** The frozen rule counted a case as "no wearer start" (y = 0) if *any* later coda on the tag and REC started after the horizon, even thousands of seconds later. S19A annotations are partial, so a far-off coda does not show that the 3 s window was annotated. A non-reply now needs another annotated coda (any role) on the same tag and REC starting in (t0 + 3, t0 + 33] s, the plan's 30 s window length; otherwise the outcome is unknown. The 30 s length follows the rule adopted on #403, which we could not re-inspect for this revision. The earlier rule is kept as a labelled sensitivity (`--coverage-any` in both scripts; it reproduces the after-fixes-1–3 dispositions exactly). Self-tests put the next coda exactly at the 30 s edge (known 0), 0.5 s past it and 1,000 s past it (unknown). **3 of 234 development non-replies become unknown** (all single cues on sw061b, 2015-03-02, CSV rows 456, 1176 and 1231, whose next annotated coda started 65 s, 760 s and 2,732 s after the horizon); no overlapped case and no later-date case changed. Of the 234 development non-replies, the next coda started a median 1.2 s after the horizon.

5. **Stored 0 gaps.** Besides the 54-click row of fix 1 (whose `ICI40` is 0), 13 S19A rows store a 0 among the gaps they need (`ICI1`–`ICI(nClicks−1)`): sw061b rows 110, 156, 182 (wearer), 465 and 555; sw085a 1637, 1644, 1645 and 1802; sw097a 2860; sw106a 3313; sw106b 3368; sw119b 3641. A real inter-click gap cannot be 0. On every one of the 3,919 rows with no such 0 (and at most 41 clicks), the S19A `Duration` column equals the summed gaps to within 1e-7 s. On 10 of the 13 rows, `Duration` is longer than the summed gaps, so the zeros hide time. A stored 0 among the needed gaps now ends the recoverable prefix like a gap beyond `ICI40`: the coda's end is unknown and fix 1's abstention applies. A 0 beyond `nClicks − 1` is padding and is ignored, as before. The earlier rule (0 kept as a 0 s gap) is a labelled sensitivity (`--zero-gaps-real` in both scripts; it reproduces the after-fixes-1–4 dispositions exactly). Self-tests in both scripts cover a 0 inside and outside the needed gaps, a 0-gap cue and a 0-gap partner. **664 more development candidates and 5 later ones abstain as `coda end unknown`**. Retained drops 356 → 206, overlapped 26 → 14 (known 25 → 13). 603 of the 682 development exclusions rest only on a non-wearer zero-gap coda that started more than 30 s earlier (see [Counts](#counts-development-dates)). The verdict stays an evidence gap, but the raw contrast changed sign.

| Development number | First scored | After fix 1 | After fixes 1–2 (= after fixes 1–3) | After fixes 1–4 | After fixes 1–5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Retained (overlapped + single) | 385 (27 + 358) | 379 (26 + 353) | 356 (26 + 330) | 356 (26 + 330); 340 known | 206 (14 + 192); 193 known |
| Known: overlapped / single wearer starts | 9/26 · 111/345 | 8/25 · 106/340 | 8/25 · 101/318 | 8/25 · 101/315 | 3/13 · 61/180 |
| Tag-stratified MH difference | +0.028 | +0.013 | +0.011 | +0.008 | −0.084 |
| Date-mean Brier gain (dates positive) | −0.00190 (3/6) | −0.00189 (3/6) | −0.00181 (2/6) | −0.00190 (3/6) | −0.00583 (2/6) |
| Shuffle p | 0.862 | 0.867 | 0.847 | 0.861 | 0.981 |
| Dominant-date refit: gain; MH | −0.00489; −0.005 | −0.00489; −0.005 | −0.00568; +0.003 | −0.00568; +0.003 | −0.00691; +0.006 |
| Close-succession class; MH overlapped − close | 31/54; −0.204 | 30/53; −0.228 | 28/51; −0.213 | 28/50; −0.223 | 12/17; −0.468 |
| Verdict | evidence gap | evidence gap | evidence gap | evidence gap | evidence gap |

### Post hoc diagnostics (reported, not scored)

Also requested by the review, and chosen after the outcomes were known. They are descriptive, they do not enter the verdict, and they were not reproduced by the independent checker (`--diagnostics` in the scorer prints them). Current values are after fixes 1–5. The after-fixes-1–4 values are in brackets.

- **IPI scatter.** Of 786 [789] consecutive, non-overlapping non-wearer codas starting less than 3 s after the previous one ended (both IPIs known), 419 (0.533) [422 (0.535)] differ by more than 0.10 ms. Among the 448 [449] pairs with the same S19A `Whale` label (a per-deployment role number, used only here) the share is 154/448 (0.344) [155/449]. Among 338 [340] pairs with different labels it is 265/338 (0.784) [267/340]. So even codas assigned to one caller often differ by more than the 0.10 ms band. The band is therefore a duplicate screen, not a voice identity rule. The two-voice reading of an overlap rests on the fact that one whale cannot overlap itself. All 13 known overlaps differ by at least 0.175 ms (median 0.283 ms) [25; 0.154; 0.400], and none has a partner with the same `Whale` label.
- **Effective sample size.** The 193 known cases hang on only **121 distinct answered wearer codas** (anchors); the 13 overlaps on **7** anchors [340 on 187; 25 on 17]. Keeping the first cue per anchor leaves overlapped 0/4 vs single 47/117 (tag-stratified MH −0.454) [4/10 vs 78/177, −0.092]. No date meets the 5/5 minimum [one].
- **Position in the non-wearer run (competing explanation).** Count the non-wearer codas finished since the anchor, including the cue. An overlap is necessarily at position 2 or later. Wearer starts follow the first non-wearer coda after the anchor far more often (single 47/117 = 0.40) than later ones (single 14/63 = 0.22) [78/177 vs 23/138]. Restricted to position ≥ 2, overlapped 3/13 vs single 14/63: MH −0.063 stratified by tag and −0.097 stratified by tag × position (2, 3, 4+) [8/25 vs 23/138; +0.125; +0.111]. By position: 2: 0/4 vs 6/29; 3: 1/2 vs 4/14; 4+: 2/7 vs 4/20 [4/10 vs 9/51; 2/4 vs 7/29; 2/11 vs 7/58].
- **Reading.** The frozen overlapped-vs-single contrast mixes run positions, and position alone moves the wearer-start rate by more than the overlap contrast. After fixes 1–4, overlaps were followed by wearer starts more often within position (+0.111). After fix 5 that within-position excess is gone (−0.097), so the earlier reading was carried by sw061b cases that now abstain. Neither version rests on enough overlaps (13 on 7 anchors now) to count for or against the idea. **The verdict stays an evidence gap.**

## Next decisive test

Rerun the scorer, with the post hoc fixes, on new tag deployments annotated for all audible voices. Each of at least two independent dates needs five or more overlaps. Before scoring, freeze two rivals. The first is the close-succession class, because it was more strongly followed by wearer calling here. The second is a **run-position-matched** single comparison (position ≥ 2, stratified by position), because position strongly changed the wearer-start rate. Count anchors, not only cases. Also freeze, before any outcome is seen, how to handle a coda with a missing (stored 0) gap. One option is an upper bound on a missing gap. Here, two such codas removed most of the dominant tag's cases.
