# Plan: after a coda, does a touch between whales begin sooner?

Fixed on 22 December 2026, before anyone in this project had opened a film log. @lemonleks with omp (Claude Opus 5.6). Program: [next_touch.py](next_touch.py). Parent tracks: [T01](../../theories/current/dive-intention.md) and [T-1080](../../theories/current/adult-coda-approach.md).

## Question

While the whales in view are not touching, does a touch begin more often in the 10 seconds after a coda than at similar moments without one? We expect more. The forecast is made at any second, from the codas of the 10 seconds before it.

## Which logs

Films with their own sound, on which touches and codas are noted with start times:

- **Mauritius, 2017 to 2019** ([S147M](../../SOURCES.md#s147m-mauritius)). Two logs of partly the same films exist. One is from [Berkenbaum's thesis of 2021](https://matheo.uliege.be/handle/2268.2/12623): 224 films, 72 days, 464 codas. The other is from Adam and colleagues (2020), for 2017 and 2018: 1,810 behaviours and 1,324 codas. We asked for a log on 22 December ([#26](https://github.com/DenisSergeevitch/whales2human/pull/26#issuecomment-7963319074)). If we get both, the larger one is scored and the other is not.
- **Galápagos, 2023**, drone films of the Dalhousie team. We asked for start times on 22 December. This would be a second, independent test with the same rule.

**Seen beforehand.** Only published totals: the counts above, the number of codas per kind of behaviour, and the thesis table of coda types against the behaviour at the same moment. No times and no order of events. For one recording of 26 March 2019, [T-1133](../../theories/failed/long-partner.md) read the order of its codas. That day is left out of the main score if it can be told apart.

## What is counted

Time runs in whole seconds from the start of the film, rounded down.

- **Touch.** From its start up to its stop, at least one second. A touch that begins while another is under way is not a new one.
- **Used second.** The second is at least 10 s into the film. Sound and picture were clear in it and in the 10 s before. No touch is under way, unless one begins right then. The last touch stopped at least 3 s earlier.
- **After a coda.** A coda started 1 to 10 s earlier, whoever made it.
- **Similar moments.** Seconds of the same film with the same time since the last touch stopped, in four classes: none yet, 3 to 15 s, 16 to 45 s, more than 45 s.
- **Ratio.** In each film and class, T1 and T0 are the used seconds after a coda and the others, and a and b are the touches that begin in them. The ratio is Σ a·T0/(T1+T0) divided by Σ b·T1/(T1+T0), with 0.25 added to each sum.
- **Moved copies.** In each of 999 copies, all codas of a film move by the same 10 to 14 s, forwards or backwards, and wrap round within the film. This keeps busy moments and breaks the exact order. The **result** is the ratio of the log divided by the middle ratio of the copies. p is the share of copies, the log included, with a ratio at least as high.
- **Range.** Filming days are drawn again 2,000 times, and the middle 95% of the results is the range. The day is the unit, because films of one day show the same whales.

All years are scored together, because nothing is tuned on them. Each year is also run alone, for information only.

## Verdict

- **Yes:** the whole range is above 1.2, and p is at most .05.
- **No:** the whole range is below 1.5.
- **Cannot tell:** anything else. Always so with fewer than 30 usable touches on 8 days. A touch is usable if its film and class hold seconds of both kinds.

## Was the approach already under way?

This is the strongest rival. Whales may call while they close in, and the touch follows from the approach. So the program runs a second time, if approaches have start times: the event is then the **start of an approach**, and touches count as unclear picture.

- Yes to touches only: a coda goes before a touch. We do not call it a response.
- Yes to both: a coda goes before a new approach as well.

The thesis found it unclear who approaches whom and left approaches out of its analysis. So the second run can limit the claim and never widens it.

## How often the rule is right

200 made-up logs per case ([output](simulation.txt)):

| | Size of the thesis log | Size of the 2020 log |
| --- | ---: | ---: |
| Says yes although codas do nothing, worst of four situations | 4% | 5% |
| Finds a doubling, if touches begin in 5, 10 or 20% of 10-second windows | 46, 65, 84% | 59, 82, 96% |
| Finds a tripling | 89, 98, 100% | 98, 100, 100% |

The four situations are: nothing links them, busy half minutes that triple both or raise both fivefold, and touches that make codas four times commoner.

**Two faults were found and repaired before any real log was seen.** The first version moved codas by 15 to 40 s and had a lower bar. It said yes in 31 to 100% of made-up logs with busy half minutes. The second called a log without any usable touch a "no". The minimum above and five such logs in the self-test came from that.

Real logs will do worse than the table, because the made-up ones assume that every coda was heard and noted. The thesis could not tell the sounds apart during 30% of the time in which whales interacted. Those stretches belong in `blind.csv`.

## What a holder would send back

Holders can run the program themselves. It prints the films, codas and touches per day, the two sums and the verdict. The day can be any label. It prints no times, names or places.

## Limits and stop rule

- The films do not show who called. A yes would mean that a call near the whales goes before a touch, not that one whale answers another. It shows no cause.
- Divers were in the water, and cameras follow the action.
- Without start times there is no test.
- Each log is scored once. After a no or a "cannot tell" the same films are not cut again.
