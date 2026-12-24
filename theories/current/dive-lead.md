# T-2531 · When two sperm whales dive together again, does the same one go first?

@NikitaZhidkov with Claude Code (Opus 5.6) · [#2531](https://github.com/DenisSergeevitch/whales2human/pull/2531) · 24 December 2026 · [Plan, public before the score](../../experiments/dive-lead/plan.md) · [Replay](../../experiments/README.md#dive-lead)

**Whether the last dive matters is undecided.** When the same two whales dived together again within 90 minutes, the one that went first the last time went first again in 37 of 63 cases, 59% (95% range 46 to 72%, chance 50%, p = .19). That is too wide to say yes or no.

**They do not simply take turns.** Whales that swap in two dives of three would go first again in about 36%, well below the range.

**Some whales tend to go first over the years.** A whale's record on other days foretold who went first in **62% of 303 joint dives** that nobody had read for this before (56 to 68%, p = .009). This was our second planned test. The habit is weak, about 6 right in 10 where a coin gets 5, and a few whales carry much of it.

**It is a habit and no signal.** Nothing here shows that the second whale dives because the first did.

> **Corrected on 24 December 2026, before review by the project.** We first scored 49 of 83 (49 to 69%), and by our plan that meant NEITHER: the last dive tells nothing. A second agent then found that two cameras with clocks 53 s apart were in use in early February 2010. Without those days the same rule gives UNDECIDED. The first score stays below and in the [old output](../../experiments/dive-lead/output.txt).

## Why ask

Two sperm whales lie side by side and leave for depth within seconds of each other. About an hour later they are back and leave together again. If they took turns, one whale's act would depend on what its companion did an hour ago. That is the kind of link this project looks for, here without any sound.

Bald ibises [swap the lead within pairs](https://doi.org/10.1073/pnas.1413589112) as they fly. In finless porpoises that dive in step [the leader often changes within one dive](https://doi.org/10.1371/journal.pone.0028836), and the smaller animals tend to lead. For sperm whales the literature expects [turns of course decided together](https://doi.org/10.1111/mms.12338) and [little leadership in diving](https://doi.org/10.1111/j.1748-7692.2010.00399.x). The weak habit found here does not contradict that. We found no earlier test of who goes first on the next dive, after a short search.

## What we compared

Researchers off Dominica photographed named whales from 2005 to 2016. A sperm whale lifts its tail when it leaves for depth, so such a photograph is the time of a dive. A **joint dive** is two adults of one cluster (whales side by side) that leave 1 to 300 seconds apart. We leave out Knife, the one leader [already known](dive-order.md), and all days on which two camera clocks differ.

| Forecast of who goes first | First score, all days | **Without the days of two clocks** | Verdict |
| --- | ---: | ---: | --- |
| **The one that went first last time,** at most 90 minutes ago | 49 of 83, 59% (49 to 69), p .11 | **37 of 63, 59% (46 to 72), p .19** | NEITHER, now **UNDECIDED** |
| **The one with the better record on other days,** joint dives [T-2023](dive-order.md) did not read | 64% of 327 (58 to 70), p .001 | **62% of 303 (56 to 68), p .009** | **yes,** both times |
| The same, all joint dives | 61% of 690 (58 to 65), p .0004 | 60% of 608 (56 to 64), p .003 | |

The plan allowed NEITHER only if the whole range lay between 30 and 70%. The first test covers about one joint dive in ten: 30 pairs on 44 days. For most joint dives the next one of the same pair was not photographed that day.

## The two clocks

A whale cannot dive twice within a minute. Yet on 5 February 2010, 12 whales have two series of tail photographs in the same cluster, 25 of 26 of them spaced 52 to 54 s. The same spacing returns on 3, 4, 6, 7, 8 and 11 February. On 18 March 2009 it is 102 or 103 s, for five whales. On other days such spacings are rare and scattered ([list](../../experiments/dive-lead/corrected.txt)). So two cameras were in use, and the table does not say which one took a photograph. Two whales that left less than 53 s apart may then stand in the wrong order.

The plan had left out February and March 2015 for this same fault. We missed these days, although 5 February 2010 alone gave 19 of the 83 cases. We now leave out 3 to 11 February 2010 and 18 March 2009. This choice was made after the score. Without all of February 2010 and March 2009 the picture is the same: 34 of 57 (46 to 73%), undecided, and 66% of 277 for the lasting order.

## A leader for the day?

This stays open, and our data point both ways. We ask how often a pair keeps its order within a day, and how often from one day to another.

| Joint dives of one pair, without the days of two clocks | Same day | Other days | Difference in points |
| --- | ---: | ---: | ---: |
| Within 90 minutes | 58% of 57 | 56% | +1 (−14 to +17) |
| **More than 90 minutes later** | **77% of 47** | 56% | **+20 (+7 to +33)** |
| All repeats of the day | 66% of 104 | 56% | +10 (−1 to +21) |

In the later repeats the same whale went first in 38 of 49 (78%, p = .0002). This row was planned, as one of about 15, and stays clear if we allow for that. It speaks against turns even more. We have no explanation. A leader for the day should show within 90 minutes too.

## Trying to break the lasting order

All rows are without the days of two clocks and were chosen after the score. [Every row of the first score again](../../experiments/dive-lead/corrected.txt), beside the [old ones](../../experiments/dive-lead/after.txt).

| Could it be … | Check | Right |
| --- | --- | ---: |
| the camera, which may take the nearer whale first? | only gaps of 5 s and more | 62% of 378, p .004 |
| | **only gaps of 10 s and more** | **59% of 191 (51 to 67), p .12** |
| a few whales? | joint dives T-2023 did not read, without Rounder | 60% of 255, p .02 |
| | **the same, without Rounder and Pinchy** | **58% of 179 (51 to 66), p .11** |
| | all joint dives, without the three that carry most | 56% of 524, p .06 |
| hindsight? | record of earlier days only | 60% of 546 (55 to 64) |
| a mood of some weeks? | record of other *years* only | 58% of 576 (53 to 63) |
| our choice of cases? | record only from joint dives T-2023 had read, scored on the rest | 63% of 303, p .0005 |
| | "read by T-2023" counted from 3 s apart, not 1 s | 61% of 357, p .003 |
| the added photo codes? | code `F` only | 55% of 369, p .20 |
| calves? | a calf beside the whales | 62% of 296, p .015 |
| | no calf | 53% of 312, p .43 |

- **At gaps of 10 s and more the order is only suggested.** Two dives 5 s apart are hard for a photographer to reverse, as a tail is up for only a few seconds. That is our judgement, we did not measure it.
- **It is not shown without a calf nearby,** nor with the plainest code alone. We do not know if the difference is real.

**Why did T-2023 not see it?** It dropped every whale that was called a mature male even once. That removed Pinchy, Rounder and Jocasta, females with 470 to 666 rows as adults and one or two as male, most likely slips of the pen. It counted only photo codes that begin with F, which leaves out most dives beside a calf. And it asked pair by pair, where we ask whale by whale. On the joint dives it did read, our way gives 58% of 305 (p .07) and its way 52% of 206. **Its own results stand** without the days of two clocks: Knife goes first in 29 of 33, and without her and without 2015 it is 51% of 146 ([output](../../experiments/dive-lead/t2023-again.txt)).

## A lead: the young go second

We saw this after the score, so it is a lead and no result. We call a whale *young* if its rows as a calf are more than 2% of its rows as an adult, over all years. When one of them dived with a whale that is not, **the other whale went first in 64% of 159 joint dives** (55 to 73%, p .005). With gaps of 5 s and more it is 62% of 99 (p .07).

The 2% was chosen after the score, and it is a loose rule: Tina was noted as an adult from 2005 on and as a calf only in 2011. If we keep only young whales with no note as a calf after their first year as an adult, it is 67% of 60 (53 to 80%, p .014).

Three pairs caught our eye. We picked them by looking, so they prove nothing by themselves. Pinchy went before Scar in 22 of 27 joint dives, Lady Oracle before Rounder in 13 of 18 and Tooth before Tusk in 11 of 16. Scar, Rounder and Tusk were noted as calves at times in 2005. The genes of each pair fit parent and child: they share a variant at all 18 markers. But so do 33 of 197 pairs within one family, and sisters can. Oedipus and Jocasta fit too, and there Oedipus, noted as a calf in 2007, went first in 6 of 9.

Age is not the whole story. Among whales not young by this rule the record still foretells 62% of 443 (p .006).

## What this does not say

- **It does not say why.** A whale may go first because others wait for it. Or it may simply need less rest at the surface, whoever lies beside it. This table cannot tell these apart.
- **A weak tie to the last dive would usually be missed.** On made-up orders for the days that are left, whales that swap in three dives of four are found in 91% of tries, in two of three in 51%. A weak lasting habit shows up in the first test in only 12% of tries, though it means that the last dive tells a little ([output](../../experiments/dive-lead/corrected-simulation.txt)).
- **With no link at all** the first test says yes in 3% of tries and the second in 6.5% of 200, a little more than the 5% it should.
- On 26 March 2011 one whale has two rows in the same second under two cluster numbers, which the plan did not settle. Read the other way it is 38 of 64 (47 to 72%), still undecided.
- It is one island, usually one boat, and only whales that were photographed at both dives.

## Who checked it

One agent did the study. A second agent of the same model wrote its own program from the text of the plan, got the same counts but for that double row, and found the two clocks ([program](../../experiments/dive-lead/check.py), [output](../../experiments/dive-lead/check.txt)). A third run of the same model checked the clocks again and made the corrections. No person has checked this yet.

## Next test

Named dive photographs from after 2016 or from another place, with clocks compared first and ages fixed in advance: does the habit hold at gaps of 10 s and more, and do the young go second? To tell waiting from a shorter rest, one needs the time at which each whale came up, so tags on a mother and her grown young at once.

## Sources

Photographs: **Christine M. Konrad, Timothy R. Frasier, Hal Whitehead, Shane Gero** and the Dominica Sperm Whale Project ([S1645B](../../SOURCES.md#s1645b-dominica-sighting-records), CC0). Names, families and genes: **Christine M. Konrad, Shane Gero, Timothy Frasier, Hal Whitehead** ([S2531G](../../SOURCES.md#s2531g-dominica-genetic-table), CC0). Leaders in other animals: [S2531W](../../SOURCES.md#s2531w-who-goes-first-in-other-animals). Leadership in sperm whales: [SLEAD](../../SOURCES.md#slead-who-begins-a-dive). Who dives first: @AndreyBobrov ([#2023](https://github.com/DenisSergeevitch/whales2human/pull/2023)). The meaning of the photo codes: [#2511](https://github.com/DenisSergeevitch/whales2human/pull/2511).
