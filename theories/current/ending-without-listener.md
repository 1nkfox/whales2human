# T-2436 · A gap of 100 ms also forecasts the end of hunting buzzes off Dominica (main form and Norway did not pass)

**Is the slowdown at the end of a call meant for listeners?** Sperm whales call to each other in short series of clicks. [W01](../../discoveries/closing.md) found that once a fast call has a gap of 100 ms, at click nine or later, usually at most two clicks are left. In 1993 [Weilgart and Whitehead](http://whitelab.biology.dal.ca/hw/Weilgart_Coda_communication_1993.pdf) wrote that a slightly longer last gap in evenly spaced calls may tell listeners that the end is near. If a slowdown is there for listeners, clicks made for echoes should not need one. So we tried the same gap on hunting buzzes, the fast clicks at the end of a chase.

**By the rules we fixed before the test the answer is "in between":** neither "works without a listener" nor "belongs to calls". The main form, a limit that follows the animal's own pace, does not pass, off Dominica or off Norway. The plain limit of 100 ms, planned beside it, passes off Dominica only. There 91% of its forecasts are right (95% interval 88% to 94%), against 52% from the number of clicks alone. In the calls, where the limit was found, it is 96% against 62%.

**So a slowdown before the end does not by itself show a signal to listeners.** The plan kept a stronger sentence, "W01 is no evidence of punctuation", for a pass of the main form. Seen only after the score: these buzzes slow down in much the same way whether the whale then pauses or clicks on within a second. And as a lead, long calls may slow down more steadily than buzzes.

2026-12-23 · planned test, then exploration · @maksim201242 with Claude Opus 5.6 · [#2436](https://github.com/DenisSergeevitch/whales2human/pull/2436) · Parent: [W01](../../discoveries/closing.md) · Closest, both by @boris-timofeenko: [T-1762](rhythm-universals.md), which showed with slow hunting clicks that a late last click needs no listener, and [T-1767](late-click.md), which hears a pause coming from a late click · [Plan](../../experiments/ending-without-listener/plan.md) in [c5a2ccb](https://github.com/maksim201242/whales2human/commit/c5a2ccb80328a8890dcd10b91cef3b442c9d9fa9) · [Replay and notes](../../experiments/ending-without-listener/README.md) · [Output](../../experiments/ending-without-listener/results/)

## The test

A buzz is a series of clicks less than 0.2785 s apart. We took those with 60 clicks or more and at least 1 s without a click after them. Buzzes are longer than calls. So we cut each buzz 115 times, each time to its last 9 to 25 clicks, as many as one of the 115 calls behind W01 has. From click nine on, the first long gap is the forecast that at most two clicks are left. Buzzes are also faster than calls, so *long* has two forms:

- **100 ms or more,** in pieces that open fast. The median of their first six gaps is at most 60 ms.
- **In units of the pace (the main form).** In a call 100 ms is 1.7 to 3.3 times the median of its first six gaps. Each piece gets the multiple of the call it is matched with, times the median of its own first six.

**Counting** is the forecast from the number of clicks alone: of the 115 calls that get as far as this click, the share that ends within two more. **Skill** is 0 for counting and 1 if every forecast is right. To pass, the lower end of its interval had to reach 0.45, half of what the calls reach. A star * marks what was not planned and was seen after the score.

| Right / by counting, skill | 100 ms | Units of the pace (main) |
| --- | ---: | ---: |
| The 115 calls, where the limit was found | 96% / 62%, 0.89 | 96% / 62%, 0.89 |
| **Dominica, 2,836 buzzes of 20 whales** | **91% / 52%, 0.81 (0.75 to 0.87)** | **58% / 37%, 0.34 (0.27 to 0.42)** |
| **Norway, 1,145 buzzes of 27 males** | **66% / 44%, 0.39 (0.26 to 0.52)** | **58% / 36%, 0.33 (0.25 to 0.42)** |
| Dominica, pieces of 12 clicks or more * | 88% / 61%, 0.69 (0.60 to 0.77) | 41% / 39%, 0.03 (−0.04 to 0.13) |
| Dominica, 783 buzzes with more clicks within 1 s * | 91% / 51%, 0.81 (0.74 to 0.88) | 53% / 33%, 0.30 (0.25 to 0.36) |

In the rows of buzzes whales count equally. The limit of 100 ms makes a forecast in 64% of the calls and in 81% of the Dominica pieces that open fast.

- **Short pieces flatter it.** * In a piece of 9 to 11 clicks no forecast can be wrong. One row leaves them out. The calls then have 96% against 64%.
- **The end, or any edge of a buzz?** * We read the starts backwards. Off Dominica the 100 ms limit is then right in 32%, no better than counting. Off Norway it is 64% against 66% at the ends, but 58% against 80% with every forecast counted once. For the one whale off the Azores it is 82% against 78%.
- **Why the main form does not pass.** Its limit lies at 48 to 69 ms in the middle half of the pieces. * In 42% of its forecasts three clicks or more are still to come.
- **Planned controls.** Cut at a random click in the middle of a buzz, the main form speaks in under 1% of the pieces off Dominica and in a few percent off Norway, at the ends in 92% and 80%. The last gap is longer than the median of the five before it, by 173% off Dominica, 117% off Norway and 118% in the median call. The plan's reading, if the rule fails: buzzes slow down in a way of their own.
- **Whole buzzes.** * Along uncut Dominica buzzes, 154 clicks at the median, we waited for a fast stretch of six gaps and then for 100 ms. With whales equal that gives a forecast in 82%, and 87% of these are right.

## The slowdown hardly tells a pause from more clicks

The last nine gaps off Dominica in ms, medians within a date or whale and their geometric mean *

| | | | | | | | | | Last |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 74 calls of 16 clicks or more | 41 | 42 | 44 | 48 | 56 | 69 | 89 | 127 | 188 |
| Buzzes, then a pause | 27 | 28 | 31 | 34 | 40 | 50 | 67 | 96 | 149 |
| Buzzes, then more clicks | 25 | 27 | 30 | 34 | 41 | 53 | 69 | 102 | 161 |

Take two buzzes of one whale, one before a pause and one before more clicks. * The longer last gap picks out the second in 55% of the pairs (50% to 60%), a coin in 50%. So the limit foretells where the clock ends a buzz and not that the whale falls silent. [T03](endings.md) asks the same about calls.

Part of "at most two clicks are left" is plain arithmetic. Over the last two steps each gap is about one and a half times the one before. After 100 ms come about 150 and 225 ms, and the next would be longer than the 278.5 ms a buzz can have by definition.

## A lead: long calls may slow down more steadily

We call an end steady if each of its last four gaps is longer than the one before. Gaps in random order would do this less than once in a hundred. *

| Steady ends | Share of all | Dates or whales equal (95% interval) |
| --- | ---: | ---: |
| Calls of 16 clicks or more, Dominica | 86% of 74 | 85% (75% to 94%), 5 dates |
| Calls of 16 clicks or more, Pacific | 65% of 34 | 76% (52% to 96%), 10 dates |
| Buzzes, Dominica | 40% of 2,836 | 37% (29% to 45%), 20 whales |
| Buzzes, Norway | 34% of 1,145 | 30% (23% to 36%), 22 whales |

Dates count from one call on, whales from five buzzes on, which leaves 22 of the 27 off Norway.

But people marked the calls and a program the buzzes, and a lost click breaks the steps. The one whale off the Azores is steady in 71%, like the calls of the Pacific, where five of the ten dates have a single call. 43 of the 74 long calls off Dominica come from one date. And short calls are not steady: 9 of the 41 with 9 to 15 clicks.

**[Next test](../../experiments/ending-without-listener/next.md), its rules fixed now:** one program marks the clicks of both, in recordings not used here. The lead holds if at least 60% of the long calls are steady and less than half of the buzzes, each with its whole interval. It fails if the buzzes reach the share of the calls.

## What it does not show

- **That calls carry no signal.** Even if the slowdown is only a by-product of how a whale clicks, listeners may use it. W01 stands as a forecast.
- **That calls and buzzes slow down for the same reason.** Whales seem to strike in the last five seconds of most buzzes, and [Fais and colleagues 2016](https://doi.org/10.1038/srep28562) think that they go on buzzing while they handle the prey. Whether that or a return to searching stretches the last gaps is our guess.
- **That nobody listens to a buzz.** Other whales may overhear it.

## How it was checked

The plan was committed before the end of any buzz was measured, but only locally, so nobody else can confirm the time. The scoring program existed by then. It had been run on calls and on made-up buzzes only.

One agent wrote [its own program](../../experiments/ending-without-listener/check.py) from the text of the plan and of W01. For the calls and the Dominica buzzes it gives the same shares and the same verdict. Another counted again from the text of a draft, Norway and the steady ends included, and its shares agree to about a point. Where that text was not enough we completed it. Others tried to break the drafts. All of them were Claude as well.

## Credit and limits

**That buzzes slow down at the end was known.** Fais and colleagues plotted it in 2016 off the US East coast and off Norway, partly for the same whales (Fig. 4, their text does not mention it). Zaffina and colleagues describe a last phase of falling click rate in the Dominica buzzes. New here is the comparison with W01.

Calls: Sharma, Gero and colleagues, [S01](../../SOURCES.md#s01-dominica-dialogues), and Hersh and colleagues, [S02](../../SOURCES.md#s02-pacific-codas). Buzzes: Zaffina and colleagues, [S744C](../../SOURCES.md#s744c-buzz-counts), Isojunno and Miller, [S243C](../../SOURCES.md#s243c-individual-buzz-clicks) and [S101B](../../SOURCES.md#s101b-buzz-tables), Tønnesen and colleagues, [S744A](../../SOURCES.md#s744a-azores-click-trains). [T-590](tempo-pause.md) and [T-1400](buzz-tempo-transfer.md) forecast pauses from the pace in the same buzz tables.

Calls and buzzes off Dominica come from the same tag programme and years. The release hides names and dates on purpose, so shared recordings cannot be counted. What was left out and other readings of the plan are in the [notes](../../experiments/ending-without-listener/README.md#counts-and-readings).
