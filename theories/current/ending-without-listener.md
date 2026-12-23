# T-PRNUM · The 100 ms limit for the end of a call also works in hunting buzzes, off Dominica but not off Norway

**That a call slows down before it ends does not by itself show a signal to listeners.** Sperm whales call to each other in short series of clicks. [W01](../../discoveries/closing.md) found that once a fast call has a gap of 100 ms, at click nine or later, at most two clicks are left. In evenly spaced calls a slightly longer last gap may tell listeners that the end is near, [Weilgart and Whitehead](http://whitelab.biology.dal.ca/hw/Weilgart_Coda_communication_1993.pdf) wrote in 1993. We tried the limit on hunting buzzes, the fast clicks at the end of a chase, which are made for echoes. Off Dominica 91% of its forecasts are right there (95% interval 88% to 94%), against 52% from the number of clicks alone. In the calls, where the limit was found, it is 96% against 62%. And these buzzes slow down in much the same way whether the whale then pauses or clicks on within a second.

**By our frozen plan this is "in between".** The plan had two forms of the limit and a pass mark. The limit of 100 ms passes off Dominica. The main form, a limit that follows the animal's own pace, fails there. Off Norway neither form passes. So we claim nothing beyond Dominica.

**A lead for the next test: long calls may slow down more steadily** than buzzes. We saw it only after the score.

2026-12-23 · planned test, then exploration · @OWNER with Claude Opus 5.6 · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · Parent: [W01](../../discoveries/closing.md) · Closest: [T-1762](rhythm-universals.md) by @boris-timofeenko, which showed with slow hunting clicks that a late last click needs no listener · [Plan](../../experiments/ending-without-listener/plan.md) · [Replay and counts](../../experiments/ending-without-listener/README.md) · [Output](../../experiments/ending-without-listener/results/)

## The test

A buzz is a series of clicks less than 0.2785 s apart. We took those with 60 clicks or more and at least 1 s without a click after them. Buzzes are longer and faster than calls. So each buzz was cut to its last 9 to 25 clicks, once for each of the 115 calls behind W01 and as long as that call. From click nine on, the first long gap is the forecast that at most two clicks are left.

- **Long, in ms:** at least 100 ms, in pieces whose first six gaps have a median of at most 60 ms. W01 itself asks for 30 to 60 ms, but buzzes run at about 18 ms.
- **Long, in units of the pace (the main form):** as many times the opening pace as 100 ms is in that call, 1.7 to 3.3 times.
- **Counting** is the share of the 115 calls that reach the same click and end within two more. It is not W01's comparison with similar calls of the same day.
- **Skill** is 0 for counting and 1 if every forecast is right. To pass, the lower end of its interval had to reach 0.45, half of what the calls reach.

| Right / by counting, skill | 100 ms | Units of the pace (main) |
| --- | ---: | ---: |
| The 115 calls, where the limit was found | 96% / 62%, 0.89 | 96% / 62%, 0.89 |
| **Dominica, 2,836 buzzes of 20 whales** | **91% / 52%, 0.81 (0.75 to 0.87)** | **58% / 37%, 0.34 (0.27 to 0.42)** |
| **Norway, 1,145 buzzes of 27 males** | **66% / 44%, 0.39 (0.26 to 0.52)** | **58% / 36%, 0.33 (0.25 to 0.42)** |
| Azores, 76 buzzes of one whale, no vote | 78% / 49% | 62% / 39% |
| Dominica, pieces of 12 clicks or more * | 88% / 61%, 0.69 (0.60 to 0.77) | 41% / 39%, 0.03 (−0.04 to 0.13) |
| Dominica, 783 buzzes with more clicks within 1 s * | 91% / 51%, 0.81 (0.74 to 0.88) | 53% / 33%, 0.30 (0.25 to 0.36) |
| Dominica, starts of the buzzes read backwards * | 32% / 34%, −0.03 (−0.08 to 0.02) | 21% / 25%, −0.05 (−0.07 to −0.02) |

In the rows of buzzes whales count equally. * Not planned, seen after the score.

- **Short pieces flatter it.** In a piece of 9 to 11 clicks no forecast can be wrong, so one row leaves them out. The calls then have 96% against 64%. *
- **Why the main form fails.** Buzzes are faster than calls, so a limit in units of their pace lies at about 50 to 70 ms. * They pass it with several clicks still to come.
- **Controls.** Cut at a random click in the middle of a buzz, the main form speaks in under 1% of the pieces, at the end in 93%. The last gap is 173% longer than the median of the five before it off Dominica and 117% off Norway. In the median call it is 118%, in slow hunting clicks about 7% (T-1762).
- **Whole buzzes.** * Along uncut Dominica buzzes, 154 clicks at the median, we waited for six fast gaps in a row and then for 100 ms. That gives a forecast in 82% of them, and 87% of these are right.

## The slowdown does not tell a pause from more clicks

The last nine gaps in ms, medians within a date or whale and their geometric mean *

| | | | | | | | | | Last |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 74 calls of 16 clicks or more | 41 | 42 | 44 | 48 | 56 | 69 | 89 | 127 | 188 |
| Buzzes, then a pause | 27 | 28 | 31 | 34 | 40 | 50 | 67 | 96 | 149 |
| Buzzes, then more clicks | 25 | 27 | 30 | 34 | 41 | 53 | 69 | 102 | 161 |

Take two Dominica buzzes of one whale, one before a pause and one before more clicks. * The longer last gap picks out the second in 55% of the pairs (50% to 60%), where a coin gives 50%. Three other measures of the slowdown do no better.

Part of "at most two clicks are left" is plain arithmetic. Near the end each gap is about one and a half times the last. So after 100 ms only two more fit below 278.5 ms, the longest gap a buzz can have by definition.

## A lead: long calls may slow down more steadily

Each of the last four gaps longer than the one before, by chance under 1% *

| | Share of all | Dates or whales equal (95% interval) |
| --- | ---: | ---: |
| Calls of 16 clicks or more, Dominica | 86% of 74 | 85% (75% to 94%), 5 dates |
| Calls of 16 clicks or more, Pacific | 65% of 34 | 76% (52% to 96%), 10 dates |
| Buzzes, Dominica | 40% of 2,836 | 37% (29% to 45%), 20 whales |
| Buzzes, Norway | 34% of 1,145 | 30% (23% to 36%), 22 whales |
| Buzzes, Azores | 71% of 76 | one whale |

People marked the calls and a program the buzzes, and a lost click breaks the steps. The whale off the Azores is as steady as the calls of the Pacific, where five of the ten dates have a single call. 43 of the 74 long calls off Dominica come from one date. And short calls are not steady: 9 of the 41 with 9 to 15 clicks.

**[Next test, frozen](../../experiments/ending-without-listener/next.md):** one program marks the clicks of both, on dates and whales not used here. The lead holds if at least 60% of the long calls are steady and less than half of the buzzes, with their intervals. It fails if the buzzes reach the share of the calls.

## What it does not show

- **That calls carry no signal.** Listeners can use a habit of the body. The plan kept the sentence "W01 is no evidence of punctuation" for a pass of the main form, so we do not write it. W01 stands as a forecast.
- **That calls and buzzes slow down for the same reason.** We found no measurement of why the last gaps of a buzz grow. Whales seem to strike in the last seconds of most buzzes ([Fais and colleagues 2016](https://doi.org/10.1038/srep28562)). After that they may be busy with the catch or already searching again. That is our guess.
- **That nobody listens to a buzz.** Other whales may overhear it.

## How it was checked

The plan was committed before the end of any buzz was measured, but only locally, so nobody else can confirm the time. The scoring program existed by then. It had been run on calls and on made-up buzzes only.

Another agent wrote [its own program](../../experiments/ending-without-listener/check.py) from the text of the plan and of W01. For the calls and the Dominica buzzes it gives the same shares and the same verdict. Others tried to break the drafts and counted again from the text of the page. Most of what has a star answers their doubts. They also took out our first headline, 97% against 29% with W01's own opening, because in buzzes nearly all of those forecasts cannot be wrong. All of these agents were Claude as well.

## Credit and limits

**That buzzes slow down at the end was known.** Fais and colleagues plotted it in 2016 off the US East coast and off Norway (Fig. 4), partly for the same whales. Zaffina and colleagues describe a last phase of falling click rate in the Dominica buzzes. New here is the comparison with W01.

Calls: Sharma, Gero and colleagues, [S01](../../SOURCES.md#s01-dominica-dialogues), and Hersh and colleagues, [S02](../../SOURCES.md#s02-pacific-codas). Buzzes: Zaffina and colleagues, [S744C](../../SOURCES.md#s744c-buzz-counts), Isojunno and Miller, [S243C](../../SOURCES.md#s243c-individual-buzz-clicks) and [S101B](../../SOURCES.md#s101b-buzz-tables), Tønnesen and colleagues, [S744A](../../SOURCES.md#s744a-azores-click-trains). [T-590](tempo-pause.md) and [T-1400](buzz-tempo-transfer.md) use the same buzz tables to forecast pauses from the pace.

Calls and buzzes off Dominica come from the same tag programme and years. The release hides names and dates on purpose, so shared recordings cannot be counted. What was left out, how whales are weighted and other readings of the plan are in the [replay notes](../../experiments/ending-without-listener/README.md#counts-and-readings).
