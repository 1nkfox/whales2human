# W03/T02 part 3 (2026-12-22): W03's own 19 opportunities through the same lens

Companion to w03-public-labels-findings.md and -part2.md. Repo file read
only: experiments/paired-starts.csv (19 rows, the strict-funnel list W03 was
built on: date, recording, earlier/later start, lag_ms, margin_ms - W03's
own precomputed margin, lag minus the earlier call's click-two arrival,
negative = the later voice began before click two could arrive over a
direct path, events -115.5/-77.0/-48.7 ms -, both_split: joint split-five
switch). The F0/F1/F2 GATES do not re-apply (the file is already their
post-funnel output); what applies is everything the public-table dive needs
a tag-side answer to. Rules frozen in parts 1-2; the file's columns used as
is. Not a held test, not a transfer; "Whale" REC-local annotator labels,
no IPI voice check on the public side of the comparison; exploratory
labeling from part 2 carried over (the 19 were seen in part-1 output; the
sign/rank/rotation rules predate this file; no threshold chosen after
outcomes).

## Run

python3 -I …/w03-part3-tag-own-19.py …/experiments/paired-starts.csv
(verbatim tail in the script log; key lines):

```
rows=19
W03_reproduced: close=4 joint_close=3 far=15 joint_far=0 (paper: 3 of cav 4 close, 0 of 15 far)
margin_19: negative=0.158(3/19) close_neg=0.750(3/4) far_neg=0.000(0/15) le50ms=0.105(2/19) close_le50=0.500(2/4)
association: joint_events=3 all_negative_margin=3/3 negative_margins_that_are_joint=3/3
rec_groups={sw078a:2, sw085a002:3, sw085a003_20590:7, sw090a:1, sw140b_Coda_27:6} product_combos=252 (paper: 252 - see note)
rotation_null_ge3_joint_close: hits=37/2000=0.018 (paper reports 4 of 252 reach three)
reference_public_F2: close_neg=84.3%(273/324) le50=75.0%(243/324) far_neg=14.2%(83/583) ...
```

## Findings (closing the loop on the repo's own material)

1. Faithful reproduction. The frozen W03 funnel applied to the repo's own CSV
   returns exactly the published counts: 4 close opportunities, 3 joint
   split-five switches within 250 ms; 15 farther, 0 joint. No definition
   drift between the paper text and the file.
2. The rotation null is reproduced two ways. W03 reported "four of 252
   rotation combinations reach three"; the CSV's per-recording counts
   multiply to 2x3x7x1x6 = 252 exactly (their 252 was THIS product, not a
   number I had to match by construction), and my 2000-shuffle within-rec
   null puts the >=3-close-joint arrangements at 1.85% (37/2000) against
   their 4/252 = 1.59%. Order consistent, same floor; both descriptive at
   n=19/4 close (their words: "both p values are descriptive only").
3. The margin discriminator is dead INSIDE the funnel too, not only in the
   population. On the 19: margin negative overall 3/19 (15.8%); among the 4
   close pairs 3/4 (75%) are negative and 2/4 (50%) by 50 ms or more. The
   margin<0 <-> joint association is perfect (3/3 joint events negative,
   3/3 negative margins are joint events), but the funnel's own close
   sample is 75% margin-negative WITHOUT regard to any switch - the 3
   events sit on a 3-of-4 default. Public F2 close baseline is 84.3%
   negative (273/324; 75.0% by 50 ms+), so "the later voice started before
   click two could arrive" is the close-start default on the population AND
   the 75% default inside the funnel's 4. Margin sign carries no
   discriminating information anywhere: it co-occurs with the 3 events and
   with ~3 of every 4 close starts generally. The funnel's ONLY content is
   the co-occurrence COUNT itself (3/4 vs 0/15; the public 29/324=9.0% vs
   21/583=3.6%; independence baseline 10.65 expected close vs 29 observed,
   Fisher 0.0008 exploratory; the lag-rank rotation null p=1.0, AUC 0.358:
   no rankable timing).
4. What W03 is left with, after the autopsy (all numbers above, frozen
   rules): a funnel that admits ~1.5% of the public two-voice population
   (strict new-call regular gate: regular opening 4.8% of the table), three
   funneled events on two tag dates, a perfect-but-sample-default margin
   association, a rotation null at ~1.6-1.9%, and a public-table local
   split-five clustering excess beyond the marginal product (bucket-level,
   no rank structure). Nothing in that set supports "both voices changed
   rhythm before the second click could arrive" as a DISCRIMINATING fact -
   the margin fact is inherited from the close-start population, not added
   by the funnel.
5. T02 status after the full dive: on public labels at n=907 the earlier
   call's own split-five shape ranks joint changes weakly above the
   within-REC label shuffle (AUC 0.556, p_rot 0.024, exploratory, no
   multiplicity guard), the named bout-density rival does not rank (AUC
   0.475, p 0.226), and the public margin sign says the timing fact is
   population-default. A held T02 pass still needs synchronized two-tag
   material with independently assigned voices (the open ask since T01).

## Decisive next (unchanged, now fully repo-sided)

The repo already holds the tag-side 19; the public side is the S01 replay
input + the part-2 numbers. What would close W03's own sentence is the
one-line correction the numbers authorize today, as a PR whenever wanted
(no commit/push from this run): "three events on two dates in the funnel
admitting ~1.5% of the public two-voice population; the negative-margin
'before click two' fact is the close-start default on the public table
(84%) and the 75% default inside the funnel's own close sample, so it is
not the discriminator the finding's sentence reads as; what survives
verbatim is the count (3/4 close vs 0/15 far, ~1.6-1.9% rotation) and the
public local split-five clustering excess (29 vs 10.65 independence
expectation, Fisher p=0.0008 exploratory, no rank structure under the
within-REC rotation null, p=1.0)". Progress bar: no movement (development
rows, sensitivity+rotation, not a held check, not a transfer).

Files (temp, uncommitted; the repo branch holds only the W01 PR #1228
commits - plan+output c3301228, owner-review cb35de65, 64-char SHA-256
restore 4538671cd, LOG 8-cell fix cd80ae8b8; PR head verified cd80ae8b8;
mergeability CONFLICTING = main drift on the four append-only record
tables, untouched per instruction):
w03-public-labels-findings.md (part 1 funnels), w03-public-labels-findings-part2.md
(part 2), this file (part 3), w03-part2-geography.py / w03-part3-tag-own-19.py.
Nothing from the dive is in any commit.
