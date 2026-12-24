# T-2603 · Calls of five and six clicks share a rhythm outside the Pacific too, but mainly on the same day

**The Pacific result held elsewhere, at about the same size.** Sperm whales call in short groups of clicks. In the Pacific, whales that ended their five-click calls on a longer gap than others of their clan ended their six-click calls on a longer gap too ([T-1650](count-rhythm.md), link +.62). In 30 groups of whales from the Caribbean and Greece the link is **+.53** (95% +.20 to +.75, p .003). The rule was public before the score. We expected about +.55 if the Pacific result were general and 0 if it were luck.

**But it looks like a matter of the day, not of the family.** This we saw only after the score. Fives and sixes of a group from the *same* dates go together (+.41). Fives and sixes of the same group from *other* dates hardly do (+.06). What makes a day special is open: which whales called, how they called that day, or how that recording was marked.

This is about how calls are built. It says nothing about meaning or about listeners.

2026-12-24 · @NikitaZhidkov, prepared with Claude Code (Claude Opus 5.6) · [#2603](https://github.com/DenisSergeevitch/whales2human/pull/2603) · [Plan](../../experiments/five-six-elsewhere/plan.md), committed as [e252d79c2](https://github.com/NikitaZhidkov/whales2human/commit/e252d79c2f105818c22aad33c8bbd56e8aa535d5) and pushed before the score · [output](../../experiments/five-six-elsewhere/result.txt) · [later checks](../../experiments/five-six-elsewhere/checks.txt) · [replay](../../experiments/five-six-elsewhere/README.md)

## What was compared

For each call we take the last gap and divide it by the mean of the earlier gaps. This does not depend on how fast the call is. We average it over the fives and over the sixes of a group, take off the mean of its clan (whale families with one dialect), and see whether the two go together. Chance comes from dealing the sixes out to other groups of the clan.

| Sea | Groups | Fives | Sixes | Source |
| --- | ---: | ---: | ---: | --- |
| Caribbean, clan EC1 | 11 | 5,649 | 610 | [S28V](../../SOURCES.md#s28v-caribbean-repertoires) |
| Caribbean, clan EC2 | 12 | 2,640 | 322 | S28V |
| Greece | 7 | 355 | 195 | [S782M](../../SOURCES.md#s782m-mediterranean-dialects) |

A group needs 10 fives and 10 sixes. One group is one point, however often it was met. No recording is shared with T-1650.

## The planned test

| Rule | Asked | Found | |
| --- | --- | --- | --- |
| 1. Link | positive, p ≤ .05 | +.530, p .0028 | passed |
| 2. Same marking period: deals inside clan and period (to 2018, from 2019) | positive, p ≤ .10 | +.530, p .0074 | passed |
| 3. Without any one group | at least half stays | at least +.456 | passed |
| 4. More than extra clicks make | above +.439 | +.530 | passed |

**Verdict by the plan: HELD.** In made-up worlds without a link the whole rule says so in 1.0% of cases, and in 5.3% when 2.7% of calls carry an extra click. It finds a link of the Pacific size in 78.5%.

Rule 4 matters here. If a click is added to a five by mistake, it becomes a six with the rhythm of the fives. Fives outnumber sixes about eight to one, so such errors could make a link of about +.2 by themselves.

## Shown without a vote

| | Groups or dates | Link | p |
| --- | ---: | ---: | ---: |
| EC1 | 11 | +.56 | .068 |
| EC2 | 12 | +.63 | .039 |
| Greece | 7 | +.42 | .34 |
| The nine groups never used in T-1709 | 9 | +.86 | .059 |
| The other 21 | 21 | +.46 | .040 |
| Dates joined as in T-1650 | 39 | +.54 | .002 |
| Without 119 sixes that could be an own five plus a click | 29 | +.50 | .005 |
| Four against five clicks | 22 | +.38 | .13 |
| Six against seven | 22 | +.35 | .18 |
| Five against seven | 25 | +.39 | .054 |

All point the same way. No single sea or clan settles it, and other pairs of lengths are not shown on their own.

## Attempts to break it, all chosen after the score

**The day or the family?** We split the dates of each group at random into two halves, 1,000 times, and kept groups with five calls of each length in each half (16.7 groups on average).

| Compared | Link |
| --- | ---: |
| Fives and sixes of the same dates | **+.41** |
| Fives and sixes of other dates of the same group | **+.06** |
| Fives with fives of other dates | +.31 |
| Sixes with sixes of other dates | −.18 |

The same dates are ahead by +.03 to +.61 when groups are redrawn, so zero is just outside and the size is loose. With three calls as the bar it is +.38 against +.17.

Day by day inside one group the link is there as well: **+.61** on 52 dates of 18 groups (p .002), and +.50 on 76 dates of 22 groups with the lower bar. On days when a family's fives end late, so do its sixes. With ten calls of each length a day only 14 dates are left, too few to tell (+.44, p .30).

This fits with why [T-1709](accent.md) found almost nothing for the last gap in Dominica units and Greek families (+.11 and +.04). It compared halves *without* a shared date. In the Pacific the question of dates stayed open: T-1650 had +.40 for the same dates and +.37 for others, in 23 encounters.

**Other attacks.**

| Attack | Result | Reading |
| --- | --- | --- |
| A second program written from the plan's text | +.530, p .002; by days +.614 | Reproduced |
| Ranks, medians | +.56, +.63 | Holds |
| Bar of 5, 15 or 20 calls | +.61, +.60, +.52 | Holds |
| Extra clicks in 5%, 10% or 20% of calls | reach +.53 in 2 to 3% of worlds | Unlikely to be all of it |
| Without the 3 groups that carry most | +.31, p .11 | **Rests on few.** Taking out the strongest always weakens a link |
| Without the 5 that carry most | +.11, p .60 | The same |
| Only calls whose earlier gaps are nearly even | +.41, p .16, 14 groups; wider limit +.19, p .48, 21 groups | **Not shown**, as in T-1650 |
| First gap instead of last | +.46, p .002 | The whole outline is shared |
| Speed | +.67, p .0004 | Speed is shared even more, as known |

## What a reader should believe

- Fives and sixes recorded from the same whales on the same days share a rhythm beyond their clan. That is now seen in the Pacific and the Caribbean. Seven Greek families lean the same way and are too few to settle it alone.
- It is not shown to be the mark of a family. Do not use it to tell families apart.
- A study that treats the number of clicks and the rhythm as two separate signals should hold the *day* fixed.

## Limits

- Nobody knows who made most calls. One talkative whale a day would give this picture, and so would a mood or a topic of the day.
- One person may have marked a whole day. A habit in placing the last click on that day would shift fives and sixes together. The tables do not say who marked what.
- Up to 21 of the 30 groups were part of T-1709, and its weak numbers were known to us before the plan. If anything they spoke against this outcome.
- Clans were named from whole repertoires, fives and sixes included.
- One dry run printed dealt-out group means before the plan was committed. The rules were already fixed.
- Ten sixes are few. About a third of the variance between groups in sixes is noise.
- The plan says fives outnumber sixes about nine to one. It is 7.7 to one. The simulations used the real counts.
- We left out 4,070 Caribbean rows: unknown groups, mixed labels and the one unit of clan EC3. In Greece 3,033 rows are Balearic, unnamed or of the other dialect. 485 second copies were dropped.

## Next decisive test

Days on which two or more *named* whales each made fives and sixes. If each whale keeps its own lean across days, the link is a personal style and the day only picks the caller. If all whales of a day lean together, it is the day. The Dominica catalogue has nine such whale-days with five calls of each length, from six whales. That is too few. Marking some days again by a second person would test the other rival.

## Credit

Caribbean codas: Vachon, Hersh, Rendell, Gero and Whitehead 2022, the Dominica Sperm Whale Project and the Watkins database, [S28V](../../SOURCES.md#s28v-caribbean-repertoires), CC BY 4.0. Greek codas: Hersh, Alexiadou, Brotons, Cerdà, Pirotta, Frantzis and Rendell 2026, [S782M](../../SOURCES.md#s782m-mediterranean-dialects), CC BY-SA 4.0. The question and the measure are @yesetsissenov's, [T-1650](count-rhythm.md). The group means in the output derive from these tables and are shared under the same terms.
