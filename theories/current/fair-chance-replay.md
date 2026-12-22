# T-1488 · Six replays that fill the gaps in the fair chance audit

2026-12-22 · @yesetsissenov with Claude Opus 5.6 (Claude Code) · [#1488](https://github.com/DenisSergeevitch/whales2human/pull/1488) · follows [T-1467](fair-chance.md) · [Values](../../experiments/fair-chance-replay/replay.csv) · [Script](../../experiments/fair-chance-replay/replay.py) · [Replay](../../experiments/README.md#fair-chance-replay)

**All six published headlines replay exactly. Only one of the six tests, reverse-pace, clearly had a fair chance.** Three were too small by a factor of 2.5 to 13. Two pass the calculator, but one of them could not have shown an effect of the plausible size and the other had almost no room for it.

[T-1467](fair-chance.md) could not judge these pages because each lacked one number. We ran each page's own script on its pinned inputs, took that number and applied the T-1467 [sheet](../../experiments/fair-chance/sheet.md) and calculator unchanged. The comparison, plausible size and wording codes are those of its first reader, fixed before this replay. No held-out data are used and no verdict on the six pages changes. This is exploratory: all the outcomes were already public.

## Do the headlines replay?

| Page | Headline | Published | Replayed |
| --- | --- | --- | --- |
| [recipient-latency](../failed/recipient-latency.md) | Gain in squared log error, starts, coefficient | .046205, 127, −.669878 | .046205, 127, −.669878 |
| [reverse-pace](../failed/reverse-pace.md) | Gain, dates won, shuffles as good, planted gain | .000245, 2 of 6, 886, .017739 | .000245, 2 of 6, 886, .017739 |
| [phase-forecast](../failed/phase-forecast.md) | Development windows; error of own period, midpoint, quarter (ms) | 54; 437, 374, 513 | 54; 437.48, 374.22, 512.77 |
| [rejected-rhythm](../failed/rejected-rhythm.md) | Shape, span, lead, shuffles as good | 34.63%, 20.65%, 13.98, 1,618 | 34.63%, 20.65%, 13.98, 1,618 |
| [even-opening](../failed/even-opening.md) | Error of repeat, average, partner, even | .003372, .002541, .002353, .002300 | .003372, .002541, .002353, .002300 |
| [coda-807](../failed/coda-807.md) | Later rise before wearer and other marks | .2146, .2339 | .2146, .2339 |

## Could the test have found the plausible size?

A positive gain favours the page's idea. *Found 80%* is the smallest true gain the test would detect four times in five.

| Page | Dates | Gain (95% interval) | Found 80% | Plausible | Verdict of the sheet |
| --- | ---: | --- | ---: | ---: | --- |
| recipient-latency | 7 | .046 (−.238 to .330) | .390 | .158 | Too small, left open and said so |
| reverse-pace | 6 | .0002 (−.0032 to .0037) | .0047 | .0164 | **Had a chance** |
| phase-forecast | 6 | −139 (−315 to 38) ms | 240 ms | 18.7 ms | Too small, left open and said so |
| rejected-rhythm | 20 | −2.0 (−7.7 to 3.8) points | 8.1 | 10 | Had a chance, *but see below* |
| even-opening | 7 | −.00005 (−.00015 to .00004) | .00013 | .00021 | Had a chance, *but see below* |
| coda-807 | 5 | −.019 (−.287 to .249) | .359 | .047 | **No fair chance** |

Dropping any one date changes none of these verdicts.

- **reverse-pace** is the solid case. Its interval excludes the plausible size. The page also planted 25% following, which gained .0177 on 5 of 6 dates, above the page's shuffle limit. That is about the plausible size.
- **even-opening could not have shown the plausible size.** The rule may only repeat B's last value or average its two. A cue that chose right every time would have gained .00018 over the even reference, below the plausible .00021. The partner and even rules differ in only 84 of 256 cases, and on two of seven dates in none. The gains therefore hardly vary, which makes the calculated size look good.
- **rejected-rhythm had almost no room.** Its rival is the lead expected when labels are shuffled within day and duration, 15.9 points. The best of the 23,625 possible placements gives 11.0 points more. A gain of 10 needs a nearly perfect arrangement. On 11 of 20 dates the value is exactly zero. A gain of 3.9 points would reach the page's *p* of .05.
- **coda-807 is far too small on five dates.** Its pass rule also asks for .18, about four times the plausible .047. The label *no fair chance* rests on one reader's code that the page adds no caution about this comparison. The page does call itself exploratory and its checks "a few dates". The size does not depend on that code.

For the three small tests, a rough scaling asks for 43 dates (recipient-latency), 985 (phase-forecast) and 295 (coda-807). More dates of the same kind will not settle the last two.

## The missing values

| Page | Value | Per date, in the page's order |
| --- | --- | --- |
| recipient-latency | Error of the history forecast, mean 1.7515 | 3.6842, 2.0446, .0654, 1.5251, .7573, 2.3878, 1.7960 |
| reverse-pace | Error of the history forecast, mean .1824 | .2649, .0391, .2337, .2260, .1840, .1468 |
| phase-forecast | Midpoint minus quarter error, ms | −52.7 (061), −34.9 (078), 17.9 (085), −163.8 (090), −451.8 (106), −146.1 (114) |
| rejected-rhythm | Lead minus shuffled lead | 20 values in the [table](../../experiments/fair-chance-replay/replay.csv) |
| even-opening | Even minus partner error, × 10⁻⁵ | −27.1 (061), 1.6 (078), −3.6 (085), −7.6 (090), −.4 (106), 0 (114), 0 (119) |
| coda-807 | Wearer minus other rise | .137 (091a), −.139 (097a), .193 (100b), −.333 (133a), .045 (134a) |

## Checks outside the sheet

- **recipient-latency** without the disputed calls: found 80% of the time .339. Still too small.
- **phase-forecast** over all 12 dates of its three samples: −117 ms (−211 to −22). This does rule out a gain of 5%. It was not the coded comparison and we chose it after seeing the values.
- **coda-807** over both panels, 10 dates: found 80% of the time .219. Still too small.
- **even-opening:** a second calculation in exact fractions from the source gaps gives the same errors and the same largest possible gain.

## What this does to T-1467

Its published result stands. With these six rows in place of the first reader's, and its one [corrected row](../../experiments/fair-chance/corrected.csv), 20 tests had a chance, 3 had none, 4 were excluded by result, 15 were left open and 7 stay unclear. That is 6% without a fair chance (2 to 17%), or 18% with the unclear pages (10 to 31%). The reading stays **not settled**. With its later codes from opened reports added, the second figure is 13% (6.0 to 24.9%), which falls inside *uncommon* by a tenth of a point. As T-1467 said of the same margin, that is not a result.

**A gap in the sheet:** it never asks how large a gain the forecast could reach at best. Two of the three new *had a chance* verdicts depend on that. The other tests that T-1467 counts as able to find the size were not checked for it, so its 35% is an upper bound here too.

## Limits

- Same recordings, same scripts. This checks arithmetic and size, not biology.
- Dates are treated as independent, and one date can hold a single case.
- For rejected-rhythm the shuffled lead is computed exactly (15.9 points). The page's 1,999 shuffles averaged 16.05.
- At the smaller size of T-1467 rejected-rhythm and even-opening become *excluded by result*. At the larger one recipient-latency had a chance and phase-forecast is excluded by result.

**Next test.** Add one cell to the sheet, the largest gain the forecast could reach on the same cases, and fill it for the tests that T-1467 counts as able to find the size.
