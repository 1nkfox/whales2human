# T-465 · Does the reply shortage survive the wearer's own calling cycle?

Status: **supported on reused recordings (exploratory), small effect.** This is an open
question, not a discovery.

**Most of the known reply shortage is the tag wearer's own pause after it calls. A smaller
part remains once that pause is held fixed.** Earlier work found that whales seldom start a
coda in the 2 s after another whale's coda ends: about half as often as chance
([#104](https://github.com/DenisSergeevitch/whales2human/pull/104),
[#124](https://github.com/DenisSergeevitch/whales2human/pull/124)). On the S19A tags the
same comparison against rotated other voices gives **135 wearer starts against 293.0
expected (0.46×)**. If instead we compare moments at the **same time since the wearer's own
last coda ended**, on the same tag, the expectation falls to 157.5 (**0.86×**). With other
voices' recent activity and the wearer's own recent calling in the model, the wearer's start
rate in those 2 s is **0.78×** that of other moments at the same point in its own cycle
(date jackknife 95% interval 0.63–0.96; none of 499 rotations gave a coefficient as low,
p 0.002).

The pattern is **consistent with** the wearer holding back after another whale's coda. Timing
alone cannot show who adjusts: another whale could equally time its codas to end when the
wearer is about to stay quiet. The gain as a forecast is tiny: **+0.0014 nats per start**
on held-out dates, positive on 7 of 12 scored dates.

**After review (post hoc):** the shortage persists, but the forecast gain depends on how local
the comparison is. When each start is compared only with intervals from the **same activity
cluster** on the same tag, the hazard ratio is 0.74, and the held-out gain turns **negative
(−0.0012 nats per start)**. It is −0.013 on the dominant date 2015-03-02, and 7 of 12 scored
dates stay positive. The frozen verdict below is unchanged. The positive forecast value it
records does not survive this more local comparison
([details](#post-hoc-control-after-review-same-cluster-risk-sets)).

@Takexito · [#465](https://github.com/DenisSergeevitch/whales2human/pull/465) ·
[plan, frozen before scoring](../../experiments/own-cycle-plan.md) ·
[scorer](../../experiments/own_cycle.py) · [independent checker](../../experiments/own_cycle_check.py) ·
[how to reproduce](../../experiments/README.md#own-cycle-shortage). Parent:
[T02 shared rhythm](shared-rhythm.md). Related: #104, #124, #138, #213, #359, #404.

## Why the comparison matters

A rotation keeps the wearer's codas where they are and moves the other voices. Other whales
often call soon after the wearer finishes. Their codas then end while the wearer has only just
stopped calling, and a whale that seldom restarts within seconds of its own coda would show a
"shortage" after codas it never reacted to. [#359](https://github.com/DenisSergeevitch/whales2human/pull/359)
matched time since a local voice's own last *start* on S01 and reported, as a side count, that
the 0.25–2 s shortage "remains partly unexplained" (73 vs 89.06). Here the recipient is the
identified tag wearer. The clock is the time since its own last *end*. The test was frozen in
advance and scored as a forecast.

## The test

- **Data.** [S19A](../../SOURCES.md#s19a-retagged-deployment) retagged table, 23 tag views.
  Dates come only from the `Date` column of [S01](../../SOURCES.md#s01-dominica-dialogues)
  `DominicaCodas.csv`, joined on `codaNUM2018`. sw115b, sw133b and sw134a are in 2016.
- **Case.** A wearer silence interval: from the end of a wearer coda (`Focal` = 1) to the
  wearer's next coda start, followed for at most 60 s. Follow-up is censored at the end of
  the activity cluster, because no annotated wearer start is not the same as silence. It is
  also censored where an other-voice coda of unknown end (more than 40 clicks) could still be
  running.
- **Cue at time t.** An annotated other-voice coda ended in (t − 2, t]. Only codas finished by
  t enter any covariate.
- **Rivals.** Each tag has its own free baseline hazard over elapsed time since the wearer's
  own last end (the own cycle). The model also includes other voices' coda endings in
  (t − 60, t − 2] and the wearer's own coda endings in (t − 60, t].
- **Model.** Stratified proportional hazards, ridge λ = 1, leave-one-date-out scoring, a
  date jackknife and 499 seeded within-cluster rotations of the other voices.
- **Cross-view duplicates.** Wearer codas that also appear on another tag of the same day
  (same click count, every gap within 2 ms) are flagged on both sides (457 rows). Any interval
  whose origin, target or 60 s history touches a flagged row is dropped: **372 intervals**.

## Counts

1,580 candidate wearer rows: 157 on sw133b (no wearer labels), 2 of unknown end, 372 removed
by the duplicate rule, 0 own overlaps, 6 starting inside an unknown-end other coda, 47 with no
follow-up before the cluster ended, **996 retained** (sum 1,580). Of these, 959 end in an
annotated wearer start (events) and 37 are censored.

| Date | Tags | Intervals | Wearer starts | Starts within 2 s of an other end (O) | Expected at equal own elapsed time (E_own) | Held-out gain (nats/start) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | sw106a, sw106b | 77 | 73 | 3 | 6.27 | +0.0079 |
| 2014-04-24 | sw114b | 24 | 23 | 7 | 4.31 | −0.0334 |
| 2014-04-29 | sw119a | 2 | 2 | 0 | 0.00 | (not scored) |
| 2015-03-02 | sw061b | 393 | 378 | 82 | 89.26 | −0.0000 |
| 2015-03-19 | sw078a, b, c | 60 | 60 | 8 | 9.46 | +0.0014 |
| 2015-03-26 | sw085a | 189 | 184 | 13 | 20.21 | +0.0066 |
| 2015-03-31 | sw090a, sw090b | 59 | 59 | 2 | 7.55 | +0.0155 |
| 2015-04-01 | sw091a, sw091b | 23 | 21 | 2 | 3.54 | +0.0138 |
| 2015-04-07 | sw097a | 15 | 13 | 3 | 3.87 | +0.0077 |
| 2015-04-10 | sw100a, sw100b | 69 | 67 | 10 | 8.68 | −0.0089 |
| 2016-04-12 | sw103a | 42 | 40 | 1 | 2.95 | +0.0093 |
| 2016-04-24 | sw115b | 7 | 6 | 1 | 0.65 | (not scored) |
| 2016-05-12 | sw133a | 19 | 18 | 0 | 0.00 | −0.0028 |
| 2016-05-13 | sw134a | 17 | 15 | 3 | 0.79 | −0.0427 |
| **All** | 20 tags | **996** | **959** | **135** | **157.54** | **+0.0014** |

The counts are cases, not animals. The dominant tag sw061b (one whale, one date) holds 378 of
959 starts and 82 of 135 cue starts. Several whales were tagged more than once (for example
FORK on sw078a, sw085a and sw090b), so tags are not independent animals. The per-tag table is
printed by the replay command.

## Verdict against the frozen gates

| Gate | Result |
| --- | --- |
| Premise: shortage against rotations | O/E_rot 0.461 (135 vs 293.02) |
| Coefficient in the predicted direction | β_cue = −0.2473, hazard ratio 0.781 |
| Rotation null (lower tail) | p 0.002 (0 of 499 rotations ≤ observed; median rotated β +0.077) |
| Held-out gain > 0 | +0.001436 nats per start |
| Gain > 0 on at least half of scored dates | 7 of 12 |
| Without the dominant date, removed from training and refitted | β_cue = −0.3259 (HR 0.722) |

**Supported**, as frozen. Date jackknife: SE 0.107, hazard ratio 0.63–0.96.

Sensitivity (not used for the verdict): cue window (0.25, 2] s gives HR 0.679 (O 105 vs E_own
137.6). Dropping the own-activity covariate gives HR 0.792. Without sw061b, which is the same
as without its date, HR is 0.722 on 581 starts.

## Post hoc check after self-review

The frozen rule also dropped an interval when a flagged row started **later**, inside its
follow-up, so it used marks from after the prediction time to choose the cohort. Under a
post hoc rule (`--posthoc-censor`), a flagged row excludes an interval only if it is W itself
or starts by the origin and touches the 60 s before it. A flagged row that starts later,
within follow-up and including a flagged target, censors follow-up at its start. A flagged
next wearer row that lies beyond follow-up is ignored.

The result: **1,002 intervals** are retained (6 more than frozen, all censored; 363 removed
by the duplicate rule), with the same 959 starts and 135 cue starts. E_own is 158.40, HR
**0.776** (jackknife 0.621–0.968), rotation p 0.002, held-out gain **+0.001496**. Without
2015-03-02 the HR is 0.711. With same-cluster risk sets on this cohort, the HR is 0.731 and the
gain is −0.00105. The verdict is still **supported**. The frozen numbers above are unchanged.

Earlier version of this check, corrected after review by @vezmenov: it still excluded the
interval at the origin whenever the **next** wearer row was flagged, even when that row lay
beyond follow-up (in a later cluster or more than 60 s on). That is a look-ahead. That
version gave 998 intervals (370 removed), E_own 157.46, HR 0.782 (jackknife 0.634–0.963),
p 0.002 and gain +0.001431; without 2015-03-02 the HR was 0.723. Whole-call duplicate flags
remain retrospective in every version: a coda is flagged by matching its full click train
on another tag.

## Post hoc control after review: same-cluster risk sets

Suggested by @vezmenov in review of #465 (not in the frozen plan, so not used for the
verdict). The frozen risk set for a start holds every interval on the same tag that is still
followed at the same elapsed time, which can include intervals from activity clusters many
minutes or hours away. This control keeps the same 996 intervals, clocks, covariates, λ = 1
and leave-one-date-out folds. Only the risk sets change: for each start, the comparison
intervals must come from the same tag **and the same 30 s activity cluster** and still be
followed at that elapsed time. The 60 s covariate lookups stay as defined on the tag.

Of the 959 starts, 904 have at least one competitor and 548 have a cue contrast (some
interval in the set differs from the others in z). O is 135 against E_own 160.26 (0.84×), and the
fitted hazard ratio is **0.739** (frozen 0.781). The held-out gain is **−0.00119 nats per
start** (frozen +0.00144), positive on 7 of 12 scored dates. The 378 starts of 2015-03-02 give
−0.0132. The mean over the other 581 held-out starts is +0.0066, but that is the same folds
summed differently, not a refit without that date.

| Risk set | O | E_own | Hazard ratio | Held-out gain (nats/start) | Scored dates > 0 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Frozen: same tag | 135 | 157.54 | 0.781 | +0.00144 | 7 of 12 |
| Post hoc: same tag and cluster | 135 | 160.26 | 0.739 | −0.00119 | 7 of 12 |

Reading: within the wearer's own cycle, the shortage after another coda's end does not depend
on how local the comparison is. The small positive forecast gain does: smaller, local risk sets
pose a different prediction task, and there the cue does not help on held-out dates overall.
Rotation p and the jackknife were not recomputed for this control. Both scripts print it
(`POST HOC same-cluster risk sets`) and agree to every printed digit.

## Limits

- **Reused recordings.** These tags have been studied many times, including by #104 and
  #124. This is a new test on old data, not a replication.
- **Who adjusts.** A residual of 0.78× at matched own elapsed time is what a holding-back
  listener would produce. It is also what other whales would produce if they timed their
  codas to end just before the wearer's quiet spells. Timing cannot separate the two.
- **Coverage.** Wearer starts come from annotation. Missing wearer marks inside a cluster
  would lengthen intervals. [#404](https://github.com/DenisSergeevitch/whales2human/pull/404)
  found no unmarked wearer codas after other codas in other (2018) audio, but this was not
  checked here.
- **Source of the cue.** An "other-voice end" is an annotated non-wearer coda on the
  wearer's tag. The wearer need not have heard that coda as marked.
- **Small forecast value.** The cue reorders risk within the wearer's own cycle by only
  0.0014 nats per start, and the dominant date gains nothing (−0.00005). With same-cluster
  risk sets (post hoc) the gain is negative (−0.0012), so we do not claim forecast value.

## Next test

On recordings not yet used (for example new paired tags), freeze the same own-cycle model and
test whether the 0.7–0.8× residual holds. To separate who adjusts, use cases where the other
whale's coda length was set before the wearer's own pause began. One example is a long coda
already started before the wearer finished. Also verify wearer-mark completeness from the
audio.
