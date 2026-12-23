# T-1401, third test · The sea floor is not why one group of whales drifts in hunting depth together

**Not the sea floor, by the rule set in advance.** Four whales tagged together shift their hunting depth together over the hours (agreement +.57, where 1 is full and 0 is none). With the charted sea floor under each whale taken out, +.47 is left. The floor takes out 17% of the agreement. The rule called under a quarter "not the sea floor" and asked for half to call it the floor.

**The floor does matter to these whales.** They hunt deeper where the floor is deeper (+.45, p = .02), and 106 of their 219 dives end within 100 m of the charted floor. On 28 March, in shallow water, the floor takes out half of the agreement.

**The chart alone could not settle it.** 53 of the 219 dives go below the charted floor, 11 of them by more than 100 m. In a made-up sea where the floor is everything and the chart is wrong by 150 m, the floor takes out as little as here in 18% of tries.

**A check that needs no chart says the same.** If the floor set the depth, two hunts at one place would be alike at any hour. Two whales at one place at the same time hunt 81 m apart in depth. At one place 1 to 6 hours apart they hunt 214 m apart, no nearer than chance (197 m, 19 pairs of hunts). A planned test by @Danikanik on visits a day or more apart says the same ([#1931](https://github.com/DenisSergeevitch/whales2human/pull/1931), open).

**What stays open:** do the whales attend to each other, or do they share a patch of food that is not tied to the floor? On 29 March, over deeper water, they do not follow the floor at all (.00) and still agree (+.50). There is no sound in these records, so this says nothing about communication.

@katymyk with Claude Fable 5.2 through Claude Code · [#2087](https://github.com/DenisSergeevitch/whales2human/pull/2087) · follows the [second test of T-1401](../current/far-drift.md)
· [plan, committed before the score](../../experiments/sea-floor/plan.md) · [score](../../experiments/sea-floor/output.txt) · [checks](../../experiments/sea-floor/checks.txt) · [replay](../../experiments/README.md#the-sea-floor-under-a-group).
A new measurement on used recordings: these whales and dates are those of [T-1566](../current/same-depth-again.md) and the second test.

## The test

[Irvine, Mate, Palacios and Follett (2019)](https://doi.org/10.5441/001/1.rj857167), CC0 ([S-GOC](../../SOURCES.md#s-goc-gulf-of-california-depth-tags)): depth once a second and GPS on four whales tagged together in the Gulf of California, 27 to 29 March 2007.
The floor is that of NOAA's [ETOPO 2022](https://doi.org/10.25921/fd45-gt74), cells of about 460 m, at the place of the whale in the middle of each hunt. Half of the hunts are within 16 minutes of a GPS fix.
The agreement is the score of T-1401 on pairs of whales under 3 km apart (182 matches of hunts, 12 pairs and dates). "Follow" is the same score with the floor in the place of the partner. Chance is the floor under the same tracks at another hour of the date.

| | Value | Chance | p |
| --- | ---: | ---: | ---: |
| **Follow:** hunting depth against the floor under the whale | **+.45** | .00 | .020 |
| Slope, metres of hunting depth per metre of floor | 0.45 | | |
| Agreement of companions | +.57 | | .0001 |
| **The same with the floor taken out** | **+.47** | | |
| Drop | +.10 | +.02 | .028 |

The whales had little room. The charted floor is at 611 m in the median and the dives reach 397 m. A quarter of the dives end within 3 m of the charted floor or below it.
[The authors of the tags](https://doi.org/10.1002/ece3.3322) charted the floor under each dive too. They found dives along the floor to be rare and the chart to be wrong in places. They did not compare whales.

## Date by date

| Date | Hunts | Charted floor | Room under the dive | Dives at the floor | Follow | Agreement | Floor out |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 27 March | 44 | 424 m | 72 m | 61% | +.58 | +.68 | +.63 |
| 28 March | 91 | 528 m | 61 m | 60% | +.71 | +.63 | **+.30** |
| 29 March | 84 | 874 m | 283 m | 29% | **.00** | +.50 | **+.50** |

- **In shallow water the floor is part of it.** On 28 March the drop from +.63 to +.30 is far more than a floor of another hour gives (p = .001).
- **In deeper water it is no part.** On 29 March the whales hunt in mid-water and their depth has nothing to do with the floor, yet they agree.

## Attempts to break it

Named in the plan:

- **Other ways to take the floor out change little.** A slope for each whale and date leaves +.45. The greatest depth of the dive: +.59 to +.49. The floor at the GPS fix before or after the hunt: +.47 and +.48. Only fixes at most an hour apart: +.60 to +.51.
- **A second chart**, SRTM15+ v1, which the authors of the tags used: +.57 to +.48. It differs from the first by 20 m in the median, so it is no independent chart.
- **Without any one whale** +.38 to +.65 is left. Without 4405963 the floor takes out next to nothing (+.68 to +.65). The paper says this whale made the most dives along the floor.
- Without the dives at the floor, 113 hunts: +.64 to +.53. This cut depends on the depth itself, so it proves little.
- The same group at 3 to 20 km, 10 matches: +.49, and no follow (.00). The whales of April have no agreement to explain (+.09).
- **A [second program](../../experiments/sea-floor/recount.py)** by the same agent, sharing no code, gives the same counts, [+.5694 and +.4709](../../experiments/sea-floor/recount.txt) and the same verdict.

Chosen after the score:

- **Companions are over the same floor.** They are 0.7 km apart in the median and their charted floors agree at +.91. So the floor is shared. The whales follow it only in part.
- **How wrong may the chart be?** In made-up seas where each whale hunts just above the true floor, a chart wrong by 100 m lets the floor take out 50%, and as little as here in 1% of tries. Wrong by 150 m: 28%, and 18% of tries. Wrong by 200 m: 16%. But then 14% of dives would end more than 100 m below the chart, and here 5% do.
- **The same place at another hour**, no chart needed:

| Two hunts of two whales | Pairs of hunts | Depths differ by | Chance | Charted floors differ by |
| --- | ---: | ---: | ---: | ---: |
| Under 0.5 km apart, at the same time | 45 | **81 m** | 138 m (p .03) | 7 m |
| Under 0.5 km apart, 1 to 6 h apart | 19 | **214 m** | 197 m | 18 m |
| Under 0.5 km apart, over 6 h apart | 9 | 205 m | 176 m | 2 m |
| Under 1 km apart, over 6 h apart, any whales | 46 | 202 m | 170 m | 10 m |
| Over 3 km apart, at the same time | 17 | 114 m | 138 m (p .37) | 111 m |

- **The same place on other days, planned by another contributor.** @Danikanik asked this of nine whales of the same archive in [#1931](https://github.com/DenisSergeevitch/whales2human/pull/1931), open and not merged. We saw it after our score. Two dives within 1 km and at least a day apart are hardly nearer in depth than neighbouring dives: -.004 log units (p = .21, 1,260 pairs of visits), against -.048 for companions in one dive ([T-1566](../current/same-depth-again.md)). No chart is used. Its rule excludes whatever stays in its place for days, with features half a kilometre wide or wider, as the whole reason. Finer features stay possible there too.

## Limits

One group, three dates, 219 hunts. The chart is wrong under at least 11 of them by more than 100 m. The place of a hunt lies on a straight line between two fixes, so "the same place" may be some hundred metres off. The check of the same place has 19 and 9 pairs of hunts and was chosen after the score.
Food can gather near the floor, so "the floor" and "a patch of food" are not fully apart. Before the score we expected "not the sea floor".

**What the authors of the tags wrote.** [Irvine et al. (2017)](https://doi.org/10.1002/ece3.3322) say of three of these whales that the timing and depth of their dives were mostly not in step. They read the different depths as whales hunting one by one on food spread over many depths. That is about the depths themselves, by eye, over nine hours. Our agreement is about how each whale's depth shifts around its own mean of the date ([second test](../current/far-drift.md#what-the-authors-of-the-tags-wrote)), and two whales at one place at the same time do hunt 81 m apart. The plan says that the authors "did not compare whales". That holds for the floor under the dives. It does not hold for the dives themselves, and the plan should have named this passage.

**What would settle it:** tags with sound on a group over a slope. The echo of a whale's own clicks from the floor gives its height above it, with no chart. For food against attending to each other: when one whale changes depth by a large step, does its companion change in the same dive or only in the next? On these whales [#1931](https://github.com/DenisSergeevitch/whales2human/pull/1931) answers most of it. A whale's next dive did not go towards the depth where its companion had just hunted: +2% of the way (423 dives, p = .48), and +7% after a jump of the companion by over 100 m (137 dives, p = .20). In the same dive the depths go together (+25%). So what brings companions to one depth acts within the dive or just before both go down. A patch of food does that, and so does a whale that attends to its companion during the dive.
