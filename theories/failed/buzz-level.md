# T-300 · A feeding buzz did not reliably predict another whale levelling off

When one whale began a rapid series of feeding clicks, a second whale
sometimes went from steady climbing or diving to almost no net change
in depth. That happened in **28 of 546** forecasts after a buzz (5.1%)
and **53 of 1,180** without a marked start (4.5%). Giving the buzz
extra weight made the prediction worse on **three of four tag pairs**.
The second whale's own history gave the lowest average error.

Retire this specific adjustment. [PR #300](https://github.com/DenisSergeevitch/whales2human/pull/300)
· @lazarevtill with OpenAI Codex · [plan and decisions](../../experiments/buzz-level-plan.md)
· [commands and all misses](../../experiments/README.md#buzzes-during-vertical-travel).

## What counts as levelling off?

Take a whale B at least 100 m deep. For two minutes it has moved
at least 20 m each minute in the same vertical direction. Will it
finish the next minute within 10 m of its present depth? A turn
within that minute can give the same result as swimming horizontally.

At B's minute boundary, use the latest complete minute on A that ended
at least 60 seconds earlier. In 2019 the gap was 66.2–113.8 seconds.
A mark means at least one terminal buzz start assigned to A by the
source team. Zero starts can include continued clicking. A buzz may
indicate a prey pursuit. It does not establish capture. We have no
pulse times or waveforms here to check echoes, precise alignment,
direct paths, separation or whether B heard A.

Compare three probabilities on identical minutes. Start with B's
depth, recent vertical changes, fluke strokes and buzz history.
Then include A's movement and earlier buzz activity and the difference
in depth. Finally raise the odds for a buzz and lower them for a
zero. The ratio at equal history is 1.5. A separate model estimates
how predictable A's mark was, so expected marks change the forecast
less. All fits use earlier deployments only. The
[fixed regression and score](../../experiments/buzz-level-plan.md#contest-and-decision)
give each whale equal weight in its pair and each pair equal weight.
Lower log loss is better. Counts below are unweighted.

## Test on four 2019 deployments

[Wensveen et al. and the 3S-2019-OPS team, S160W](../../SOURCES.md#s160w-norway-2019-paired-tags)
identified the wearers and audited their click trains. Use their
baseline mask and the four pairs of [#160](https://github.com/DenisSergeevitch/whales2human/pull/160).
Keep both directions and overnight rows together. Exclude the
[S164F double deployments](../../SOURCES.md#s164f-double-deployments)
identified in [#164](two-tags.md). We used only b and c in experiment
8. Dates below are the first deployment dates in each pair.

| Pair, 2019 | Small changes after buzz | After zero starts | B alone | Both histories | Add buzz |
| --- | ---: | ---: | ---: | ---: | ---: |
| Aug 29, 241a/b | 17/229 | 21/479 | .186651 | .191804 | .189515 |
| Sep 1, 244a/245a | 3/39 | 14/191 | .256623 | .264476 | .266231 |
| Sep 12, 255b/c | 1/184 | 12/398 | .104863 | .102579 | .103561 |
| Sep 16, 259a/b | 7/94 | 6/112 | .224367 | .237791 | .238337 |
| **Total counts, equal-pair losses** | **28/546** | **53/1,180** | **.193126** | **.199163** | **.199411** |

Of 8,774 B minutes, 1,796 lacked eligible B history or period,
2,359 were shallow, 1,912 failed the travel rule, 976 lacked eligible
A history and five lacked B follow-up. All support floors passed.
The update reduced loss on 1,155 rows and raised it on 571. Of the
1,155 improvements, 1,127 were downward adjustments when
there was no mark and B continued to move more than 10 m net.
At a 0.5 cutoff no model predicted any of the 81 events. The test concerns
the quality of low probabilities, including the size of each miss.

- **A counterexample.** After a buzz on 255c (mtab row 15684), 255b
  had climbed 57.2 then 23.8 m by row 14680. The update raised the
  forecast from 28.3% to 37.0%. B reversed and went 23.4 m deeper.
  A reversal can still miss the target by a wide margin.
- **A costly zero.** At 245a row 6152, B had climbed 26.7 then
  34.4 m. With zero starts on 244a row 5517 the probability fell
  from 7.6% to 5.8%. B went just 2.3 m deeper.
- **A success.** At 259a row 16339, a buzz on 259b row 16636 raised
  the prediction from 5.3% to 7.5%. After climbing 88.8 then 70.1 m,
  B climbed only 0.9 m.

## Could a different comparison rescue it?

- **Earlier movement.** When B had yet to slow across its last two
  minutes, loss rose from .178545 to .180856 on 870 forecasts.
  Slowing within a minute remains invisible.
- **Timing.** Cycle A's flags among eligible minutes within direction
  and UTC hour, holding the histories fixed. In 1,582 rows the block
  contained both flags. Of 1,999 rotations, 196 did at least as well
  (plus-one tail .0985, mean loss .200867). This tests local order
  imperfectly since gaps separate eligible rows and relocated flags
  can disagree with the surrounding activity.
- **Dependence.** Dropping one pair gave savings from −.001094
  (omit 241) to +.000254 (omit 244/245). Dropping one hour of one
  pair gave −.001175 to +.000538. Counting only the first minute of
  each of 311 runs improved .255680 to .254370, still worse than
  B alone (.239912). Of 57 events with an adjacent earlier forecast,
  only the later window had a mark in five cases, only the earlier
  in six and 46 tied. Runs can start at a coverage boundary.
- **Post hoc checks.** Removing 241 erased the first-minute gain
  (.241696 to .242334). Pooling all 1,726 minutes gave a small gain
  (.173685 to .173256). The only winning pair provided 708 minutes.
  The 2019 baseline can resume after exposure. Restricting both tags
  to their first baseline block gave .191983 to .191590 on 1,132
  minutes, still worse on three pairs. Even choosing the best common
  nonnegative weight on the full test outcomes saved just .000014
  against both histories (weight .0778 on the log odds scale).
  None met the .001 target consistently. These are sensitivity checks.

## Earlier observations and limits

[Isojunno and the field teams, S148M](../../SOURCES.md#s148m-norwegian-minute-records)
supply development minutes. Use Start_UTC within this release only.
The [2005 hour discrepancy](buzz-depth.md#hour-labels) precludes
assuming absolute agreement with attachment times. Use the
[2005 pair](../../SOURCES.md#s95t-norway-deployment-clocks) 199a/b and
[2017 pairs](../../SOURCES.md#s101t-paired-tag-times) 182a/b and 186a/b
before the experimental runs. Holding out each pair in turn gave
the following errors.

| Held out | Small changes / forecasts | Both histories | Add buzz |
| --- | ---: | ---: | ---: |
| 2005 Jul 18 | 15/278 | .216309 | .216896 |
| 2017 Jul 1 | 11/98 | .399404 | .400778 |
| 2017 Jul 5 | 7/245 | .127214 | .127610 |

Of 6,123 rows the same exclusions in order were 2,914, 1,382,
1,068, 136 and two. The adjustment lost here too. The
[second calculation](../../experiments/buzz_level_check.py) by Codex
used another reader, matched forward from A and solved the regression
equations separately. All 2,347 matches, outcomes, probabilities
and losses agreed within 1e−8.

This exploratory reanalysis shares observations with
[T-95](shared-foraging.md), [T-174](gulf-ascent.md),
[#163](https://github.com/DenisSergeevitch/whales2human/pull/163),
[#179](https://github.com/DenisSergeevitch/whales2human/pull/179) and
[#194](https://github.com/DenisSergeevitch/whales2human/pull/194).
Four test pairs leave considerable uncertainty. Dive phase, prey or
disturbance could affect both whales. A decisive follow-up needs new
pairs with acoustic arrivals measured at B, prey depth and continuous
tracks to distinguish a sustained change from a turn already underway.

## What the continuous records show

**Two apparent hits were turns.** On two occasions a calf finished the
forecast minute within 10 m of its starting depth. In both minutes it first
went over 23 m deeper. The original endpoint counts both as hits, so
it cannot distinguish a turn from staying at one depth.

This [follow-up plan](../../experiments/buzz-arrival-plan.md) checked
two 2016 encounters off Dominica, new to T-300 and already used by
[#291](https://github.com/DenisSergeevitch/whales2human/pull/291)
and [#305](https://github.com/DenisSergeevitch/whales2human/pull/305).
[Tønnesen et al., S-T18](../../SOURCES.md#s-t18-tag-wearers) supply
acoustic marks and wearer information. [Jacobs et al., S06](../../SOURCES.md#s06-depth-and-posture)
supply continuous pressure. **No buzz could be verified on both an
identified caller and the recipient.** We could retest the motion
criterion, but the original model needs complete histories, including
strokes and observed zero-start minutes. We have no new log-loss score.
The [release search](../../SOURCES.md#s300r-receiver-search) is bounded
by what was publicly accessible.

Use the first whole minute on the calf's file clock 120 to <180 s
after each mark. This places the mark in a completed minute with a
further minute of separation. Collapse duplicate decisions. Keep the
two 20 m changes and 100 m threshold. Check every pressure sample
from two minutes before to one minute after. Compare all eligible
minutes on the same track, including marked ones. These overlapping
comparisons cannot estimate the effect of receiving a buzz.

| Mark used | Eligible decisions | Ended within 10 m | Stayed within 10 m at every sample | All travel minutes, small endpoints |
| --- | ---: | ---: | ---: | ---: |
| Apr 24, observed on calf A's tag | 4 | 0 | 0 | 2/56 |
| May 12, adult tag, literal centres | 6 | 0 | 0 | 2/16 |
| May 12, same marks, corrected | 9 | 2 | 0 | 2/16 |

### April 24 · Sound on the calf's recorder

The authors assigned buzzes using the pulse spacing of neighbouring
clicks. Fig. 3m–p shows six blue clusters on the calf's recorder,
at about **2823, 9228, 9411, 15487, 15564 and 15820 s** in 115a.
Each has blue points in the corresponding angle panel. These are the
same clicks plotted twice. The first visible point approximates
receipt at the recorder. A direct path, exact first arrival, hearing
and the adult's identity remain unresolved. Exclude two red calf buzzes.

The second same-date file, 115b, lasts 9,494.8 s. The six clusters span
12,997.8 s. At most five can fit under any constant time shift, even
granting the entire file. [Assayag et al., S19A](../../SOURCES.md#s19a-retagged-deployment)
has 45 coda rows for 115b and none for 115a to match across devices.
There is no basis here to assign the six sounds to 115b.

Two decisions lacked sustained travel. In the other four, the calf
climbed **84.6, 99.1, 16.3 and 97.8 m** respectively. It was already
slowing in the third case. Moving the marks five minutes earlier
left no eligible movements, and five minutes later gave 0/3. Both
±20 s checks gave 0/4. All 60 choices of integer minute phase gave
zero small changes on four or five decisions. This one calf offers
little power to test a rare event.

### May 12 · Two wearers, uncertain reception

Use Jocasta's adult marks and calf J's pressure. Nine cross-tag coda
matches with four or more clicks and each gap within 2 ms place the
adult clock 109.24–109.38 s ahead. Use 109 s as in #305. These codas
cannot verify the path of a subsequent buzz. Moving Fig. 1d circles
right and down by the .229 point stroke width reduced adult depth
error from 8.08 to 0.23 m. It moved marks 16.2 s later. Of 119,
78 literal or 79 corrected marks fall on the calf's record. The
corrected marks give 69 unique decisions. Of these 57 are shallow
and three fail prior travel, with full pressure coverage for the nine
remaining. Literal centres give 71 decisions, 62 shallow and three
failing travel.

Just one corrected mark (2597 s) overlaps a loud adult search strip
on the calf (2574–2629 and 2638–2774 s), even allowing 20 s.
It cannot identify the caller. At the corresponding 2760 s decision
the calf had descended 22.0 m then climbed 17.8 m, failing eligibility.
Unmarked intervals do not establish absence of sound.

| Decision, calf file s | Initial depth | Deepest point | Time to deepest | Final depth |
| ---: | ---: | ---: | ---: | ---: |
| 4980 | 262.40 m | 287.04 m | 30.16 s | 258.70 m |
| 15240 | 124.18 m | 147.83 m | 33.92 s | 122.84 m |

The corrected comparison gave 1/3 small endpoints five minutes earlier,
0/3 five minutes later and 0/7 or 2/8 at −20 or +20 s. Only 22 of 60
phase choices gave any small endpoint. Of 492 overlapping decisions
across those choices, 40 had small endpoints and **none** stayed
within 10 m throughout. These are repeated measurements on one day.

### Clock checks and next test

Fit each Fig. 1 trace to its own pressure by minimizing first-half
mean absolute error over integer offsets 0–3500 s. Offsets were 10 s
(115a, 10 Hz), 2342 s (133b, 12.5 Hz) and 1 s (133a, 10 Hz). Later
errors were 2.30, 0.16 and 0.16 m. April is less precise. Allowing a
linear rescaling of plotted depth fitted on the first half lowered
its later error to 0.96 m. All decisions use the original sensor
depths. The [independent recount](../../experiments/buzz-arrival-plan.md#decision-record)
recovered the six April times within 0.1 s of the first extraction.
This measures agreement reading the plot, not acoustic precision.

On new paired tags, match the adult pulse train on the recipient's
audio with clock and echo checks. Compare the original endpoint and
maximum displacement over the whole minute with the same prior
movement controls. [Replay](../../experiments/README.md#receiver-and-continuous-depth-check).
