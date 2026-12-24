# T-2617 · Do sperm whales have a way of calling that belongs to the day?

**Not a strong one, by our planned test.** Sperm whales call in short groups of clicks. If a day had its own style, a group that ends its five-click calls on a longer gap than on its other days would do the same with calls of seven, eight or nine clicks. Over 167 days of the Pacific, the Caribbean and Greece the link between such lengths is **+.03** (p .56). A link of 0 means they have nothing to do with each other, 1 means they always go together.

**Only calls one click apart shift together from day to day** (+.36, p .0001). Two clicks apart it is +.14, three −.01, four or more −.05. So a day does not put one manner on all calls. What moves the neighbours together is open: whales, or clicks that were missed or counted twice.

**A weak style is not ruled out.** After the score we saw that our number leaned on a few loud days and that our plan had promised too much. A fairer way of weighing gives +.13. Much of that comes from one day.

This is about how calls are built. It says nothing about meaning or listeners.

2026-12-24 · @NikitaZhidkov, prepared with Claude Code (Claude Opus 5.6) · [#2617](https://github.com/DenisSergeevitch/whales2human/pull/2617) · [Plan](../../experiments/day-style/plan.md), committed as [7e235bbf0](https://github.com/NikitaZhidkov/whales2human/commit/7e235bbf0208498865d6d367e48f1996c6e5fcc4) and pushed before the score · [output](../../experiments/day-style/result.txt) · [later checks](../../experiments/day-style/checks.txt) · [replay](../../experiments/day-style/README.md)

## Why ask

[T-2603](https://github.com/DenisSergeevitch/whales2human/pull/2603) and [T-1650](../current/count-rhythm.md) found that groups that end fives late end sixes late too. Nobody could say whether this belongs to the group or to the day. A style shared for some hours would be something new. It would also matter for pages that take days of one group as repeats of one thing.

## What was compared

For each call: the last gap divided by the mean of the earlier gaps. This does not depend on speed. For each day and length (number of clicks): the average, against the same group's other days nearby. Then: do two lengths of one day lean the same way? Chance comes from dealing each length out among the days of the group.

We compare only lengths **at least two clicks apart**. If someone counts one click too many, a five becomes a six with the rhythm of that day's fives. That makes a false link between neighbours, and hardly any between five and seven.

| Sea | Days | Runs of days | Calls | Source |
| --- | ---: | ---: | ---: | --- |
| Pacific | 106 | 37 | 12,574 | [S02](../../SOURCES.md#s02-pacific-codas) |
| Caribbean | 42 | 18 | 4,517 | [S28V](../../SOURCES.md#s28v-caribbean-repertoires) |
| Greece | 19 | 9 | 954 | [S782M](../../SOURCES.md#s782m-mediterranean-dialects) |

The Pacific table names clans (families with one dialect), not groups. There a run is dates of one clan and place, each at most two days after the last. Elsewhere it is one named group in one year.

## The planned test

| Rule | Asked | Found | |
| --- | --- | --- | --- |
| All seas | p ≤ .01 | +.030, p .56 | failed |
| Without the day that adds most | p ≤ .05 | −.026, p .62 | failed |
| Without the run that adds most | p ≤ .05 | +.002, p .98 | failed |
| Pacific | p ≤ .20 | −.005, p .93 | failed |
| Caribbean and Greece | p ≤ .20 | +.171, p .064 | passed |

**Verdict by the plan: NO**, because the first rule fails and the link is below +.09. A second program, written from the plan's text, gives the same numbers.

The planned checks of the cause find nothing sure either:

| | Link | p |
| --- | ---: | ---: |
| Without the first and last click of each call (134 days) | +.15 | .064 |
| Change from the first to the second half of the day (193 days) | +.06 | .15 |
| One half of a day with the other half (80 days) | −.05 | .50 |
| Days at most two days apart against later days, difference | +.00 | .97 |

The last row would find a style that lasts for days in only 20% of cases, so it says little.

## What we got wrong in the plan

**The test is weaker than the plan says.** Our made-up worlds gave every clan the same spread between days. In truth some clans vary much and others little. So 13 days of the Palindrome clan carry 51% of the number, and 40 days of the Regular clan 5%. With the real spread the picture is:

| True link in every group | YES | UNDECIDED | NO |
| --- | ---: | ---: | ---: |
| None | 0% | 4% | 96% |
| .3 | 19% | 63% | 18% |
| .4 | 42% | 53% | 5% |
| .5 | 64% | 35% | 1% |

The plan promised 79% YES at .4. A no is still informative about links of .4 and more. It is weak evidence against .3.

**A fairer weighing gives a small link.** Here each clan is measured by its own spread. We chose this after seeing the result.

| Lengths two clicks apart or more | Link | p |
| --- | ---: | ---: |
| All | +.125 | .002 |
| Without one day (Regular clan, Galápagos, 27 April 1989) | +.076 | .051 |
| Without the three days that add most | +.037 | .38 |
| Without the Regular clan | +.078 | .094 |

A true link of about .3 would give +.12 here. Extra clicks heaped on one day in five give p ≤ .05 in up to 17% of worlds without a link, against 5% by right. So this is a lead at most.

**The Regular clan** alone shows +.23 (p .002, or .013 for the best of seven clans). One day makes 68% of it. Without that day it is +.09 (p .20).

## Neighbours move together

| Clicks apart | Link as planned | p | Each clan by its own spread | p |
| --- | ---: | ---: | ---: | ---: |
| **1** | **+.36** | **.0001** | +.39 | .0005 |
| 2 | +.14 | .12 | +.20 | .003 |
| 3 | −.01 | .93 | +.05 | .46 |
| 4 or more | −.05 | .55 | +.10 | .13 |

The link of neighbours is there in all three seas: Pacific +.35, Caribbean +.28, Greece +.58. The plan listed it without a vote. The other rows were cut this way after the score.

**Is it wrong counting?** Not easily, and not excluded.

- If 2.7% or 4.8% of calls have one click too many or too few, the false link is at most +.11 on average. The highest of 60 made-up worlds of each kind is +.29. (2.7% is the share seen between two tags off Dominica, 4.8% its upper limit, [T-1554](../current/missed-click-slope.md).)
- With errors in 20% of calls it is up to +.26 on average, and the highest world reaches +.41.
- We left out every call that could be a shorter call of that day plus one click, 14,823 of 39,188. The link stays at +.29 (p .001).

If it is not counting, the likeliest reading is that a call and its version with one click more are close kin, and a day favors one form of both. We did not test this.

## Speed

The same comparison for the speed of clicking does find a day: +.14 (p .0008), without the strongest day +.09 (p .024), positive in all three seas. The plan listed it without a vote. A recorder or a playback that ran a little fast would do the same, so this is no proof of a mood.

## What a reader should believe

- There is no sign of a strong style of the day that covers calls of all lengths. A weak one is open.
- Calls one click apart are not independent within a day. The link of fives and sixes in T-1650 and T-2603 is between neighbours. It should not be read as one manner for all calls.
- In T-1709 the last gap did go together over many lengths **between clans**. This page says nothing against that. It compares days inside a group.

## Limits

- In the Pacific a run of days may hold more than one group.
- Nobody knows who called. One whale may give most calls of a day.
- The tables do not say who marked which day, and only a few days were recorded by two recorders. So we could not part whales from marking directly.
- 167 days are used. The other days have too few calls of two lengths, or no second day close by.
- The three tables were used by many pages here. No recording is new.
- We saw the numbers of T-2603 and T-1650 before the plan. A rehearsal on dealt-out days printed values of single lengths before the plan was public.
- Both programs were written by agents of the same model. No person has checked this.

## Next decisive test

The neighbours: mark again, by a second person who does not see the first marks, some days on which sixes and sevens (or sevens and eights) shifted together. If the shift stays, it is the whales. For a weak style of the day, take new recordings with named groups followed for days, and measure each clan by its own spread from the start.

## Credit

Pacific codas: Hersh, Gero, Rendell, Cantor, Weilgart and others 2022, [S02](../../SOURCES.md#s02-pacific-codas). Caribbean: Vachon, Hersh, Rendell, Gero and Whitehead 2022, the Dominica Sperm Whale Project and the Watkins database, [S28V](../../SOURCES.md#s28v-caribbean-repertoires), CC BY 4.0. Greece: Hersh, Alexiadou, Brotons, Cerdà, Pirotta, Frantzis and Rendell 2026, [S782M](../../SOURCES.md#s782m-mediterranean-dialects), CC BY-SA 4.0. The measure is @yesetsissenov's, [T-1650](../current/count-rhythm.md).
