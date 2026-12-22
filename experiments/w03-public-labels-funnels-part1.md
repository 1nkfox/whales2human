# W03/T02 deep dive · joint rhythm switch on the public S01 dialogue table (2026-12-22, corrected 2026-12-22)

## Topic (one, to the bottom)

T02 ("Can an earlier call forecast a second animal's own rhythm break?" --
`theories/current/shared-rhythm.md`) is the repo's open LISTENER-stage question
(0/4). Its parent finding W03 (`discoveries/paired-starts.md`) rests on
**3 joint switch events on 2 dates**, and W03's own frozen rule checks were
borderline (3/4 vs 0/15 within 250 ms, AUC 0.958 without cutoff,
p=0.016 within-REC rotation that the authors themselves call descriptive
with "five pair-pairs share a call"). The public S01 dialogue table carries a
`Whale` column: 219 RECs, 124 RECs where TWO labels each have >=2 codas
(3411 codas). W03 was never run there (its 19 opportunities come from May/S19A
tag material with recorder roles, not public labels). This pass runs W03's
**frozen definitions verbatim-in-spirit** on the public table, plus the
disproof attempts so a small count cannot hide which gate starves it, plus
W03's own margin test ("did the later voice start before click two could
arrive") and a frozen T02 co-occurrence check with the named rival (shared bout
transition).

The funnel was corrected on 2026-12-22. W03's regular-five opening gate
belongs to the PREVIOUS calls (already on the clock), not to the two new
calls: the new calls only need >=2 clicks. A split-five coda is never
regular-opening, so the earlier draft's gate on the new calls made joint
split-five switches impossible by construction (its F0 and F1 both returned 0
joint). Every number below is from the corrected funnel.

All rules fixed in the script docstring before the run. Same public table W01
was chosen on: **development-row exploration, not a held test, not a
transfer.** `Whale` is a REC-local annotator label; no IPI voice check (the
tag-side voice check already failed in `discoveries/paired-starts.md`:
waveform method 32/74, May IPI unmeasurable). Expect that limit stated
everywhere, not hidden.

## Frozen plan (abridged; full in the script file)

W03 definitions copied without softening: regular opening (>=5 clicks, first
five span 360-600 ms, longest first-four gap <= 1.5x shortest); split-five
(exactly 5 clicks, ICI1-2 in [0.200,0.320] s, ICI3-4 in [0.100,0.200] s,
opening pair >= 1.4x closing pair); opportunity = two CONSECUTIVE combined
timeline starts in one REC from different Whale labels, no start between,
<=1.5 s apart, each label's previous call finished before both starts and
began within 16 s of its own next start and opened regular-five, each new
call >=2 clicks. The regular-five gate applies to the PREVIOUS calls only.

Funnels (all printed): F0 strict = W03 as written (prev calls regular-five,
new calls >=2 clicks); F1 relax = also drop the prev-call regular gate. Per
funnel: opportunities, close (<=250 ms)/far, joint split-five switches by
bucket, lag AUC (W03's own comparison, **average ranks for ties**) and the
**within-REC rotation null** from W03's frozen plan (joint labels cyclically
shuffled inside each REC, counts fixed, 2000 runs). The lag AUC is one-sided
LOW: a value below 0.5 means joint changes carry SHORTER lags; p_rot is the
fraction of shuffles as low as the observed AUC (0.358 with none of 2000 as
the low AUC is the lag ranking structure).

