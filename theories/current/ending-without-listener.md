# T-PRNUM · Hunting buzzes slow down before they end, too

**A slowdown before the end of a call does not by itself show a sign for a listener.** [W01](../../discoveries/closing.md) forecasts the end of a fast call: after its first gap of 100 ms from click nine on, at most two clicks are left. A longer last gap may tell listeners that a call will soon end, [Weilgart and Whitehead](http://whitelab.biology.dal.ca/hw/Weilgart_Coda_communication_1993.pdf) wrote in 1993. So we laid the same limit over hunting buzzes, the fast clicks at the end of a chase, which are made for echoes. Off Dominica the forecast is right in 91% there (95% interval 88% to 94%), against 52% by counting clicks alone. In the calls it is 96% against 62%. And buzzes slow down in much the same way whether the whale then falls silent or clicks on.

**Our frozen verdict is "in between".** The main form of the plan, in units of the animal's own pace, fails on buzzes: 58% against 37%. Only the limit in milliseconds works. **Off Norway and the Azores the test cannot tell the end of a buzz from its beginning,** so we claim nothing there.

**A lead, seen after the score: long calls slow down more steadily.** Off Dominica each of the last four gaps is longer than the one before in 86% of the calls of 16 clicks or more, and in 40% of the buzzes.

2026-12-23 · planned test, then exploration · @OWNER with Claude Opus 5.6 · [#PRNUM](https://github.com/DenisSergeevitch/whales2human/pull/PRNUM) · Parent: [W01](../../discoveries/closing.md) · Closest: [T-1762](rhythm-universals.md) and [T-1767](late-click.md) by @boris-timofeenko, on slow hunting clicks · [Plan](../../experiments/ending-without-listener/plan.md) · [Replay](../../experiments/ending-without-listener/README.md) · [Output](../../experiments/ending-without-listener/results/)

## The test

A buzz is a series of clicks less than 0.2785 s apart. We took those with 60 clicks or more and, as planned, with at least 1 s of silence after them. Buzzes are longer and faster than calls. So each of the 115 calls behind W01 lent its number of clicks, 9 to 25, and we looked at the last 9 to 25 clicks of every buzz. From click nine on, the first long gap is the forecast. *Long* means 100 ms after a fast opening, when the median of the first six gaps is at most 60 ms. In the main form it means the same limit in units of the opening pace.

| Right / by counting clicks alone | 100 ms | Units of the pace (main) |
| --- | ---: | ---: |
| The 115 calls, where the rule was found | 96% / 62% | 96% / 62% |
| **Dominica, 2,836 buzzes of 20 whales** | **91% / 52%** | **58% / 37%** |
| their starts, read backwards * | 32% / 34% | 21% / 25% |
| 783 buzzes after which the whale clicks on within 1 s * | 91% / 51% | 53% / 33% |

Whales count equally. * Chosen after the score.

- **How the verdict fell.** *Skill* is how far a forecast gets from counting towards certainty. The calls reach 0.89, and the plan asked for half of that, 0.45, at the lower end of the interval. The main form has 0.34 (0.27 to 0.42), the limit in milliseconds 0.81 (0.75 to 0.87). The plan does not say how to average skill over whales. Taken whale by whale, the main form has 0.36 (0.28 to 0.45), with the same verdict.
- **How often it speaks.** In 74 of the 115 calls, 71 of them right, and in 81% of the buzz pieces with a fast opening. In single whales 70% to 99% of its forecasts are right.
- **A piece of 9 to 11 clicks cannot be wrong,** because at click nine at most two are left. With pieces of 12 clicks or more the limit of 100 ms is right in 88% against 61% off Dominica, and in 96% against 64% of the calls. In units of the pace nothing remains: 41% against 39%.
- **Nothing cut.** * Along whole Dominica buzzes from their first click, 154 clicks long at the median, the rule speaks in 82% and is right in 87%. For a click picked at random it would be 2%.
- **Norway and the Azores.** The limit of 100 ms is right in 66% at the end of 1,145 Norwegian buzzes and in 64% at their starts read backwards. For the one whale off the Azores it is 78% and 82%.

## It marks the end of fast clicking, not of the sound

The last nine gaps in ms *

| | | | | | | | | | Last |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 74 calls of 16 clicks or more | 41 | 42 | 44 | 48 | 56 | 69 | 89 | 127 | 188 |
| Buzzes, then silence | 27 | 28 | 31 | 34 | 40 | 50 | 67 | 96 | 149 |
| Buzzes, then more clicks | 25 | 27 | 30 | 34 | 41 | 53 | 69 | 102 | 161 |

We found almost nothing in the slowdown that tells whether the whale will click on. Of two buzzes, four measures pick the right one in 51% to 55%, where a coin gives 50%. Part of "at most two clicks left" is also plain arithmetic. When each gap is about 1.4 times the last, only two more fit between 100 ms and the 0.2785 s that define a buzz.

## Long calls slow down more steadily

Each of the last four gaps longer than the one before, by chance under 1% *

| | All together | Dates or whales equally (95% interval) |
| --- | ---: | ---: |
| Calls of 16 clicks or more, Dominica | 86% of 74 | 85% (76% to 94%), 5 dates |
| Calls of 16 clicks or more, Pacific | 65% of 34 | 76% (52% to 97%), 10 dates |
| Buzzes, Dominica | 40% of 2,836 | 37% (29% to 45%), 20 whales |
| Buzzes, Norway | 34% of 1,145 | 30% (23% to 36%), 22 whales |
| Buzzes, Azores | 71% of 76 | one whale |

This is a lead and not a result. People marked the calls and a program the buzzes, and a lost click breaks the steps. The whale off the Azores is as steady as the calls of the Pacific. 43 of the 74 long calls come from one date, 38 of them steady. And of the 41 calls with 9 to 15 clicks only 9 are steady, while 38 never reach 100 ms from click nine on.

## What it does not show

- **That calls carry no mark.** W01 stands as a forecast. The slowdown alone is just no evidence for a mark. [Universal punctuation](../failed/punctuation.md) was retired before on other grounds.
- **That calls and buzzes slow down for the same reason.** A hunting whale may space its clicks out because its prey gets away and it has to look farther again ([Fais and colleagues 2016](https://www.nature.com/articles/srep28562)).
- **That nobody listens to a buzz.** Other whales may overhear it.

## How it was checked

- The plan was committed before the end of any buzz was measured, but only locally, so nobody else can confirm the time. The program could already score buzzes then. It had been run on calls and on made-up buzzes.
- A second agent wrote [its own program](../../experiments/ending-without-listener/check.py) from the text of the plan alone. It gives the same shares and the same verdict. A third tried to break the first draft and found the backwards starts, the buzzes that go on and the steady calls. Both were Claude as well.
- **One row of the output is no evidence.** With W01's own opening of 30 to 60 ms the rule is right in 97%, against 29% by counting. But buzzes run at about 18 ms, so mostly short pieces inside the slowdown open like that. 90% of these forecasts cannot be wrong, and counting on the same pieces gives 90%.

## What to test next

1. **Frozen, for dates and whales not used here.** Calls of 16 clicks or more that pass steps 1 to 3 of W01, from at least five dates. Buzzes as defined above, from at least five whales with 20 each. Take the share in which each of the last four gaps is longer than the one before, averaged over dates and over whales. The lead holds with at least 60% in calls and less than 50% in buzzes. It fails if buzzes reach the share of the calls. Anything else is undecided.
2. Line up calls and buzzes of the same pace at their first gap of 100 ms. How well does timing alone tell them apart, and after how many clicks?

## Credit and limits

Calls: Sharma, Gero and colleagues, [S01](../../SOURCES.md#s01-dominica-dialogues), and Hersh and colleagues, [S02](../../SOURCES.md#s02-pacific-codas). Buzzes: Zaffina and colleagues off Dominica, [S744C](../../SOURCES.md#s744c-buzz-counts), Isojunno and Miller off Norway, [S243C](../../SOURCES.md#s243c-individual-buzz-clicks) and [S101B](../../SOURCES.md#s101b-buzz-tables), Tønnesen and colleagues off the Azores, [S744A](../../SOURCES.md#s744a-azores-click-trains). **That buzzes slow down at the end was known.** Zaffina and colleagues describe a last phase of falling click rate in these buzzes, Isojunno and Miller unevenly spaced last clicks. New here is the comparison with W01.

- The Dominica release hides names and dates, so we cannot say which whales are in both sets.
- 25 of the 2,836 buzzes hold a gap longer than the definition allows. Without them nothing changes.
- Off Norway only 1,145 of 4,143 fast series had one audited buzz, its end within 0.3 s and 1 s of silence.
