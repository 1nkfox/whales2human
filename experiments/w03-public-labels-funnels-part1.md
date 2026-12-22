# W03/T02 deep dive · joint rhythm switch on the public S01 dialogue table (2026-12-22)

## Topic (one, to the bottom)

T02 ("Can an earlier call forecast a second animal's own rhythm break?" —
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
disproof attempts (loosen each gate separately) so a small count cannot hide
which gate starves it, plus W03's own margin test ("did the later voice start
before click two could arrive") and a frozen T02 forecast with the named rival
(shared bout transition).

All rules fixed in the script docstring before the run. Same public table W01
was chosen on: **development-row exploration, not a held test, not a transfer.**
`Whale` is a REC-local annotator label; no IPI voice check (the tag-side voice
check already failed in `discoveries/paired-starts.md`: waveform method 32/74,
May IPI unmeasurable). Expect that limit stated everywhere, not hidden.

## Frozen plan (abridged; full in the script file)

W03 definitions copied without softening: regular opening (>=5 clicks, first
five span 360-600 ms, longest first-four gap <= 1.5x shortest); split-five
(exactly 5 clicks, ICI1-2 in [0.200,0.320] s, ICI3-4 in [0.100,0.200] s,
opening pair >= 1.4x closing pair); opportunity = two CONSECUTIVE combined
timeline starts in one REC from different Whale labels, no start between, <=1.5
s apart, each label's previous call finished before both starts and began
within 16 s of its own next start and opened regular-five, each new call >=2
clicks and opened regular-five.

Funnels (all printed): F0 strict as written; F1 drop the PREV-call regular
gate; F2 also drop the NEW-call regular gate. Per funnel: opportunities, close
(<=250 ms)/far, joint split-five switches by bucket, lag AUC (W03's own
comparison), and the **within-REC rotation null** from W03's frozen plan (joint
labels cyclically shuffled inside each REC, counts fixed, 2000 runs; p_rot;
frozen fail: p>=0.05 or any AUC<0.75 -- copied from their own gates).

