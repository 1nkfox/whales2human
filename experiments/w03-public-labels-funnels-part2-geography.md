# W03/T02 deep dive part 2 (2026-12-22) — F2 geography, margins, base rates, T02 on n=907

Companion to `w03-public-labels-findings.md`. Same frozen rules, same public S01
table, REC-local `Whale` labels, no IPI voice check. Part-2 cells written after
the part-1 funnel counts were seen (explicitly EXPLORATORY there); the
opportunity/margin/AUC/rotation rules are the frozen part-1 rules.

## Run

python3 -I …/w03-part2-geography.py …/S01/sperm-whale-dialogues.csv
Output (verbatim tail):

```
F2: n=907 close=324 far=583 obs_joint_close=29/324(0.090) obs_joint_far=21/583(0.036)
F2_independence: rate_a_split5=0.186 rate_b_split5=0.176 E_joint_close=10.65 E_joint_far=19.16 (obs 29 / 21)
F2_2x2_fisher_close_gt_far=0.0008 (exploratory, no multiplicity guard)
F2_margins: close_pairs=324 negative=0.843(273/324) le_minus50ms=0.750(243/324) | far_pairs=583 negative=0.142(83/583)
F0_strict: n=10 joint_close=0 joint_far=0 (floor; strict funnel from part 1)
codas=3840 split5=541(0.1409) regular_opening=185(0.0482)
nClicks=5: 2949/3840 (0.768) of which split5 0.1835
RECs_two_labels_each_ge2_codas=114
n=907 cueA_earlier_split5 AUC=0.556 p_rot=0.024 | cueB_prev_ends_1s AUC=0.475 p_rot=0.226 | reading=cueA_signal
```

## Findings

1. The strict W03 funnel on public labels is a floor, not a transfer: 4 RECs,
   10 opportunities, 0 joint split-five switches at any lag (n=10, no test).
2. The autopsy is now quantified: regular-opening codas are 4.8% of the table
   (185/3840) vs split-five 14.1% (541). The frozen new-call gate demands
   BOTH new calls open regular (360-600 ms five-click span); F1 (drop the
   prev-call gate) 14 -> F2 (drop the new-call gate) 907: the single 64x
   pruner is the new-call regular gate. The "both opening speeds in the same
   localized exchanges" T02 requirement is starved by definition prevalence,
   not by pruning choices elsewhere.
3. At F2 the "same-direction" bucket difference (close 29/324=9.0% vs far
   21/583=3.6%) is NOT pure base-rate coincidence: independence expects
   10.65 close joints, observed 29 (2.7x); far 19.16 expected, 21 observed
   (1.1x). Fisher one-sided close>far p=0.0008 (exploratory, no
   multiplicity guard). But the lag does not RANK it: rotation null p=1.000,
   AUC 0.358. Honest reading: split-five starts are locally over-dense in
   short cross-voice windows beyond the marginal product (a shared local
   state raises split-five density there), and whatever produces it carries
   no rankable lag structure. That is the "shared bout transition" rival's
   shape, quantified on 114 RECs - the direction of the W03 signal survives,
   its timing content does not.
4. The W03 margin discriminator is dead on this population: on 324 close
   pairs, 84.3% (273) have a negative margin (the later voice began before
   click two of the earlier could arrive over a direct path) and 75.0%
   (243) by 50 ms or more; far pairs 14.2%. W03's three events
   (-115.5/-77.0/-48.7 ms) are the population DEFAULT for close starts on
   public labels, not a surprising coordination fact. "Started before they
   could have heard the new rhythm" cannot discriminate coordination from
   shared bout density here. (Direct-path, ~0 travel assumption stated, same
   as W03's own computation.)
5. T02 finally has a usable sample: n=907 F2 opportunities. cue A (earlier
   new call split-five) AUC 0.556, within-REC rotation p=0.024
   (exploratory, no multiplicity guard); cue B (named rival: previous calls
   of the two roles ended within 1.0 s) AUC 0.475, p=0.226. Frozen read:
   A faint earlier-shape orientation above the label-shuffle cloud, the rival
   not ranking. 0.556 is small and the rotation null fixes only REC-level
   label counts (REC split-five prevalence is untouched by the shuffle), so
   this is a lead to test on held material, not a dialogue claim. The repo
   can now say with numbers: the named rival does not rank on the public
   table; the earlier call's own shape ranks weakly; neither licenses
   "voice A forecasts voice B's switch" without a held pass.
6. Next decisive (frozen, desk-sized): run W03's OWN 19 tag opportunities
   (`experiments/paired-starts.csv`, already in the repo) through the same
   F0/F1/F2 funnels AND the margin-sign table (point 4's computation, tag
   material, direct-path margins like the original -115.5/-77/-48.7). If the
   tag side's strict funnel keeps its 3/4 close-joint while public stays
   0/10-4, the regular-opening gate is the population discriminator; if the
   tag opportunities also show the ~84% negative-margin default, W03's
   margin reading was never a discriminator even on its own data, and the
   "both changed together before click two" sentence should be withdrawn to
   "three events, two dates, funnel admitting ~1.5% of the public two-voice
   population, negative margins the close-start norm". No progress-bar
   movement either way: development-row sensitivity, no held test, no
   transfer.

## Disproof attempts run (all frozen before these outcomes)

- F1/F2 gate loosening (which gate starves it; answer: the new-call regular
  gate, quantified by prevalence 4.8%).
- Independence product baseline + 2x2 Fisher (bucket excess vs coincidence;
  positive result, not a kill - reported as such).
- Within-REC rotation nulls on lag-AUC (part 1) and cue A F2 (part 2):
  lag noise p=1.000; cue-orientation p=0.024 (weak, exploratory).
- Margin-sign distribution (W03's own discriminator, computed on the biggest
  public sample): 84.3% negative - the discriminator fails on the
  population, descriptive, pre-stated rule.

All in temp, uncommitted; nothing on the branch or GitHub (the branch work
is the W01 PR #1228 housekeeping, four commits: plan+output, owner-review
fixes, SHA-256 restore, LOG row 8-cell fix).