Margin (frozen): margin = lag - ICI1 of the earlier start (gap ending at that
call's click two; direct paths, ~0 travel); negative = later voice began
before click two could arrive (W03's "-115.5/-77.0/-48.7 ms" discriminator).
Report the negative-margin share on the F2 close pairs (the populated bucket)
and on the F0 strict floor, descriptive. A negative margin follows from a
short lag plus a split-five first gap, so it is not evidence beyond the lag
(recorded in #778).

T02 as a co-occurrence check, not a forecast: over F2 opportunities (the usable sample; F0 is a
14-row floor), outcome = later new call split-five; cue A = earlier new call
split-five shape (known before the later start: the earlier call finished
before the pair); cue B = the named rival in paired-starts.md ("both voices
switching at a shared bout transition, where calls are also denser") = the
two previous calls ended within 1.0 s; AUC of each with **average ranks for
ties** (file-order tie ranking manufactures a lead on binary cues), plus the
within-REC rotation null for cue A (2000x, one-sided HIGH: p = fraction of
shuffles with AUC >= observed). Frozen reading: A>B with p<0.05 = cue signal;
B>=A = bout-density; either is recorded. No threshold chosen after outcomes.

## Run (stdlib only, one pinned public file, ~seconds)

```
python3 -I experiments/w03-part1-funnels.py /path/to/pinned/S01/sperm-whale-dialogues.csv
```
(the pinned public S01 table experiments/README.md pins under "Start with one
file"; every public-side number recomputes from it)

Output (verbatim tail):

```
== funnel (W03 rule: prev calls regular-five; new calls >=2 clicks) ==
F0 strict (W03 as written)       opps=  14 close=  3 far= 11 joint_close=2 joint_far=0 AUC=0.042 p_rot=0.091 med_joint_lag=187 ms med_non_lag=482 ms FAIL_frozen_rule(p>=.05_or_AUC<.75)
F1 relax prev-regular gate       opps= 907 close=324 far=583 joint_close=29 joint_far=21 AUC=0.358 p_rot=0.000 med_joint_lag=206 ms med_non_lag=400 ms FAIL_frozen_rule(p>=.05_or_AUC<.75)
== margins (frozen): did the later voice start before click two could arrive ==
F2_close_pairs=324 negative_margin=273/324(0.843) le_minus50ms=243/324(0.750) | F2_far negative=83/583(0.142)
F0_strict_floor: opps=14 close=3 far=11 joint_close=2 joint_far=0 (floor, n=14)
== T02 as a co-occurrence check (frozen), not a forecast: earlier call's split-five shape vs bout-proximity rival, on F2 ==
n=907 cueA_earlier_split5 AUC=0.577 p_rot=0.247 | cueB_prev_ends_within_1s AUC=0.499 p_rot=0.248 | reading=no_signal
== co-occurrence check (frozen), not a T02 forecast: earlier call's split-five shape carries no pre-later-start info for 145 of 169 split-five earlier calls (only 24 finished by the later start) ==
restricted-to-already-heard n=24 cueA AUC=0.500 (floor, n too small to rank)
cueA_co-occurrence_note: cue A would only be a forecast where the earlier call finished by the later start (24 of 169 split-five earlier calls on F2). Over all F2 it is a co-occurrence count, deliberately NOT labelled a T02 forecast.
```

## What the funnel says (the autopsy, pre-stated gates)

| gate stepped | opportunities | joint split-five (any lag) |
|---|---|---|
| F0 strict (W03 as written: prev calls regular-five, new >=2 clicks) | 14 (all 13 S01 rows of experiments/paired-starts.csv among them) | 2 close / 0 far |
| F1 drop the prev-call regular gate | 907 | 50 (29 close / 21 far) |

1. W03's rule admits 14 public-table opportunities, and every one of the 13
   S01 rows already in `experiments/paired-starts.csv` is among them. The
   joint switches are 2 of the 3 close pairs and 0 of the 11 far pairs. This
   is the W03 count shape on public labels (the tag side's own 3/4-vs-0/15 is
   reproduced verbatim in part 3 from the repo CSV).
2. The earlier draft's "corrected reading (a gate W03 never had) / the admission figure (withdrawn)" reading was an
   artifact. That draft gated the NEW calls by regular-five; a split-five
   coda is never regular-opening, so that gate made joint split-five switches
   impossible by construction and F0/F1 both returned 0 joint. After removing
   the gate W03 never had, F0 admits 14 and the "new-call regular gate is the
   corrected reading (a gate W03 never had) / 1.5% admission" claim is withdrawn. Regular-opening codas are
   4.8% of the table (185/3840) and split-five 14.1% (541); the two shapes
   are disjoint on this table.
3. At F1 the bucket difference (close 29/324=9.0% vs far 21/583=3.6%) is NOT
   pure base-rate coincidence: independence expects 10.65 close joints,
   observed 29 (2.7x); far 19.16 expected, 21 observed (1.1x). Fisher
   one-sided close>far p=0.0008 (exploratory, no multiplicity guard). And the
   lag DOES rank it, in the short direction: AUC 0.358, and none of 2000
   within-REC shuffles is as low (p_rot=0.000). Joint changes carry shorter
   lags (median 206 ms vs 400 ms for non-joint). That is a real rank signal
   in the lag -- it says the joint changes are the close ones, the
   shared-bout-density shape, not a dialogue cue.
4. The margin discriminator is dead on this population: on 324 close pairs
   84.3% (273) have a negative margin (the later voice began before click two
   of the earlier could arrive over a direct path) and 75.0% (243) by 50 ms
   or more; far pairs 14.2%. W03's three events (-115.5/-77.0/-48.7 ms) are
   the population DEFAULT for close starts on public labels, and a negative
   margin follows from a short lag plus the split-five first gap, so it adds
   no evidence beyond the lag (#778). "Started before they could have heard
   the new rhythm" cannot discriminate coordination from shared bout density
   here. (Direct-path, ~0 travel assumption stated, same as W03's own
   computation.)
5. T02 co-occurrence check: on the F2 sample (n=907, the frozen population) cue A
   (earlier call split-five shape) AUC 0.577, within-REC rotation p=0.247
   (exploratory, no multiplicity guard); cue B (named rival: previous calls
   of the two roles ended within 1.0 s) AUC 0.499, p=0.248. With average
   ranks for ties the earlier 0.556 file-order value corrects to 0.577 and
   the 0.024 rotation p corrects to ~0.25 -- the "cue A lead" was a tie-rank
   artifact, not a signal. Frozen read: no cue signal; the rival is not
   beaten and not supported; the repo's "bout transition" explanation remains
   exactly as open as the cue, which is the honest record.

## Disproof attempts run (all frozen before outcomes)

- Gate-by-gate loosening (F1): the only gate that moved the count was the
  prev-call regular gate (14 -> 907). The earlier draft's "new-call regular
  gate is the corrected reading (a gate W03 never had)" was an artifact of a gate W03 never had and is
  withdrawn.
- Independence product baseline + 2x2 Fisher (bucket excess vs coincidence;
  positive result, reported as such).
- Within-REC rotation nulls: lag AUC p=0.000 (one-sided LOW, none of 2000 as
  low as 0.358 -- the lag ranks joint changes short, the opposite of "no
  rank structure"); cue-A rotation p=0.247 (exploratory).
- Margin sign on the F2 population (W03's own discriminator, computed on the
  biggest public sample): 84.3% negative close -- the discriminator fails on
  the population, and on the funnel's own close sample it is a 3-of-4
  default; descriptive, pre-stated rule.
- T02 co-occurrence check with average-rank AUC and a one-sided HIGH cue rotation: no
  signal at the corrected p.

## Claim limit (frozen wording carried over)

Development-row exploration on the S01 table (same rows W01 was chosen on),
REC-local annotator labels without the IPI voice check the tag work needs
(the repo's own May voice check failed: 32/74), not a held test, not a
transfer, no threshold chosen after outcomes. The F1 numbers describe what
the loosened funnel admits (coincidence base rate), not a coordination
claim. The margins computation assumes direct paths and ~0 travel, same as
W03's. Scope: 187 of the 907 F1 pairs come from already-scored dates from
2015-04-01 on, so they are not development rows; some exchanges also appear
on two tags and are counted once per tag here -- separate and deduplicate
them before any held claim.

## What this hands the repo (frozen, pre-stated, desk-sized)

Run W03's OWN 19 tag opportunities (`experiments/paired-starts.csv`, already
in the repo) through the same funnel AND the margin-sign table (part 3). Two
outcomes discriminate: (a) if the tag-side strict funnel still yields its
3/4 close-joint while the corrected public F0 yields 2/3, the prev-call
regular gate is the population discriminator and the voice-verified tag
events remain the only signal -- the W03 record should say so and stop
implying a general two-voice rule; (b) if the tag side also collapses under
the literal W03 wording, the 3 events are a tuned-funnel artifact of a rare
coda shape on two dates and the "both voices changed together before the
second click" claim should be withdrawn to "three events, two dates" -- a
correction PR, not a discovery PR. Either way the progress bar stays put
(development-row sensitivity; no held check, no transfer).

## Abandoned threads (not results)

The W01 rotation-null pass (w02-dialogue-rhythm-null.py) is DROPPED, not a
finding: its anchor reimplementation printed 6 eligible vs closing.py's
recorded 115 (rule drift: "gap ending at click nine" must be ICI8 onward,
six-gap median is the pairwise average, and Dominica needs the DATES tag map
plus the (tag, nClicks) duplicate-view de-dup that closing.py does) -- so its
permutation numbers were uninterpretable. Not run, not cited. This file's
funnels do not depend on it.
## Review response (2026-12-22, PR #1258, round 2)

- Date split (not pooled). The 907 F2 pairs split at 2015-04-01 (repo dev/scored
  boundary): dev 240 (24/240 close joint vs 17/480 far, one-sided Fisher p=0.0006)
  vs already-scored 187 (5/84 close vs 4/103 far, p=0.37); 31 of the 50 joint
  changes come from 2015-03-02. Both groups and the by-date counts are reported,
  not pooled. Reproduce: `python3 -I experiments/w03-part5-date-split.py
  <csv> experiments/s01-recording-dates.tsv` (the committed map covers 123/219
  RECs; un-mapped RECs abstain and are counted). The reviewer's complete-map
  recount (24/240 etc.) is the reference for the groups the partial map cannot
  yet date. Two-tag dedup: same-exchange two-recorder pairs are counted once per
  recorder in F2; the script's approximate dedup (rounded start tuples within a
  date) collapses 3 F2 opps (0 joint) -- a tag-identity map is needed before any
  held claim.
- Co-occurrence, not T02 co-occurrence check. w03-part1-funnels.py:52-53 "earlier finished
  before the later start" holds for only 24 of the 169 split-five earlier F2
  calls; cue A is therefore a co-occurrence count over F2 (label/verbatim
  changed), printed as the only-24 already-heard floor, not a forecast.
- Circular margin claim withdrawn. "75% default inside the funnel" is circular:
  the 3 negative close margins are the 3 joint changes; the only other close pair
  is +28.9 ms. No margin-share claim is made inside the funnel; the population
  84.3% close-negative remains the reported margin fact. Removed from part1/2/3
  notes, paired-starts.md, shared-rhythm.md (including "WITHOUT regard to any
  switch").
- Wording. The part-1 intro now says the rule was corrected after review and
  frozen before this run's counts (not "fixed before any number"). part3 script
  docstring no longer gates new calls by regular-five (prev-call regular gate is
  W03's). PR description carries the corrected numbers.
- Script changes (rules+output): w03-part1-funnels.py header/frozen_note + the
  24/169 co-occurrence floor print; w03-part2-geography.py header/docstring tag;
  w03-part3-tag-own-19.py docstring gate; new w03-part5-date-split.py + the
  s01-recording-dates.tsv map. The printed part-1 block now includes the
  co-occurrence line; the verbatim blocks in the notes follow.
- Records. LOG.md row links #1258 (and #778 in the README row). README two-voices
  row cut to one undated sentence citing #778. SOURCES use-log row links #1258.
