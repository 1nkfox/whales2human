# Does a whale turn after its own coda? (caller-own-turn)

**Status: open, inconclusive.** Stage 3 (Caller). Owner @aklto with Claude Code.
The rule frozen on seven development dates did **not** pass the "held" check
on the later dates. Gain was positive on 3 of 4 scored dates, but the rotation
null gave p = .126. A coda the wearer made *after* the window (placebo) gained
more than the real coda, and one tag (115b) carried most of the gain.

## The question

When the tag wearer starts a coda, does its heading change more over the
next 10 s than its own prior turning, roll, pitch, depth, vertical speed,
recent calling, bout activity and elapsed bout time predict? The
[plan](../../experiments/caller-own-turn-plan.md) was committed before any score.
The [development choice](../../experiments/caller-own-turn-dev.md) between "any
own coda" (C1) and "own coda with a fast W02 opening" (C2) was then frozen,
before any held-out date was loaded.

Data: Assayag et al. [S19A](../../SOURCES.md#s19a-retagged-deployment) coda
times and `Focal` credits, and Jacobs et al. [S06](../../SOURCES.md#s06-depth-and-posture)
v2 heading, pitch, roll and depth for the same tags.

## Result

| Step | Dates | Points (cue +) | Result |
| --- | --- | --- | --- |
| Development, leave one date out | 7 | 2,149 (633) | C1 +0.129 deg², 5/7 dates; C2 −4.61 (2 scored dates). C1 frozen. |
| Held out, frozen development models | 4 scored of 6 with points | 264 (51) | **+2.83 deg², 3/4 dates** |
| Rotation null, 999 draws | same | | null mean +0.82, 95th pct +3.62, **p = .126** |
| Future placebo (own coda in t+10…t+15 s) | same | | **+3.57** (larger than the real +2.83) |

Gain = mean squared error of the rival minus that of rival + cue, on 10 s
net heading change in degrees (held mean 13.2°). Per held date: 2015-04-01
−0.78, 2015-04-10 +0.11, 2016-04-24 +10.15 (115b, 7 cue points), 2016-05-13
+1.84 (7 cue points). Without 2016-04-24 the mean gain is +0.39 (2/3).

Plan verdict: **INCONCLUSIVE** (gain > 0 but p between .05 and .20). The
placebo condition (placebo < half the real gain) also failed. An independent
recount ([check script](../../experiments/caller_own_turn_check.py), separate
code with pandas and a different rotation generator) gives the same points,
gains and placebo, rotation p = .120, and the same verdict.

**Reading.** Whales that are calling are also turning, and the calls do not
come first. The placebo shows that a coda the wearer makes 10 to 15 s *later*
predicts the turn at least as well. That fits co-occurrence within restless
vocal periods, the strongest rival in the plan, better than a call followed by
a turn. Seen descriptively, mean turn after an own coda was larger than without
one on all four scored dates (for example 7.7° against 4.7° on 2015-04-01).
Most of that difference is already explained by the rival.

## Limits

- **Tiny held sample.** 264 held points, 51 with the cue, in 6 tags. Most
  grid times were steep (|pitch| > 60°, heading undefined) and abstained:
  778 held, 1,041 development. sw097a had no usable point and sw133b no own coda.
- **Reused dates.** The held dates are unseen *for this rule* but spent in
  other studies (W02 later dates, F04, heard-call). This is not a replication
  and could not pass "transferred".
- **Same whales.** TBB (091a, 097a), SOPH (100b) and JOCASTA (133a) also wear
  development tags. Dropping those held tags leaves +6.00 on 2 dates. That
  rests on 115b and 134a alone.
- **Credits.** `Focal` = 1 can be wrong. Dropping cue points with a heard coda
  within 1 s of the cue coda (29 points) leaves only one scored date (+0.62).
- **Heading near the surface.** 115b's errors are large (rival MSE 1,201
  deg²). Heading at the surface can swing with rolling, and one such tag
  dominates the mean.
- **Overlap.** Outcome windows of adjacent grid points overlap (10 s on a
  5 s grid). The date is the scoring unit, and the null moves whole own-coda
  trains within a tag.

## Next test

The call-specific question needs moments when calling *begins* after a quiet
period with the posture held level. One way is the first own coda after
≥ 60 s of the wearer's silence, against matched quiet moments with the same
prior turning. Score it on recordings not yet used, with a pre-declared future
placebo. No public collection now pairs caller-credited codas with heading on
new encounters (see [SOURCES](../../SOURCES.md)). This stays open until one does.
