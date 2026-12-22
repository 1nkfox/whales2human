# Does a whale turn after its own coda? (caller-own-turn)

**Status: open, inconclusive.** Stage 3 (Caller). Owner @aklto with Claude Code.
The rule frozen on seven development dates did **not** pass the "held" check
on the later dates. Gain was positive on 3 of 4 scored dates, but the rotation
null gave p = .126. A coda the wearer made 10 to 15 s *later* (placebo) gained
about as much as the real coda (+3.57 against +2.83), and one tag (115b)
carried most of the gain. No lead of the call over the turn was shown.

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

**Reading** (wording corrected after review). No lead of the call over the
turn was shown. The future placebo gained about as much as the real cue
(+3.57 against +2.83, with no uncertainty on the difference). Most of the
0.74 gap comes from 115b, and the placebo was lower on 2016-05-13. So the
data cannot tell calling-then-turning from calling and turning that merely
co-occur within restless vocal periods, the strongest rival in the plan.
Descriptively, mean turn after an own coda was larger than without one on all
four scored dates (for example 7.7° against 4.7° on 2015-04-01). Most of that
difference is already in the rival. The 3/4 sign count includes 2015-04-10
at +0.11, which is effectively zero.

## Post hoc checks (after the result and after review; verdict unchanged)

[`caller_own_turn_posthoc.py`](../../experiments/caller_own_turn_posthoc.py)
refits on development points and scores the held dates with 499 rotations.
The reference rerun gives +2.83, p = .134.

| Check | Held gain (deg²) | Scored dates positive | Rotation p |
| --- | ---: | ---: | ---: |
| P1 Drop the 109 own codas double-credited across paired tags (90a/b, 91a/b, 119a/b; no held cue point changes) | +3.60 | 2/4 | .144 |
| P2 Rival also gets surface indicators (depth < 2 m, < 10 m) | +1.55 | 3/4 | .156 |
| P3 Abstain on steep pitch in the past 21 s only, not in the outcome window | +2.33 | 3/4 | .134 |

No held tag has 120 s or less of covered time, so the null rotated every tag
(P4). Surface state takes about half of the gain (P2), which supports the
co-occurrence reading.

## Limits

- **Tiny held sample.** 264 held points from 8 tags, 51 with the cue (6 tags on the 4 scored dates). Most
  grid times were steep (|pitch| > 60°, heading undefined) and abstained:
  778 held, 1,041 development. sw097a had no usable point and sw133b no own coda.
- **Reused dates.** The held dates are unseen *for this rule* but spent in
  other studies (W02 later dates, F04, heard-call). This is not a replication
  and could not pass "transferred".
- **Same whales.** TBB (091a, 097a), SOPH (100b) and JOCASTA (133a) also wear
  development tags. Dropping those held tags leaves +6.00 on 2 dates. That
  rests on 115b and 134a alone.
- **Credits.** `Focal` = 1 can be wrong. On 29 of the 51 held cue points (57%) a
  heard coda starts within 1 s of the cue coda, so those cue points sit in
  overlapping exchanges where credit is least certain. Dropping them leaves
  one scored date (+0.62), too few for the plan rule. Double credits across
  paired tags were not excluded in the plan (see P1).
- **Abstention looks ahead.** The planned gate drops points with |pitch| > 60°
  anywhere in (t − 21, t + 10], including the outcome window. The result holds
  only for moments that stay level for the next 10 s. A past-only gate (P3)
  gives a similar result. (The plan said t − 20; the code reads from t − 21.)
- **The null does not preserve state.** Rotated codas can land at depth, where
  turns are small, while real codas sit near the surface. P2 is a partial check.
  A null matched on depth and pitch was not run.
- **Tag shaking.** Sound production could disturb heading. The cue coda falls
  inside the 1 s window that defines h(t). This was not tested.
- **Recount scope.** The recount was written after the held result. It
  reimplements the same design to check the code: points, gains, placebo,
  rotation and verdict. It does not redo the C1/C2 selection or the
  sensitivities. S06 checksums were added to it after review.
- **Timeline.** The commit order (plan, then freeze, then result) is as stated.
  Nothing in the repository can prove that no held run happened before the freeze.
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
