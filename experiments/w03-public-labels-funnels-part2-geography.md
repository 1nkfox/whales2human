# W03/T02 deep dive part 2 (2026-12-22) -- F2 geography, margins, base rates, T02 on n=907

Companion to `w03-public-labels-funnels-part1.md`. Same frozen rules, same
public S01 table, REC-local `Whale` labels, no IPI voice check. The funnel is
the corrected W03 rule (regular-five gate on the PREVIOUS calls, not the new
calls). Part-2 cells written after the corrected part-1 funnel counts were
seen (explicitly EXPLORATORY there); the opportunity/margin/AUC/rotation
rules are the frozen corrected part-1 rules.

## Run

```
python3 -I experiments/w03-part2-geography.py /path/to/pinned/S01/sperm-whale-dialogues.csv
```
Output (verbatim tail):

```
== part-2: F2 geography, margins, base rates, T02 on n=907 (EXPLORATORY) ==
F2: n=907 close=324 far=583 obs_joint_close=29/324(0.090) obs_joint_far=21/583(0.036)
F2_independence: rate_a_split5=0.186 rate_b_split5=0.176 E_joint_close=10.65 E_joint_far=19.16 (obs 29 / 21)
F2_2x2_fisher_close_gt_far=0.0008 (exploratory, no multiplicity guard)
F2_margins: close_pairs=324 negative=0.843(273/324) le_minus50ms=0.750(243/324) | far_pairs=583 negative=0.142(83/583)
F0_strict: n=14 close=3 far=11 joint_close=2 joint_far=0 (W03 as written: prev regular-five; new >=2 clicks)
codas=3840 split5=541(0.1409) regular_opening=185(0.0482)
nClicks=5: 2949/3840 (0.768) of which split5 0.1835
RECs_two_labels_each_ge2_codas=114
== T02 co-occurrence check on F2 (EXPLORATORY, not a forecast: frozen rules; midrank ties; one-sided HIGH cue rotation) ==
cue_rows=907
n=907 cueA_earlier_split5 AUC=0.577 p_rot=0.247 | cueB_prev_ends_1s AUC=0.499 p_rot=0.248 | reading=no_clear_order
```

## Findings

1. The strict W03 funnel on public labels admits 14 opportunities (every one
   of the 13 S01 rows of `experiments/paired-starts.csv` among them): 2/3
   close and 0/11 far joint. It is a floor, not a transfer (n=14, no test).
   The earlier draft's "strict = 10 opps, 0 joint" was the artifact of
   gating the new calls by regular-five, a gate W03 does not have.
2. The autopsy is corrected: regular-opening codas are 4.8% of the table
   (185/3840) vs split-five 14.1% (541); the two shapes are disjoint on this
   table (a split-five coda is never regular-opening), so the "new-call
   regular gate" that the earlier draft called the "corrected reading (a gate W03 never had)" and "~1.5%
   admission" is not W03's gate at all and both claims are withdrawn.
   Dropping the prev-call regular gate moves 14 -> 907 (the only gate that
   moves the count).
3. At F2 the "same-direction" bucket difference (close 29/324=9.0% vs far
   21/583=3.6%) is NOT pure base-rate coincidence: independence expects
   10.65 close joints, observed 29 (2.7x); far 19.16 expected, 21 observed
   (1.1x). Fisher one-sided close>far p=0.0008 (exploratory, no multiplicity
   guard). And the lag DOES rank it, in the short direction: AUC 0.358,
   within-REC rotation p=0.000 (none of 2000 shuffles as low). Joint changes
   carry shorter lags (median 206 ms vs 400 ms). That is the "shared bout
   transition" rival's shape, quantified on 114 RECs -- not "no rank
   structure".
4. The W03 margin discriminator is dead on this population: on 324 close
   pairs, 84.3% (273) have a negative margin and 75.0% (243) by 50 ms or
   more; far pairs 14.2%. W03's three events (-115.5/-77.0/-48.7 ms) are the
   population DEFAULT for close starts on public labels. A negative margin
   follows from a short lag plus the split-five first gap, so it adds no
   evidence beyond the lag (#778). "Started before they could have heard the
   new rhythm" cannot discriminate coordination from shared bout density
   here. (Direct-path, ~0 travel assumption stated, same as W03's own
   computation.)
5. T02 finally has a usable sample: n=907 F2 opportunities. With AVERAGE
   RANKS for ties (the earlier 0.556 came from file-order tie ranking, which
   manufactures a lead on binary cues), cue A (earlier new call split-five)
   AUC 0.577, within-REC rotation p=0.247 (exploratory, no multiplicity
   guard); cue B (named rival: previous calls of the two roles ended within
   1.0 s) AUC 0.499, p=0.248. Frozen read: no cue signal -- the earlier
   "AUC 0.556 p=0.024 cueA_signal" was a tie-rank artifact. The named rival
   does not rank on the public table; the earlier call's own shape ranks
   weakly at best; neither licenses "voice A forecasts voice B's switch"
   without a held pass.
6. Next decisive (frozen, desk-sized): run W03's OWN 19 tag opportunities
   (`experiments/paired-starts.csv`, already in the repo) through the same
   funnel AND the margin-sign table (part 3). If the tag side's strict
   funnel keeps its 3/4 close-joint while the corrected public F0 yields
   2/3, the prev-call regular gate is the population discriminator and the
   voice-verified tag events remain the only signal. If the tag side also
   collapses to ~0 joint under the literal W03 wording, the 3 events are a
   tuned-funnel artifact on two dates and the "both voices changed together
   before click two" sentence should be withdrawn to "three events, two
   dates". No progress-bar movement either way: development-row sensitivity,
   no held test, no transfer.

## Disproof attempts run (all frozen before these outcomes)

- F1 gate loosening (which gate starves it; answer: the prev-call regular
  gate, 14 -> 907). The earlier "new-call regular gate is the corrected reading (a gate W03 never had) /
  the ~14-opportunity corrected figure was an artifact and is withdrawn.
- Independence product baseline + 2x2 Fisher (bucket excess vs coincidence;
  positive result, not a kill -- reported as such).
- Within-REC rotation nulls on lag-AUC (part 1) and cue A F2 (part 2): lag
  p=0.000 (one-sided LOW; the lag ranks joint changes short -- not "no rank
  structure"); cue-orientation p=0.247 (weak, exploratory).
- Margin-sign distribution (W03's own discriminator, computed on the biggest
  public sample): 84.3% negative close -- the discriminator fails on the
  population and is the funnel's own close default; descriptive, pre-stated
  rule.
- T02 co-occurrence check with average-rank AUC and a one-sided HIGH cue rotation: no
  signal at the corrected p.

## Claim limit (frozen wording carried over)

Development-row exploration on the S01 table (same rows W01 was chosen on),
REC-local annotator labels without the IPI voice check the tag work needs
(the repo's own May voice check failed: 32/74), not a held test, not a
transfer, no threshold chosen after outcomes. The F2 numbers describe what
the loosened funnel admits (coincidence base rate), not a coordination
claim. The margins computation assumes direct paths and ~0 travel, same as
W03's. Scope: 187 of the 907 F1/F2 pairs come from already-scored dates
from 2015-04-01 on, so they are not development rows; some exchanges also
appear on two tags and are counted once per tag here -- separate and
deduplicate them before any held claim.