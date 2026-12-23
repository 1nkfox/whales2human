# T-1838 · Hunting sperm whales roll onto their back by the left side

**When a sperm whale turns upside down on the hunt, it goes over its left side in 62% of cases and over its right side in 38%.** 16 of 18 whales off Dominica do so (p = .0001, 1,769 rolls). In full turns about the long axis, which no crooked tag can fake, it is 66%. The test was planned before the side of any roll was looked at, and a second program gives the same. Blue whales, humpbacks, bottlenose dolphins and Risso's dolphins have a preferred side when they feed, mostly the right. We found no such report for the sperm whale.

![Share of rolls by the left side for each whale](../../experiments/right-handed/results/side.png)

2026-12-23 · planned test passed, on tags used before · @boris-timofeenko · [#1838](https://github.com/DenisSergeevitch/whales2human/pull/1838) · [Plan](../../experiments/right-handed/plan.md) in [69c71dd](https://github.com/boris-timofeenko/whales2human/commit/69c71dd916c2a29be9fa766a9898f7e209b8648f) · [Output](../../experiments/right-handed/results/)

## Why ask

The head of a sperm whale is the most lopsided among animals its size. The one blowhole sits on the left, and the right nasal passage is given over to sound. On the hunt the whale often lies on its side or back: below 100 m these 25 spent 23% of the time upside down. [Fais and colleagues 2016](https://doi.org/10.1038/srep28562) studied this roll and asked whether the whale does it to see. They used the size of the angle without its sign, so the side was left open. Others have a side. Blue whales roll to the right in two cases of three ([Friedlaender and colleagues 2017](https://doi.org/10.1016/j.cub.2017.10.023)). Bottlenose dolphins off Bimini put the right side down in 99% of their turns to the sand ([Kaplan and colleagues 2019](https://doi.org/10.1098/rsos.190929)). Risso's dolphins, which dive deep for squid as sperm whales do, begin their spinning dives to the right, always ([Visser and colleagues 2021](https://doi.org/10.1098/rsos.202320)). **So a preferred side is nothing new among whales. That the sperm whale has one, and that it is the left, is.**

## The planned test

A roll over is a passage from upright (within 45 degrees) to upside down (more than 135), below 100 m, with the body within 60 degrees of level.

| | Found | By chance | p |
| --- | ---: | ---: | ---: |
| **1. The kind.** Share by one side, each whale the same weight | **62.3%, 16 of 18 whales** | 50% | **.0001** |
| 2. The whale. Spread between tags | 9.5 points | 6.8 | .001 |
| Second program, from the raw axes, 1,538 rolls | 62.0%, 16 of 17 | 50% | .0001 |

**Test 2 passed as well, but we do not read it as "each whale has a side of its own".** The nine pairs of tags worn by the same whale differ by 12 points, any two tags by 10.5. JOCASTA has 40% in 2014 and 67% in 2016. So tags differ, and the whale is not the reason we can show.

## Trying to break it

- **A tag that sits crooked** shifts the zero of the roll. We moved the zero by hand by up to 30 degrees each way: 59 to 63%, 15 to 17 whales. With the zero set by the surface it is 61.5%.
- **Full turns.** A turn of 300 degrees one way passes every angle, so the zero does not matter. 1,175 of them: **66.2% by the left, 15 of 17 whales** (p < .0001).
- **How far over.** Any limit from 90 to 170 degrees gives 59 to 63%.
- **The tag pulls the whale to its side.** The files hold the axes of the tag and of the whale, so one can see how the tag sat. 15 sat on the left flank and 10 on the right. The preference is the same: 62.7% (p = .0001) and 59.8% (p = .03). For a tag on the midline the fit gives 61%.
- **A reaction to the tagging.** It should wear off. First half of the rolls of each tag 64%, 17 of 17 whales, second half 61%, 15 of 17.

## Left, or right?

A sign is easy to confuse, so we worked it out from the raw vectors (`side.py`). `Aw` points up, for it reads nose down in every descent. The magnetic field dips below the horizon by 38 degrees, as it should there. The second axis lies to the right of the nose by the compass of the file, in 24 of 24. With a positive roll this right side is up, so the whale lies on its left. The [handbook of the tag programs](https://animaltags.r-universe.dev/tagtools/doc/manual.html) says the same: right side up is positive. And Visser and colleagues, who used the same kind of tag, state that positive values are rotation to the left.

**This rests on the convention that the heading in the files grows clockwise.** If all files were mirrored, left would be right, and the preference itself would stay.

## A crooked body? No

A boat with a bent keel turns to one side all the time. If whales rolled left for such a reason, they would also turn one way while they swim upright. A [second plan](../../experiments/right-handed/plan-2.md), frozen in [f4d6af5](https://github.com/boris-timofeenko/whales2human/commit/f4d6af5cf49b143b9e176b6b70889b3a3b155334), asked for that in 26 hours of upright swimming below 100 m.

**They do not.** The mean turn is −0.9 degrees a minute (95% from −3.6 to +1.8), to the right in 8 of 18 whales, p = .55. That is less than a full circle in an hour and a half. A second program from the raw axes gives −0.7 (error 1.6). Tags that turn more to one side do not roll over more by one side (rank r = .15, p = .46). Upright whales hold a mean roll of −1 degree. So by the plan it is **not a crooked body.** The side belongs to the act of rolling over.

## What it may mean

- **The hunt has a handedness.** After going over the left side the whale mostly goes on round, 70% of the time, and comes up by the right one. After the right side it does so in 59%. So hunting whales screw through the water, counterclockwise as seen from behind.
- **The lopsided head** is the first thing to think of. A beam that points a little to one side, or a jaw that closes better on one side, would favor one way round. We have no test of that.
- **Risso's dolphins turn the other way,** and their heads are lopsided too. So a lopsided head alone does not say which way.
- It need not be about prey. We have no list of catches for these tags here, and have not looked at what the whale does when it rolls.

**Next decisive test.** Tags from another sea, by the program as it stands. Frozen: more than half of the rolls by the left side in at least 8 of 10 whales. Males of the high north would tell whether it belongs to the kind.

## What to preserve

- The sign of the roll is worth keeping. Averages of its size hide this.
- Full turns are the safest measure of side. They need no zero.

## Limits

- Females and young off one island, spring of 2014 to 2016, some from one family. All dates are spent in this project for other questions, 1 and 10 April 2015 as already scored ones.
- 18 "whales" are 14 names of [S19A](../../SOURCES.md#s19a-retagged-deployment) and 4 tags without a name there. If one of these is a named whale, there are fewer.
- One kind of tag and one way to turn its axes into those of the whale.
- Nothing here is about calls or listeners.

## Credit

Tags and movement: Jacobs and colleagues, [S06](../../SOURCES.md#s06-depth-and-posture). Names: [S19A](../../SOURCES.md#s19a-retagged-deployment). An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
