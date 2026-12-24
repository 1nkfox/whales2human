# T-2528 · Does a companion's head start in clicking predict how long a whale hunts?

**No.** Two whales hunt near each other. If the one that begins later cut its hunt short to finish with the other, a longer head start would mean a shorter hunt.
On 12 dates each extra minute of head start went with 0.01 minutes *more* hunting (95% range −0.03 to +0.09), where a habit of all listeners would give about −0.2.
Both comparisons fixed in advance see nothing (p = .69 and .68). Knowing the head start made the forecast of a new date slightly worse.

**What this rules out.** A habit of most late starters is unlikely. A habit of a quarter of them would pass unseen, and half is borderline.

**What it does not test.** Whether the listener heard the companion. And a reaction to the *silence* itself, [T-1229](../current/companion-stop.md)'s question, stays open if it is rare or adds only a minute or so.

@venglov with Claude · [#2528](https://github.com/DenisSergeevitch/whales2human/pull/2528)
· [plan and definitions](../../experiments/head-start/plan.md)
· [plan commit, before the score](https://github.com/venglov/whales2human/commit/d65436678b3ba5ef6f9a6788405be7a669e7ed41)
· [replay](../../experiments/README.md#a-companions-head-start). Output: [score](../../experiments/head-start/results/score.txt),
[second program](../../experiments/head-start/results/recount.txt), [planted effects](../../experiments/head-start/results/plan.txt),
[after the score](../../experiments/head-start/results/after.txt).
Exploratory. Every date had been used in this repository before, and nine were scored in T-1229.

## The test

At a listener's first hunting click we note how long a tagged companion has already been clicking. Everything needed for the forecast is past by then.
The hunt that follows is compared with the same whale's other hunts that day. Hunts are runs of clicks of ten minutes or more, at a median depth of at least 200 m.

Chance is measured twice. Each whale's hunts are dealt out again over its own starts, only where they fit before its next dive. And whole records are moved against each other by 10 minutes to 2 hours.

| | Slope | By chance, 5 to 95% | p |
| --- | ---: | ---: | ---: |
| Dealt hunts | **+0.012** | −0.064 to +0.053 | .69 |
| Moved clocks | **+0.012** | −0.083 to +0.062 | .68 |

94 hunts qualify. 89 of them, from 25 whales on 12 dates, carry weight. The plan asked for a slope below zero with p ≤ .05 and ≤ .10. By [its rule](../../experiments/head-start/plan.md#decision) the forecast is not supported.

| Date | Hunts with a head start | Weight | Slope alone | Slope without it |
| --- | ---: | ---: | ---: | ---: |
| 2002-09-11 Gulf of Mexico | 3 | 0% | −2.35 | +0.014 |
| 2003-07-25 US Atlantic | 4 | 0% | −0.17 | +0.013 |
| 2003-09-10 Mediterranean | 11 | 19% | −0.01 | +0.019 |
| 2010-08-10 Azores | 8 | 8% | +0.34 | −0.015 |
| 2010-08-16 Azores | 12 | 13% | −0.03 | +0.019 |
| 2014-04-24 Dominica | 4 | 1% | +0.23 | +0.011 |
| 2014-04-29 Dominica | 6 | 8% | +0.06 | +0.009 |
| 2015-03-02 Dominica | 3 | 0% | −0.37 | +0.014 |
| 2015-03-19 Dominica | 19 | 18% | +0.01 | +0.012 |
| 2015-04-01 Dominica | 5 | 12% | −0.04 | +0.019 |
| 2018-05-20 Dominica | 8 | 8% | −0.08 | +0.021 |
| 2021-08-03 Azores | 8 | 12% | −0.02 | +0.017 |

2014-04-16, 2015-03-31 and 2015-04-10 have one such hunt each and carry no weight. 2003-07-16 has none.

**Forecast of a left-out date.** Squared error 20.2 square minutes from the whale's own other hunts, 20.5 with the head start added. Better on 2 of 12 dates.

## Trying to break the answer

| Check | Hunts | Slope | p, dealt |
| --- | ---: | ---: | ---: |
| Every whale the same weight | 94 | +0.026 | .78 |
| Every companion counted, not only the last to begin | 113 | +0.032 | .90 |
| Only clocks measured from clicks on both tags | 61 | −0.012 | .41 |
| Hunts whose start or end is doubtful kept | 121 | −0.025 | .20 |
| Dates T-1229 scored / the others | 72 / 22 | +0.017 / −0.007 | .71 / .46 |
| Head start under 15 minutes | 45 | −0.151 | .28 |
| Head start over 15 minutes | 49 | +0.022 | .53 |
| Own last hunt and time of day held fixed | 79 | +0.011 | |
| The hunt *before*, which the head start cannot change | 79 | +0.044 | |
| Far pair, tens of km apart, 2017-07-05 | 13 | −0.130 | .13 |

None comes near a pass. The two steepest slopes mean little. Under 15 minutes the head starts differ too little to fix a slope: the same check [on a wrong clock](../../experiments/head-start/results/rehearsal.txt) gave −0.29.
And −0.13 belongs to two whales too far apart to dive together.

A [second program](../../experiments/head-start/recount.py), sharing no code, gives the same 94 and 89 hunts, the same slope and p of .69 and .71.

**How safe is "no"?** Added after the score. In made-up worlds some listeners stop within five minutes after their companion. How often is the slope still as high as the one we saw?

| Listeners that do it | They only stop sooner | They also go on longer |
| ---: | ---: | ---: |
| a quarter | 19% | 12% |
| half | 9% | 4% |
| three quarters | 2% | 0.3% |
| all | 0% | 0% |

So the plan's wording, "half or more is unlikely", is a little too strong. Its rule does hold up, since it wrongly shuts out a habit of half in only 1 to 2% of these worlds.
But the plain slope leaves half in reach, so we claim only three quarters and more.

## What it cannot say

- The click lists give the wearer's own clicks. Nobody measured whether the companion was heard, or its distance.
- Five of the twelve dates with weight have clocks good to a minute at best. The one for 2014-04-24 rests on tag-on times and was [never verified](../current/dive-in-step.md). A head start wrong by a minute matters little, one wrong by an hour would hide everything. The seven dates with measured clocks say the same.
- Some whales may appear on more than one Dominica date. Dates are treated as separate.
- Other companions had no tag. The listener may have followed one of them.

## What to keep, and what next

**Keep.** Most late starters do not seem to cut a hunt short to finish with the one that began earlier. When a listener's hunt ends near a companion's silence, compare that with how their dives happened to overlap.
That is the fair comparison for T-1229 and its follow-ups [T-1328](../current/silence-or-schedule.md) and [#2501](https://github.com/DenisSergeevitch/whales2human/pull/2501).

**Do not** score the head start on these dates again. **Next:** new pairs of tags with sound on both, where the companion's clicks can be found on the listener's own recorder.
Then the same forecast can be made only from what reached the listener, near pairs against pairs out of earshot.

Data: click times and depths of [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), Tiago A. Marques and the teams that tagged the whales. Clocks from
[T-1229](../../experiments/companion-stop/plan.md) and [T-1326](companion-wait.md) by @gulldan, [T-1284](sonar-on.md) by @tutaf, [T-1555](coda-1555.md), and the tag-on times of [S19A](../../SOURCES.md#s19a-retagged-deployment).
The idea of dealing out only hunts that fit is from [#2405](https://github.com/DenisSergeevitch/whales2human/pull/2405) by @NikitaZhidkov.
