# T-214 · The wearer did not follow another whale's calling pace

**Knowing how fast another whale had just been repeating its codas did
not improve a forecast of when the tag wearer would call next.** A
whale calls codas at a rough pace, one every few seconds. If whales
converge on each other's pace, the wearer's next coda-to-coda period
should be shorter after hearing another role call quickly. The fitted
coefficient did point that way in every fold, but it was too small to
help on held-out dates. It hurt on the 2023 birth encounter. An unheard
*future* period of the same caller did as well as the heard one.

Owner @Takexito · [#214](https://github.com/DenisSergeevitch/whales2human/pull/214) · [frozen plan](../../experiments/pace-following-plan.md)
· [scorer](../../experiments/pace_following.py) · [independent
recount](../../experiments/pace_following_check.py). Parent: the recipient
goal in [AGENTS.md](../../AGENTS.md) and [T02 shared rhythm](../current/shared-rhythm.md).

## The forecast

The decision is made at the end of the wearer's coda, time τ. Call this
coda B's current coda and the one before it B's previous coda.

- **Outcome:** `ln T`. T is the time from the start of B's current coda
  to the start of its next annotated coda. It must be ≤ 30 s and in the
  same recording.
- **Baseline:** B's previous period P, the number of other-role codas
  that finished in the last 10 s and the length of B's current coda.
- **Update:** adds `ln Q`. Q is the start-to-start period of the two
  latest finished codas of the caller, the other role whose latest coda
  finished most recently, within 10 s of τ.
- Every feature uses only codas that had **ended** by τ.
- **Fit:** ridge regression, leave one development date out, scored by
  mean squared error and averaged equally across dates.

Sources: [S01](../../SOURCES.md#s01-dominica-dialogues) dialogues (Sharma et
al. 2024) on the seven development dates, one tag each. Then [S05](../../SOURCES.md#s05-birth-encounter)
(Aluma et al., 2023 birth encounter, 17 recordings) was scored once
with the model frozen on all seven dates.

## Result

| Date (tag) | Scored | Baseline MSE | Update MSE | Gain | z coefficient |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 (106a) | 20 | 0.273320 | 0.272399 | +0.000921 | +0.0198 |
| 2014-04-24 (114b) | 10 | 0.036995 | 0.033856 | +0.003139 | +0.0188 |
| 2014-04-29 (119b) | 7 | 0.053575 | 0.061489 | −0.007914 | +0.0238 |
| 2015-03-02 (061b) | 285 | 0.173097 | 0.173739 | −0.000641 | +0.0289 |
| 2015-03-19 (078a) | 42 | 0.237896 | 0.235975 | +0.001920 | +0.0142 |
| 2015-03-26 (085a) | 114 | 0.183278 | 0.184444 | −0.001166 | +0.0281 |
| 2015-03-31 (090b) | 16 | 0.055560 | 0.054783 | +0.000777 | +0.0201 |

| Frozen criterion | Observed | Needed | Pass |
| --- | --- | --- | --- |
| (a) Date-averaged gain vs within-REC shuffle of the cue | −0.000423. The shuffle 95th percentile was +0.000721 and 283/1,000 shuffles did as well. | > 0 and > q95 | no |
| (b) Dates with positive gain | 4/7 | ≥ 5 | no |
| (c) Folds with positive coefficient | 7/7 | ≥ 5 | yes |
| (d) Without 2015-03-02, refit on six dates | −0.001422, 3/6 positive | > 0 | no |
| S05 transfer, recording-averaged | −0.001871, 7/17 positive | > 0 | no |

**Verdict: failed** under criteria (a) and (b). The pace cue gave no
held-out forecast gain on S01 and none on the separate 2023 encounter.

### Controls

- **Power.** Adding synthetic following of a quarter of the log gap,
  `y' = y + 0.25 (ln Q − ln P)`, gave a gain of +0.015891 on 6/7 dates.
  That is about 38 times the size of the observed loss, which has the
  opposite sign. The design can detect moderate following.
- **Future-cue placebo.** The comparison used the 421 events for which
  the same caller had a later period (two codas starting after τ, so not
  heard by τ). The heard period gained +0.000396 (5/7 dates) and the
  unheard one gained +0.000597 (4/7). An unheard cue doing as well is
  *consistent with* a shared pace or shared state. It does not identify
  that as the cause.
- **Raw split (post hoc, exploratory).** Pooled over dates, the median
  T/P was 0.927 when the caller had been faster than B (Q < P) and 1.031
  otherwise. Shuffling Q within each recording produced a median
  difference of +0.087 against the observed +0.104, and 123/1,000
  shuffles were at least as large. Most of the raw split is *consistent
  with* B regressing toward its usual period and with pace shared across
  a recording. Q < P is more likely when B's own last period was long.

By date (median T/P, caller faster | not): 106a 0.874 | 0.933 (10 | 10),
114b 0.987 | 0.942 (7 | 3), 119b none | 0.980 (0 | 7), 061b 0.927 |
1.033 (143 | 142), 078a 0.852 | 1.047 (20 | 22), 085a 0.948 | 1.045
(40 | 74), 090b 0.950 | 0.953 (5 | 11).

### Counterexamples

- 2014-04-29 (119b) has only seven events, all with a caller no faster
  than B. The update raised its error the most (−0.007914).
- 2015-03-02 (061b) supplies 285 of 494 scored events. The coefficient
  there was the largest positive one, yet the gain was negative.
- In S05 the largest losses came from CETI23-280 (−0.011308, 26 events),
  CETI23-287 (−0.008866, 278) and CETI23-281 (−0.007303, 84). The biggest
  recording, CETI23-292 (800 events), also lost (−0.001068).

## Exclusions and coverage

Every coda is accounted for. Reasons are checked in the order of the plan.

- **S01:** 3,840 rows = 1,387 on unused tags + 1,593 non-role-1 codas
  (context only) + 860 role-1 codas.
  - The 860 split into 494 retained, 71 first in the recording, 17 with
    a previous period outside 0.5–30 s and 66 with no later B coda.
  - Of the rest, 0 next B codas started before τ and 17 came more than
    30 s later.
  - 187 had no caller with two finished codas, the latest within 10 s.
  - 8 had a caller period outside 0.5–30 s.
- **S05:** 5,731 codas, each treated once as B = 3,561 retained + 103
  first + 270 previous period out of range + 47 with no next + 0 early +
  138 more than 30 s later + 1,270 with no caller + 342 with a caller
  period out of range.

A missing next coda is **unknown** and abstains (83 S01 events). It is
never coded as silence. A caller is required to have *annotated*
finished codas. A recording stretch without annotated calls from
another role gives no cue and no event. It is not treated as evidence
that the other whale was quiet.

## Limits

- Roles are local annotation labels. Role 1 is presumed, not verified,
  to be the wearer. The caller role may pool several animals, so Q can
  mix voices.
- One recorder per date. Nothing shows the wearer heard the caller.
- The S01 development dates and S05 were used before for other timing
  questions, so the S01 part is exploratory. S05 is a different
  encounter, team and year, but it is a single encounter.
- One date supplies 58% of the S01 events.
- The outcome is conditional on an annotated next B coda within 30 s.
  Long periods are under-represented, and the same way for both models.

## Next decisive test

Find natural perturbations of one whale's pace, such as a sudden
change of the caller's period while B's own period is steady. Use paired
tags with independently assigned voices and complete annotation
windows. Compare the heard change with the same caller's unheard future
change on dates no earlier PR has used.

## Reproduce

```sh
python3 -I experiments/pace_following.py "$D"         # about 15 s, standard library
python3 -I experiments/pace_following_check.py "$D"   # separate implementation, no shuffles
```

See [experiments/README.md](../../experiments/README.md#pace-following) for
the expected output.
