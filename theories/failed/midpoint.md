# T-91 · Does another voice mark the halfway point?

**Moving the next click toward equal spacing increased the average miss
from 20.81 to 24.71 ms.** Retire this timing rule for the marked continuations
we could score. The result leaves open what the animals heard.

[PR #91](https://github.com/DenisSergeevitch/whales2human/pull/91) ·
@abarsegov with OpenAI Codex · [Plan before scoring](../../experiments/midpoint-plan.md) ·
[Replay](../../experiments/README.md#midpoint-forecast) ·
[Sharma et al., Project CETI and the Dominica Sperm Whale Project](../../SOURCES.md#s01-dominica-dialogues)

## The unfinished gap

Suppose B has been clicking every 200 ms. A clicks 120 ms after B's last
click. At 150 ms, B still hasn't clicked again in the annotation. If B
waits until 240 ms, A will have fallen exactly halfway between B's two
clicks. Starting from a 200 ms forecast, our rule moves a quarter of the
way toward 240 ms and predicts **210 ms**.

[W03](../../discoveries/paired-starts.md) asks what could have arrived before
a call began. Here B is already calling. We test a small timing adjustment
during a gap, distinct from a [subsequent rhythm break](https://github.com/DenisSergeevitch/whales2human/pull/11),
[avoiding a projected collision](https://github.com/DenisSergeevitch/whales2human/pull/22)
or [alternating whole calls](https://github.com/DenisSergeevitch/whales2human/pull/69).

The rival explanation is ordinary pacing at this point in B's call.
At three quarters of the previous gap, take the first qualifying opportunity
per B call with one other-role mark in the middle half of the projected gap.
Predict B's next mark in that call, up to 500 ms from B's last click.
The baseline uses the median of up to 15 examples on **other dates** at
the same click number, matched on recent gaps and local calling activity.
Both forecasts know B hasn't yet returned at the cutoff. Only the adjustment
uses A's exact position. This is conditional on the published annotations.

## What happened

These are seven previously studied S01 development dates. We excluded all
six spent dates. Each row gives mean absolute error in milliseconds. Average
the dates equally because marks from one recording can be strongly related.

| Date | Opportunities | No next mark | Too few matches¹ | Scored | History | Midpoint | Repeat last gap |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 4 | 1 | 0 | 3 | 31.23 | 34.84 | 13.37 |
| 2014-04-24 | 6 | 5 | 0 | 1 | 26.00 | 43.95 | 39.04 |
| 2014-04-29 | 2 | 0 | 0 | 2 | 22.01 | 22.99 | 6.15 |
| 2015-03-02 | 108 | 19 | 4 | 85 | 20.06 | 23.96 | 21.73 |
| 2015-03-19 | 12 | 1 | 0 | 11 | 18.88 | 20.64 | 17.48 |
| 2015-03-26 | 55 | 21 | 0 | 34 | 18.73 | 23.09 | 15.08 |
| 2015-03-31 | 5 | 1 | 0 | 4 | 8.77 | 3.52 | 7.91 |
| **Total / date mean** | **192** | **48** | **4** | **140** | **20.81** | **24.71** | **17.25** |

¹ Among calls with a next mark. Two more lacked both a next mark and five
matches. For example, B row 3212 ends at click four in the table. Its
continuation is unknown. Row 42 has a next mark but too few matches at click 16.

The adjustment helped 62 times, tied 3 and hurt 75 across 33 recording
groups. Only March 31 improved. Omitting March 2, which supplied 85 cases,
left a 3.90 ms loss. Dropping each date in turn gave losses of 1.56–5.43 ms.
Of 128 whole-date sign flips, 119 reached or exceeded the observed gain of
−3.90 ms. This is a descriptive check for improvement. One date supplied
just one score, and animals may recur across dates.

### Two checks by hand

Use the header as row 1 in [S01](../../SOURCES.md#s01-dominica-dialogues).
Both cases occur at B's second click on March 2.

- **B 1262, A 1263.** A's second click came 271.990 ms after B's.
  B's next gap was 365.275 ms. Moving from 378.475 toward twice the lag
  gave 419.851 ms. The miss grew from 13.20 to 54.58 ms.
- **B 570, A 571.** A's second click came 102.023 ms after B's.
  B's next gap was 330.833 ms. Moving from 369.633 to 328.236 ms
  cut the miss from 38.80 to 2.60 ms.

## Attempts to disprove the result

Reversing the adjustment missed by 23.31 ms, also worse than history.
On the 128 cases with another case in the same recording, true timing
beat rotating the other voice's relative position by one case (22.96 vs
25.23 ms). History alone still did slightly better at 22.85 ms. Rotation
preserves the local distribution of positions but can pair unlike rhythms.

| Planned restriction | Scored | Dates | History (ms) | Midpoint (ms) |
| --- | ---: | ---: | ---: | ---: |
| Only one tag that day | 119 | 2 | 19.39 | 23.53 |
| A arrived ≥50 ms before cutoff | 73 | 6 | 19.52 | 24.30 |
| Remove possible echoes | 138 | 7 | 20.84 | 24.67 |

[Two later checks](../../experiments/midpoint-checks.md) used the same data.
Moving a quarter step from simple repetition also hurt (23.61 vs 17.25 ms).
Missing marks limit the claim. If all 46 unobserved but forecastable cases
had continued within the window, their errors could favor either forecast
by at most the distance between predictions. Including all 46 at those
extremes gives a date-mean gain from **−4.58 to +1.71 ms**. Even the sign
could change. These bounds apply only to that hypothetical set of 186.

## What the recorder can establish

The [original team](https://doi.org/10.1038/s41467-024-47221-8) used
acoustic features including arrival angle, channel delay and pulse spacing.
We used their local labels, role 1 as putative B and a different role as A,
without matching on synchrony. [Disputed credits](https://github.com/DenisSergeevitch/whales2human/pull/21)
and [possible misassignments](https://github.com/DenisSergeevitch/whales2human/pull/71)
limit identity claims. We kept one tag per day and vetoed cross-tag matches
before fitting. Both the tag choice and the credit screen use complete
annotations, so eligibility is retrospective. The forecasts use only
the history up to the cutoff and training dates. The echo screen removes
two cases, including rows 784/783,
where two consecutive gaps match within 2 ms. Real voices can also match.
Neither screen verifies direct paths.

The cutoff uses recorder time. Rounding fields to microseconds makes the
calculation repeatable. It does not establish that timing accuracy or tell
us when B heard A. B may already have prepared the next click. Missing
annotations cannot establish silence. A decisive next test needs new,
synchronized recordings with independently localized callers, direct-path
arrival bounds and continuous annotation through the next click. Keep
the current failure visible when testing a new rule.
