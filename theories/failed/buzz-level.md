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
