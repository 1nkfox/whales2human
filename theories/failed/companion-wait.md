# T-1326 · Does a whale stay up longer while its companion still clicks below?

**No. If anything its stay is shorter.** A sperm whale comes up after a hunt while its tagged companion still clicks below. We bet that it
would wait. On ten dates such stays were 1.2 minutes *shorter* than stays begun beside a silent companion (95% range 0.3 to 2.0).
A usual one lasts about nine minutes. Both comparisons fixed in advance agree (p = .009 and .018), so the bet is lost.

**It need not be the clicks.** Most long rests began within five minutes of a companion's coming up. A companion that still clicks is half a kilometre
down and cannot share such a rest. Among stays begun equally far in time from a companion's, 5 to 15 minutes, only 0.3 minutes are left, and that is well within chance.

**"Shorter" is a lead, not a finding.** It fails our own rule without 2015-03-19, without stays over 18 minutes, and once depth records
fill the holes in the click lists.

@gulldan with Claude · [#1326](https://github.com/DenisSergeevitch/whales2human/pull/1326)
· [plan and definitions](../../experiments/companion-wait/plan.md)
· [first commit, before any score](https://github.com/gulldan/whales2human/commit/362dd441c8157e26bf75c5cb4ba2b41161293467)
· [replay](../../experiments/README.md#waiting-for-a-companion). Output: [score](../../experiments/companion-wait/output.txt),
[depth check](../../experiments/companion-wait/surface_time.txt), [second program](../../experiments/companion-wait/recount.txt),
[after the score](../../experiments/companion-wait/after_score.txt). Exploratory. Every date had been used in this repository before.

## The bet

A whale at the surface may hear that the other is still hunting. [Whitehead (1996)](https://doi.org/10.1007/s002650050238) suggested
that an adult puts off its dive while a calf is near and no other adult is up. We did not find a test of that. The one study we found that compared single
stays with company, [Papastavrou and others (1989)](https://doi.org/10.1139/z89-124), counted only whales alongside and saw no significant change.

For each stay we noted which tagged companions clicked in the two minutes before the whale came up. Then we took two stays by one
whale, begun with different shares of companions clicking. How often is the one with more clicking the longer? With no reaction the answer is not
exactly one half, so chance is measured twice: with the whale's own stays turned round in their order, and with its clock moved by 10 minutes to 2 hours.

## What happened

| Date | Stays | All companions click / all silent | Share | Chance |
| --- | ---: | ---: | ---: | ---: |
| 2002-09-11 Gulf of Mexico | 10 | 2 / 7 | .65 | .60 |
| 2010-08-10 Azores | 14 | 5 / 4 | .46 | .53 |
| 2010-08-16 Azores | 30 | 10 / 10 | .40 | .53 |
| 2014-04-29 Dominica | 11 | 5 / 3 | .43 | .43 |
| 2015-03-02 Dominica | 10 | 0 / 6 | none | |
| 2015-03-19 Dominica | 39 | 11 / 2, and 10 with some clicking | .29 | .50 |
| 2015-03-31 Dominica | 9 | 1 / 6 | .00 | .62 |
| 2015-04-01 Dominica | 14 | 6 / 6 | .31 | .48 |
| 2018-05-20 Dominica | 15 | 7 / 7 | .29 | .54 |
| 2021-08-03 Azores | 13 | 9 / 2 | .20 | .40 |
| **All, 23 tags** | **165** | **56 / 53** | **.35** | **.52** |

The remaining 46 stays have no clear cue. Twelve whales lie below one half, four above, two on it. By the [plan's rule](../../experiments/companion-wait/plan.md#decision) this reads
"the prediction failed and the opposite is a lead". A second program, written from the plan alone, gives the same counts, share and p.

**Hardly anybody waited.** A clicking companion goes on for another 16 minutes (median), so a whale that waits for silence stays up about twice as long as usual.
Of the 56 stays beside clicking companions, two lasted over 15 minutes.

## Clicks, or two whales in step?

We split the stays after the score. *In step* means within five minutes of a companion.

| When the whale came up, its companions were | Stays | Against its own middle stay | Over 15 min |
| --- | ---: | ---: | ---: |
| all clicking | 56 | −0.4 min | 2 |
| all silent, neither up nor down in step | 19 | −0.3 min | 0 |
| all silent, went down in step | 4 | +0.1 min | 0 |
| all silent, came up in step | 8 | +1.6 min | 3 |
| all silent, both | 22 | +0.7 min | 3 |

**Out of step, a silent companion goes with the same stay as a clicking one.** The difference in the score comes from pairs in step.

The click lists miss some hunts and rests. Ten tags have a depth record, so we filled their lists in. That adds ten stays, three of them over an hour, and settles some
unclear companions. Minutes a stay is longer (+) or shorter (−), their 95% range and both p:

| When | Click lists, as scored | Lists filled in with depth | Depth for both whales, 64 stays |
| --- | --- | --- | --- |
| more companions click (the plan) | **−1.2** (−2.0 to −0.3), .009 / .018 | **−0.8** (−1.5 to +0.3), .035 / .184 | **+0.3** (−1.5 to +1.4), .76 / .31 |
| the same, stays begun 5 min or more from a companion's | **−0.6** (−1.3 to +0.3), .098 / .39 | **−0.4** (−0.9 to +0.4), .12 / .42 | **+0.2** (−2.5 to +2.7), .78 / .32 |
| the same, 5 to 15 min from it | **−0.3** (−1.8 to +0.8), .81 / .89 | **−0.3** (−0.8 to +0.7), .84 / .99 | **+0.8** (+0.1 to +6.0), .018 / .001 |
| it came up within 5 min of a companion | **+1.3** (+0.6 to +2.5), .002 / < .001 | **+0.9** (−0.2 to +1.7), .12 / .10 | **−0.3** (−1.4 to +2.0), .90 / .98 |

- **With the timing alike, little is left for the clicks.** A silent companion usually comes up sooner than a clicking one. The third row takes that away. One cell there points
  the other way, to longer stays beside a deep companion. It holds a tenth of the weight of the score.
- **Long rests begin together.** With the lists filled in, 11 of 15 stays over 15 minutes began in step with a companion's, against 50 of all 175. These 11 are seven occasions on five dates,
  not separate cases. [Galápagos groups](https://doi.org/10.1163/156853991X00328) spent a quarter of their hours gathered at the surface, with few hunting clicks.
- **That coming up in step makes a stay longer is not shown either.** We tried about 35 such facts on these stays after the score, it fades when
  the lists are filled in, and it is absent where both whales have a depth record.
- **Clicks on both lists fit two whales in step.** Fifteen stays begin or end on clicks that two tags list. Thirteen have a clear cue, all of them silent. All 13
  began in step and 11 ended in step, on shared clicks that open the next hunt. They run 1.7 minutes over the whale's own middle. Without the fifteen
  the score is .41 against .51 (p = .157 and .191).
- **One planned check leans towards the clicks.** A companion on its way up is already silent. Stays beside it are longer than beside a clicking one, which wins only .33 of pairs (.53, p = .035 and .032),
  and no different from stays beside one that is up, .52 (.56). But it is about to come up in step, so this does not tell hearing from company.
- **Others see the same pairs in step.** On most of these dates companions [hunt in the same minutes](https://github.com/DenisSergeevitch/whales2human/pull/1351),
  [start together after a rest](https://github.com/DenisSergeevitch/whales2human/pull/1357) and [dive together by pressure](https://github.com/DenisSergeevitch/whales2human/pull/1363).
  All three were open when we wrote this.
- **We had the rival with the wrong sign.** The plan thought of whales that *leave* together, which would lengthen stays beside a clicking companion. What shows is *resting* together.

The split uses what the companion did later. It describes these stays and forecasts nothing.

## Every planned check

The same score with one thing changed. *Holds* means p ≤ .05 in both comparisons, as our rule asks.

| Changed | Share (chance) | p | Shorter beside clicking |
| --- | ---: | ---: | --- |
| Stays read from depth, ten tags, 54 stays | .35 (.54) | .054 / .172 | fails |
| Without stays on clicks two lists share | .41 (.51) | .157 / .191 | fails |
| Only stays up to 18.2 min | .38 (.51) | .070 / .097 | fails |
| Silences of an hour or more counted as the longest stays | .41 (.51) | .110 / .166 | fails |
| Without 2015-03-19 | .37 (.53) | .039 / .079 | fails |
| Only after hunts of like length | .36 (.51) | .043 / .053 | fails, just |
| Minutes of silence instead of minutes at the surface | .41 (.51) | .135 / .193 | fails |
| Azores alone | .38 (.51) | .230 / .212 | fails |
| Dominica alone | .30 (.52) | .011 / .021 | holds |
| Clocks measured from shared sounds | .29 (.51) | .008 / .010 | holds |
| Without any other one date | .33 to .36 | .044 or less | holds |
| With 2003-09-10, a week of sonar trials | .36 (.53) | .009 / .019 | holds |
| Minutes above the middle of the whale's earlier stays | .26 (.53) | < .001 / < .001 | holds |
| Companions read 4 min later | .28 (.50) | .001 / < .001 | holds |
| Companions read 7 min later | .29 (.46) | .020 / .003 | holds |
| Any companion clicking against none | .34 (.53) | .010 / .029 | holds |
| Silence judged without the companion's next click | .36 (.53) | .006 / .017 | holds |
| Companions read over 1 min | .31 (.52) | .001 / .001 | holds |
| Companions read over 3 min | .36 (.53) | .015 / .046 | holds |
| Hunts split by 7 min of silence | .35 (.52) | .009 / .016 | holds |
| Climb and descent at 1.2 m/s | .29 (.53) | .001 / .001 | holds |
| Climb and descent at 1.6 m/s | .34 (.51) | .008 / .013 | holds |
| 2010 clocks moved by −5 min | .31 (.51) | .002 / .002 | holds |
| 2010 clocks moved by +5 min | .36 (.52) | .015 / .029 | holds |

- **None of them says "longer".** Nor does reading the companions later, when the whale has had time to listen.
- **What came before.** The *hunt* before a stay was longer in .61 of pairs when more companions clicked (.50 by chance, p = .090 and .102). The *stay* before shows nothing, .51 (.47).
- **sw15_078d and its clock.** [T-1229](../../experiments/companion-stop/plan.md#exact-definitions) never paired this tag with a or b, because the record of c, which links them, skips 9 to 17 seconds.
  Here all four share one clock. The cue looks at two minutes of clicks, so seconds hardly matter: moving d by 20 seconds
  either way changes one cue or none, and p stays at .017 or less.
- **Our estimate leans towards "shorter".** Against depth it makes the stays beside clicking companions 0.7 minutes too short and those beside silent ones right.
  Read from depth, the share is still .35.

## Single stays that do not fit

- **One whale did what we had bet on.** On 2015-04-01 it came up while its companion clicked and stayed 19 minutes. The other came up nine minutes after it and the two left within a minute of each other.
- **Another stayed 31 minutes** on 2010-08-16 after coming up beside a clicking companion. The other came up seven minutes after it and was gone a quarter of an hour before it left.
- **The longest scored stay, 54 minutes on 2021-08-03, looks like taking turns.** The two whales climbed side by side: of the last 20 clicks before the stay 19 are on both lists, and the whales' own depths at them agree to half a metre.
  One went down again after eight minutes and hunted for 37. The other stayed up all that time and began to click ten minutes after the hunter had stopped. Our cue is read when a whale comes up, so it calls this stay silent.
  No depth record covers it. Without it the score is .36 against .52 (p = .015 and .032).

## What this does not say

- **Not that nobody ever waits.** Six silences of more than an hour began beside clicking companions, two beside silent ones. The plan left them out, because such a gap can hide a hunt. None of the six has a depth record.
- Not that the clicks do nothing. With the timing alike, anything from 1.8 minutes shorter to 0.8 longer remains possible.
- Nothing about calves. Whitehead's idea needs one nearby, and the table does not say.
- Nothing about whether the listener heard the clicks, or how far apart the whales were.
- Nothing about untagged companions. Two to four whales carry a tag, and a group is usually larger.
- Thirteen of the 23 tags have no depth record, so what their lists miss stays missing.

## What would settle it

New dates with a depth record on both whales. Compare only stays begun equally far in time from the companion's. On these ten dates that leaves a range of 2.6 minutes,
and four times as many would halve it. **Any sound tested against time at the surface needs this step first,** or the shared rests will answer in its place.
These ten dates are used up for this question.

Data: [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), Marques and the tag teams, no licence stated, read for local analysis, no rows included.
[S06](../../SOURCES.md#s06-depth-and-posture), Jacobs and colleagues, CC BY 4.0, depth only. Clocks as in [T-1229](../current/companion-stop.md).
