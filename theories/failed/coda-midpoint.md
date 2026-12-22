# Can another voice predict where the third click falls?

**The returning voice's own two calls gave the better forecast.** On
147 starts the mean error was 2.593 percentage points using that
history and 2.994 when we gave the other voice a quarter of the weight.
Even the best constant pull toward the other voice, chosen with all the
answers in hand, missed the required gain. Retire this rule.

T-1704 · [#1704](https://github.com/DenisSergeevitch/whales2human/pull/1704)
· @Dmitlaw with OpenAI Codex · 22 December 2026 · exploratory
· [Shared rhythm](../current/shared-rhythm.md) · [Frozen plan](https://github.com/Dmitlaw/whales2human/blob/065fed9eed6c595ea6ba60a75ffd6c30cc4a57b6/experiments/coda-midpoint/plan.md)
· [Input notes](../../experiments/coda-midpoint/plan.md) · [Commands](../../experiments/README.md#where-click-three-falls)

## Remove overall speed

Imagine a series of five clicks spanning a second. If the third comes
600 ms after the first, it falls 60% of the way through. Playing every
gap twice as fast leaves that 60% unchanged. Earlier tests had asked
about [the first interval](pace-bracket.md), [duration](rubato-pull.md)
and [which type comes next](wearer-heard-type.md). Here the target is
the share up to click three, even in a series that continues past five.

At the first mark of a returning focal series X, take the previous two
focal series Q and P within 30 seconds. Both must have reached five.
The last other-role series A that started between P and X must have
reached five at least 100 ms before X on the same recorder. Predict X's
share by repeating P, moving a quarter of the way from P to Q, or moving
a quarter of the way from P to A. This holds the weight on P fixed in
the last two forecasts. The rival is a return to the focal voice's
local rhythm. The forecast assumes the role at onset and is scored only
if X reaches five within two seconds.

On 16 April 2014, [S19A](../../SOURCES.md#s19a-retagged-deployment)
lines 3319, 3324, 3325 and 3326 (header = 1) illustrate opposite bets.
From 55.18%, the older call pointed up to **56.70%** and the other
voice down to **51.82%**. The result was **57.08%**. On 2 March 2015,
lines 1158–1161 favored A. The error
with A was 0.129 points against 0.401 repeating P and 3.714 using Q.

## Error by date

Lower is better. Average absolute errors within a date, then dates
within a group and nonempty groups equally. After the primary dates,
7/10 April 2015, 12/13 May 2016 and 20/23 May 2018 each form one
group. These are conservative time blocks. Social units can recur.
The [plan](../../experiments/coda-midpoint/plan.md) lists every selected
tag and worksheet. No training or tuning across dates.

| Date or panel | Issued | Scored | Repeat P | Toward Q | Toward A |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 9 | 7 | 2.702 | 1.915 | 2.742 |
| 2014-04-24 | 11 | 11 | 2.881 | 2.840 | 2.752 |
| 2014-04-29 | 0 | 0 | — | — | — |
| 2015-03-02 | 66 | 51 | 3.985 | 3.761 | 3.791 |
| 2015-03-19 | 22 | 13 | 3.762 | 3.000 | 3.470 |
| 2015-03-26 | 66 | 46 | 1.401 | 1.411 | 2.125 |
| 2015-03-31 | 26 | 19 | 2.734 | 2.629 | 3.083 |
| **Primary, six groups scored** | **200** | **147** | **2.911** | **2.593** | **2.994** |
| 2015-04-07 | 4 | 2 | 2.413 | 0.948 | 2.360 |
| 2015-04-10 | 8 | 1 | 1.398 | 1.183 | 1.042 |
| 2016-04-12 | 1 | 1 | 2.244 | 2.598 | 2.491 |
| 2016-04-24 | 0 | 0 | — | — | — |
| 2016-05-12 | 1 | 1 | 1.521 | 1.501 | 2.186 |
| 2016-05-13 | 5 | 3 | 1.071 | 1.134 | 3.026 |
| **Later, three groups scored** | **19** | **8** | **1.815** | **1.660** | **2.266** |
| 2018-05-20 | 18 | 16 | 2.768 | 2.755 | 3.581 |
| 2018-05-23 | 12 | 12 | 3.400 | 3.447 | 4.205 |
| **May, one group** | **30** | **28** | **3.084** | **3.101** | **3.893** |

A won 65 and lost 82 times against repetition, won 52 and lost 95
against Q. On later dates it won 3 and lost 5 against each. In May
the counts were 12/16 and 14/14 wins/losses. No ties. Starts reuse
history. The three panels involved 433, 28 and 90 distinct series in
32, six and seven scored records respectively.

The plan required at least 30 starts in total on at least four dates.
We had 147 on six. **Savings had to reach +0.25 points against both rivals.** Against
Q they were −0.401, ranging from −0.499 to −0.316 when dropping one
date. Removing the largest date, 2 March, gave −0.475. Against repeat
they were −0.083, range −0.158 to +0.046. Only omitting 26 March
flipped the sign. Later coverage missed the ten-start minimum. May
provides different recordings but only one group. Neither can confirm
a biological effect.

**Could a smaller pull work?** For each case the error at weight w is
the absolute value of P + w(A − P) − X. Between consecutive weights
where a forecast hits its target, mean error is linear. So checking
those weights and 0 and 1 bounds the whole interval. The best common
weight was 0.11567, with error 2.812, saving only 0.099 over repetition
and still losing to 2.593. On later dates and in May the minimum was
at zero. This bound applies to a single fixed weight on these cases.

## Why the real ordering looked promising

In 1,999 shifts of A within runs, mean primary error was 3.088.
Only 83 shifts matched or beat the true ordering (tail .042, 133 of
147 positions movable). The two later tails were 1.000 and .9835,
with 4 and 26 movable. Beating displaced calls can coexist with
predicting worse than the focal history. P was already nearer A than
Q was in 81 of 147 cases, though P sometimes overlapped A.

[Post hoc check](../../experiments/coda-midpoint/shift-check.md).
Average over every possible offset in each run. Positive savings favor
the true order. For the last two rows rebuild the shifts on the same
73 starts where both earlier focal series reached five before A began.

| Target and starting value | True error | Shift mean | Savings | Drop one date |
| --- | ---: | ---: | ---: | ---: |
| X from P, all 147 | 2.994 | 3.087 | +0.094 | +0.037 to +0.147 |
| X from P, 73 | 3.261 | 3.246 | −0.015 | −0.038 to +0.017 |
| **Already completed five marks of P from Q**, 73 | 2.480 | 2.519 | +0.040 | +0.011 to +0.073 |

On this recorder the last row gives A credit for predicting something
that had already happened. Shared local rhythm or A following B could
produce such a result. The restricted sample also changes the shifts
available. This check cannot decide which explanation is right.

## What was left out

| In processing order | Primary | Later | May |
| --- | ---: | ---: | ---: |
| Selected series / known marks | 2,462 / 13,930 | 364 / 1,905 | 311 / 1,774 |
| Focal starts | 955 | 142 | 189 |
| Too little focal history | 199 | 57 | 36 |
| Earlier five unavailable | 23 | 9 | 30 |
| No intervening other start | 288 | 29 | 57 |
| Other five too short or late | 243 | 28 | 36 |
| Tied starts | 2 | 0 | 0 |
| Issued, A above / below P | 106 / 94 | 9 / 10 | 9 / 21 |
| No fifth by two seconds, above / below | 2 / 1 | 0 / 0 | 0 / 0 |
| Incomplete series | 2 / 0 | 0 / 0 | 0 / 0 |
| Disputed focal credit | 0 / 1 | 0 / 0 | 0 / 0 |
| Competing mark within 2 ms | 23 / 24 | 7 / 4 | 1 / 1 |
| Scored | 79 / 68 | 2 / 6 | 8 / 20 |

The first input check found 14 incomplete S19A rows. Rounding to the
planned microsecond grid truncated five more. The first run stopped on
this mismatch. [Both amendments](../../experiments/coda-midpoint/plan.md#2026-12-22-input-stop-before-forming-any-cases)
preceded inspection of scores. We kept each start and stopped at its
first unusable gap. After forecasting we screened all four series,
including the target. For example, the quartet ending on S19A line
2229 would favor A, but has a disputed focal credit. These exclusions
can select on the answer. Keeping all 197 observable primary outcomes
gives 3.049 with A against 2.676 with Q. Dropping whole runs containing
incomplete series gives 2.871 against 2.475 on 107. Requiring every
first-four gap to reach 15 ms gives 2.543 against 2.052 on 139.

## Sources and limits

The Dominica Sperm Whale Project collected the recordings. We used the
retagged data of Assayag, Gero, Paradise and Diamant
([S19A](../../SOURCES.md#s19a-retagged-deployment)) and the detector
and annotation work of Gubnitsky, Mevorach, Gero, Gruber and Diamant
([S04](../../SOURCES.md#s04-may-recordings)). Of 3,933 S19A rows,
1,107 fall outside the selected views, including 1 April 2015 beside
31 March. Fourteen of 27 May sheets (447 rows) are outside the chosen
panel. Keep parallel views for checking credits only. S01 and S06
overlap these Dominica observations. All dates are reused.

Nonfocal A pools possible callers. Focal B is a label on that recorder.
The clock is local. The 100 ms margin is a lead at the sensor. We have
no independent attachment check, direct-path confirmation, travel-time
bound at B or way to exclude every echo. No missing annotation is treated
as silence. Codex rebuilt the original tables twice. An independent
implementation recovered all 183 scored quartets and their errors within
0.00000001 points and reproduced the primary bound by weighted median.

For a new test, use synchronized tags on independently identified pairs
in fresh encounters. Require the previous focal five to finish before
the intervening direct arrival and compare with the same earlier-call
control. Keep uncertain arrivals separate.
