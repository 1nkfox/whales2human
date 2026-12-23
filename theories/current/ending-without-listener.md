# T-PRNUM · Hunting buzzes slow down before they end, too

**A slowdown before the end is not in itself a sign for a listener.** [W01](../../discoveries/closing.md) forecasts the end of a fast call from its first gap of 100 ms. A longer last gap may tell listeners that a call is ending, [Weilgart and Whitehead](http://whitelab.biology.dal.ca/hw/Weilgart_Coda_communication_1993.pdf) thought in 1993. So we laid the same limit over hunting buzzes, the fast clicks at the end of a chase, which are made for echoes. Off Dominica the forecast is right in 91% there as well. Counting clicks alone gives 52%. And the whale slows down in the same way whether it then falls silent or clicks on.

**Our frozen verdict is "in between".** In the main form of the plan, in units of the animal's own pace, the rule fails on buzzes: 58% against 37%. It works only in milliseconds. **Off Norway and the Azores the test cannot tell the end of a buzz from its beginning,** so we claim nothing there.

**What may still set calls apart is how evenly they slow down.** In 86% of the long calls off Dominica each of the last four gaps is longer than the one before. In buzzes of the same waters it is 40%.

2026-12-23 · planned test, then exploration · @OWNER with Claude Opus 5.6 · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · Parent: [W01](../../discoveries/closing.md) · Closest: [T-1762](rhythm-universals.md) and [T-1767](late-click.md) by @boris-timofeenko, on slow hunting clicks · [Plan](../../experiments/ending-without-listener/plan.md), committed before the end of any buzz was measured (locally, so nobody else can confirm the time) · [Replay](../../experiments/ending-without-listener/README.md) · [Output](../../experiments/ending-without-listener/results/)

## The test

A buzz is a series of clicks less than 0.2785 s apart. We took those with 60 clicks or more and, as planned, with at least 1 s of silence after them. Buzzes are longer and faster than calls. So each of the 115 calls behind W01 lent its number of clicks, 9 to 25, and we looked at the last 9 to 25 clicks of every buzz. From click nine on, the first long gap is the forecast: at most two clicks are left. *Long* means 100 ms after a fast opening, or the same limit in units of the buzz's own pace.

| Right / by counting clicks alone | 100 ms | Units of the pace (main) |
| --- | ---: | ---: |
| The 115 calls, where the rule was found | 96% / 62% | 96% / 62% |
| **Dominica, 2,836 buzzes of 20 whales** | **91% / 52%** | **58% / 37%** |
| their starts, read backwards * | 32% / 34% | 21% / 25% |
| 783 buzzes after which the whale clicks on within 1 s * | 91% / 51% | 53% / 33% |
| Norway, 1,145 buzzes of 27 males | 66% / 44% | 58% / 36% |
| their starts, read backwards * | 64% / 45% | 60% / 40% |
| Azores, 76 buzzes of one whale | 78% / 49% | 62% / 39% |
| their starts, read backwards * | 82% / 51% | 83% / 48% |

Whales count equally. * Chosen after the score.

- **A piece of 9 to 11 clicks cannot be wrong,** because at click nine at most two are left. With pieces of 12 clicks or more the 100 ms limit is right in 88% against 61% off Dominica, and in 96% against 64% of the calls. In units of the pace nothing remains: 41% against 39%.
- **Nothing cut.** We also ran along whole Dominica buzzes from their first click, 154 clicks long at the median, without using the end. The first gap of 100 ms after a fast stretch comes at most two clicks before the end in 87%. A click picked at random does so in 2%. *After the score.*

## It is the end of fast clicking, not of the sound

The last nine gaps in ms, *after the score*:

| | | | | | | | | | Last |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 74 calls of 16 clicks or more | 41 | 42 | 44 | 48 | 56 | 69 | 89 | 127 | 188 |
| Buzzes, then silence | 27 | 28 | 31 | 34 | 40 | 50 | 67 | 96 | 149 |
| Buzzes, then more clicks | 25 | 27 | 30 | 34 | 41 | 53 | 69 | 102 | 161 |

Nothing in this slowdown says "I am done". Part of "at most two clicks left" is also plain arithmetic. When each gap is about 1.4 times the last, only two more fit between 100 ms and the 0.2785 s that define a buzz.

## Calls slow down more evenly

Share in which each of the last four gaps is longer than the one before. In random order it would be under 1%. *After the score, found by a reviewer.*

| Calls of 16 clicks or more | | Buzzes | |
| --- | ---: | --- | ---: |
| Dominica | 86% of 74 | Dominica | 40% of 2,836 |
| Pacific | 65% of 34 | Norway | 34% of 1,145 |
| | | Azores, one whale | 71% of 76 |

Each gap of the Dominica calls would need a random error of 15 to 20% to become as uneven as the buzzes there. Clicks are timed far better than that. But people marked the calls and a program the buzzes, a lost click breaks the steps, and the one whale off the Azores is as even as the calls of the Pacific. So this is a lead and not a result.

## What it does not show

- **That calls carry no mark.** W01 stands as a forecast. The slowdown alone is just no evidence for a mark. [Universal punctuation](../failed/punctuation.md) was retired before on other grounds.
- **That calls and buzzes slow down for the same reason.** A hunting whale may space its clicks out because its prey gets away and it has to look farther again ([Fais and colleagues 2016](https://www.nature.com/articles/srep28562)). A call has no such reason.
- **That nobody listens to a buzz.** Other whales may overhear it.

## Corrected before it was sent

The first draft led with 97% against 29%, from W01's own opening of 30 to 60 ms, a row the plan reports without a vote. **That comparison was wrong.** Buzzes run at about 25 ms, so only short pieces have such an opening. 90% of those forecasts cannot be wrong, and counting on the same pieces gives 90%. An agent that knew only the plan found this in its [own program](../../experiments/ending-without-listener/check.py), which gives the frozen numbers and the same verdict. A second one tried to break the draft. It ran the starts backwards, scored the buzzes that go on, and took away our claims about Norway and about "the same brake". Both were Claude as well.

## What to test next

1. **Frozen, for dates and whales not used here:** in calls of 16 clicks or more each of the last four gaps is longer than the one before in at least 60%, in buzzes of 60 clicks or more in less than half.
2. Take calls and buzzes at the same pace and line them up at the first gap of 100 ms. If nothing in the clicks tells them apart, no listener can tell them apart either.

## Credit and limits

Calls: Sharma, Gero and colleagues, [S01](../../SOURCES.md#s01-dominica-dialogues), and Hersh and colleagues, [S02](../../SOURCES.md#s02-pacific-codas). Buzzes: Zaffina and colleagues off Dominica, [S744C](../../SOURCES.md#s744c-buzz-counts), Isojunno and Miller off Norway, [S243C](../../SOURCES.md#s243c-individual-buzz-clicks) and [S101B](../../SOURCES.md#s101b-buzz-tables), Tønnesen and colleagues off the Azores, [S744A](../../SOURCES.md#s744a-azores-click-trains). **That buzzes slow down at the end was known.** Zaffina and colleagues describe a last phase of falling click rate in these buzzes, Isojunno and Miller unevenly spaced last clicks. New here is the comparison with W01.

- The Dominica release hides names and dates, so we cannot say which whales are in both sets.
- 25 of the 2,836 buzzes hold a gap longer than the definition allows. Without them nothing changes.
- Norway: only 28% of the fast series had one audited buzz, an audited end within 0.3 s and 1 s of silence.