Margin (frozen): margin = lag - ICI1 of the earlier start (gap ending at that
call's click two; direct paths, ~0 travel); negative = later voice began before
click two could arrive (W03's "-115.5/-77.0/-48.7 ms" discriminator). Report
negative-margin share inside vs outside the 250 ms bucket, descriptive.

T02 forecast (frozen): over STRICT opportunities (only place the forecast is
defined), outcome = later new call split-five; cue A = earlier new call
split-five shape (known before the later start: the earlier call finished
before the pair); cue B = the named rival in paired-starts.md ("both voices
switching at a shared bout transition, where calls are also denser") = the two
previous calls ended within 1.0 s; AUC of each, REC-local rotation null for A
(2000x). Frozen reading: A> B with p<0.05 = cue signal; B>=A = bout-density;
either is recorded. No threshold chosen after outcomes.

## Run (stdlib only, one pinned public file, ~seconds)

```
python3 -I /private/var/folders/n6/_05m2dl943qgt_yt01lb8h_w0000gn/T/opencode/whales-inputs/w03-public-labels-deep.py \
         /private/var/folders/n6/_05m2dl943qgt_yt01lb8h_w0000gn/T/opencode/whales-inputs/S01/sperm-whale-dialogues.csv
```

Output (verbatim tail):

```
F0 strict (W03 as written)       opps=  10 close=  0 far= 10 joint_close=0 joint_far=0 AUC=0.000 recs=4 p_rot=1.000 FAIL_frozen_rule(p>=.05_or_AUC<.75)
F1 relax prev-regular gate      opps=  14 close=  2 far= 12 joint_close=0 joint_far=0 AUC=0.000 recs=5 p_rot=1.000 FAIL_frozen_rule(p>=.05_or_AUC<.75)
F2 relax both regular gates     opps=907 close=324 far=583 joint_close=29 joint_far=21 AUC=0.358 recs=110 p_rot=1.000 FAIL_frozen_rule(p>=.05_or_AUC<.75)
strict_opps=10 margin_neg_share_close=0.000(0/0) margin_neg_share_far=0.000(0/10)
n=10 cueA_earlier_split5 AUC=0.000 p_rot=1.000 | cueB_prev_ends_within_1s AUC=0.000 p_rot=1.000 | reading=cueB_rival_ge_cueA_shared_bout_density
```

## What the funnel says (the autopsy, pre-stated gates)

| gate stepped | opportunities | joint split-five (any lag) |
|---|---|---|
| F0 strict (W03 as written) | 10 (4 RECs) | 0 of 10 (0 close / 0 far) |
| F1 drop prev-call regular gate | 14 (5 RECs) | 0 |
| F2 also drop new-call regular gate | 907 (110 RECs) | 50 (29 close / 21 far) |

1. The strict funnel reproduces the W03 shape only as far as "rare": 4 RECs, 10
   opportunities, and **zero** joint split-five switches at any lag. Not a
   250 ms-window failure -- absent at every lag on public labels.
2. The autopsy is specific: F0->F1 (drop the PREV-call regular gate) moves
   10->14 (the prev gate is not the bottleneck). F1->F2 (drop the NEW-call
   regular gate) moves 14->907: **the new-call "opened with five regular
   clicks" gate is the 64x pruner**. On the public table, cross-label close
   pairs whose new calls both opened 360-600 ms five-click-regular are ~1.5% of
   the two-voice population (14 of 907). The W03 funnel starves on public data
   at exactly the gate the repo's own T02 plan anticipated ("seek recordings
   with both opening speeds in the same localized exchanges").
3. Loosening the gate (F2) does resurrect joint switches -- 29 of 324 within
   250 ms (8.9%) vs 21 of 583 farther (3.6%), same DIRECTION as W03's 3/4- vs
   0/15 -- but the frozen comparison says it is coincidence, not a lag-ranked
   signal: AUC 0.358 (<0.5, ranks the wrong way), within-REC rotation p=1.000
   (shuffled labels beat 0.358 essentially always). That is the base rate of
   two long-split-five codas starting near each other in a 5-click-dominant
   table (77% of 3840 codas are nClicks=5), not two voices coordinating.
4. The margin discriminator: 0/10 strict opportunities have a negative margin
   (all 10 later voices began AFTER click two of the earlier could arrive, the
   opposite of W03's -115.5/-77.0/-48.7 ms events). On public labels the "they
   started before they could have heard the new rhythm" fact does not occur.
5. T02 forecast: defined only on the 10 strict opportunities (the frozen
   population) -- AUCs 0.0 for both cues, p_rot 1.0 both. Uninformative at the
   floor (n=10), NOT evidence for either cue. The named rival (shared bout
   transition) is neither beaten nor supported; the repo's "bout transition"
   explanation remains exactly as open as the cue, which is the honest record.

## Disproof attempts run (all frozen before outcomes)

- Gate-by-gate loosening (F1, F2): tried to make the strict 0/10 go away by
  removing each gate separately. Result: the prev gate does nothing; the
  new-call-regular gate removal turns 0 into 50, at coincidence rate under the
  rotation null. The strict zero is therefore not pruning hiding a signal; it
  is the absence of the pattern among label-admitted calls.
- Rotation null at all three funnel levels (W03's own frozen rule, 2000 runs,
  REC-preserved): p=1.000 everywhere -- lag never ranks joint changes.
- Margin sign on the frozen strict population: 0/10 negative (W03's own
  discriminator, directly computed).
- T02 forecast attempted on the frozen population (n=10 floor) -- refused by
  the data, reported as floor, not as a null result for the cue.

## Claim limit (frozen wording carried over)

Development-row exploration on the S01 table (same rows W01 was chosen on),
REC-local annotator labels without the IPI voice check the tag work needs
(the repo's own May voice check failed: 32/74), not a held test, not a
transfer, no threshold chosen after outcomes. The F2 numbers describe what the
loosened funnel admits (coincidence base rate), not a coordination claim. The
margins computation assumes direct paths and ~0 travel, same as W03's.

## What this hands the repo (frozen, pre-stated, desk-sized)

Run W03's OWN 19 tag opportunities (`experiments/paired-starts.csv`, already in
the repo) through the same three funnels F0/F1/F2. Two outcomes discriminate:
(a) if the tag-side strict funnel still yields its 3/4 close-joint while
public labels stay 0/10-0, the new-call-regular gate is the population
discriminator and the voice-verified tag events remain the only signal --
the W03 record should say so and stop implying a general two-voice rule;
(b) if the tag side also collapses to ~0 joint under the LITERAL W03 wording
(my F0, the "five regular clicks" gate on the new calls), the 3 events are a
tuned-funnel artifact of a rare coda shape on two dates, and the "both voices
changed together before the second click" claim should be withdrawn to "three
events, two dates, one funnel that admits ~1.5% of the public two-voice
population" -- a correction PR, not a discovery PR. Either way the progress
bar stays put (development-row sensitivity; no held check, no transfer).

## Abandoned threads (not results)

The W01 rotation-null pass (w02-dialogue-rhythm-null.py) is DROPPED, not a
finding: its anchor reimplementation printed 6 eligible vs closing.py's
recorded 115 (my rule drift: "gap ending at click nine" must be ICI8 onward,
six-gap median is the pairwise average, and Dominica needs the DATES tag map
plus the (tag, nClicks) duplicate-view de-dup that closing.py does) -- so its
permutation numbers were uninterpretable. Not run, not cited. This file's
funnels do not depend on it.

Files (uncommitted, temp dir, no tree footprint): this note and
`w03-public-labels-deep.py` in `…/T/opencode/whales-inputs/`. No commit, no
push, no PR, nothing on GitHub; the W01 branch work from earlier today is
untouched.
