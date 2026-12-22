# T02 · Do more clicks predict a longer wait for the other voice?

**No reliable improvement.** For 1,281 annotated transitions, adding the
first call's click count to its duration and the next role's history made
the timing error slightly worse. In a separate test that chose the target
role in advance, the estimated direction was the opposite of the prediction.
Neither result establishes that one animal heard or answered another.

@IvanMihienko with Hermes Agent · [#1327](https://github.com/DenisSergeevitch/whales2human/pull/1327)
· [Shared rhythm](../current/shared-rhythm.md) · [Plan](../../experiments/wait-count-plan.md#pre-score-corrections)
· [Replay and every miss](../../experiments/wait-count/README.md).
Exploratory: all 13 dates were used before. Unlike [#45](https://github.com/DenisSergeevitch/whales2human/pull/45)
(count change), [#80](recipient-latency.md) (fast opening), [#189](identity-reply.md)
(rhythm) and [#1290](https://github.com/DenisSergeevitch/whales2human/pull/1290)
(final slowing), the cue here is absolute count at a given duration.

## What the recording can tell us

Take A's annotated last click. If the very next marked start belongs to
a different local role B and occurs 50 ms to 10 s later, predict the log
of that gap in seconds. A longer call already takes up more time. The
comparison therefore knows A's duration, B's last eligible wait, mean of
up to three waits and previous completed count, all logged. B's history
stops before A starts, within one excerpt. The alternative adds just A's
count, predicting a **longer** wait. Count can also proxy pace or call type.

The [first plan](https://github.com/IvanMihienko/whales2human/blob/f4f4a47e7f1a35a10bdf2b1b49514be74cc25ad8/experiments/wait-count-plan.md)
confused tags with dates, proposed held-date medians and assumed the end
and B were known. The [correction before scoring](https://github.com/IvanMihienko/whales2human/commit/858c17fe4341e69b8a9975cd1f71e8c3a94015f0)
keeps this a **conditional** comparison. It is not a forecast of who
calls, whether anyone calls, or what a listener knew at the last click.
Eligibility counts and marginal waits were already seen. No thresholds
changed after scoring.

Use all 3,840 series (21,660 marks, 219 REC excerpts, 22 tags) from
[Sharma et al., S01](../../SOURCES.md#s01-dominica-dialogues). In order,
exclude 14 with fewer than three clicks, 244 with no subsequent start,
1,876 with a same-role next start, 21 waits below 50 ms, 33 above 10 s
and 371 with a start during A after its onset. This leaves 1,281 different
B rows in 126 excerpts, not 1,281 independent responses. Twelve dates
have more than one count. Prior waits were missing in 272 cases and
previous count in 150. Use the training median of each missing log feature.

Fit both linear regressions with intercept on all other dates, keeping
all views of one date together. Average squared log error within date,
then equally over dates. Require at least 1% saving, an add-one shuffle
tail at most .05 and positive count slopes in at least two thirds of fits.
A miss means count increased the squared error on that row.

| Test | Rows | History | + Count | Dates improved | Misses |
| --- | ---: | ---: | ---: | ---: | ---: |
| Conditional | 1,281 | 1.096592 | 1.097793 | 3/13 | 760 |
| Include overlapping starts | 1,652 | .987821 | .988478 | 3/13 | 951 |
| Exclude ties, already active trains and repeated targets | 705 | 1.395959 | 1.399528 | 3/13 | 381 |
| One recorder per date | 1,089 | 1.098274 | 1.100385 | 1/13 | 563 |
| Log count instead | 1,281 | 1.096592 | 1.097719 | 1/13 | 740 |
| Both models know first gap | 1,281 | 1.098053 | 1.101836 | 6/13 | 727 |
| Train first seven, score later six | 293 | 1.095841 | 1.096113 | 1/6 | 162 |

Only direction passed (11/13). Error **rose 0.11%**. Shuffling counts
within date did at least as well 480/999 times (add-one .481); rotating
within excerpt and caller role did so 492/999 times (.493). These controls
preserve different structure, not the relation to duration or all serial
dependence. They are diagnostics, not calibrated evidence of causality.
Removing any one date and refitting still raised error by 0.034–0.169%,
including 0.169% without the busiest date, March 2. Including overlaps
reuses targets (1,551 distinct B lines). The strict screen uses the original
clean histories. On S01 lines 1365–1366 (header = 1), after 18 clicks the
next mark came in 0.104 s; count moved the forecast from 0.957 to 1.058 s.

## Choosing B before the next start

At 600 ms after a non-1 role started, forecast the next role-1 start in
the next 10 s even if other roles intervene. Use one tag per day. Count
only marks already made. Both forecasts know the span so far, time since
B last started, B's previous start interval and count (all logged), and
the number of starts in the preceding 10 s. Eleven prior intervals needed
imputation. Removing all future marks left the decisions and inputs unchanged.
This check assumes the retrospective labels and series assignments.

Of 3,083 rows, 1,115 belonged to role 1. Exclude 1,036 short prefixes,
176 competing starts, 605 without B's last start 1.5–10 s earlier and
three with recent B clicks. Of 148 issues, 109 had observable targets
(98 different B rows in 30 excerpts); **39 were unscored**, not silent.
By prefix count, scored/issued: 3: 63/80, 4: 8/9, 5: 24/40, 7: 3/5,
8: 2/3, 9: 1/1, 14: 3/3, 15: 5/7. Only seven scoring dates varied in count.

| Held date | Conditional rows / misses | History → count | 600 ms rows / misses | History → count |
| --- | ---: | ---: | ---: | ---: |
| 2014-04-16 | 47 / 25 | 1.73425 → 1.73477 | 7 / 5 | 1.73237 → 1.26397 |
| 2014-04-24 | 17 / 8 | .49290 → .49198 | 0 | — |
| 2014-04-29 | 28 / 20 | 1.62702 → 1.62783 | 1 / 0 | 1.97402 → .95692 |
| 2015-03-02 | 496 / 252 | 1.02036 → 1.02221 | 65 / 49 | 2.06832 → 3.36805 |
| 2015-03-19 | 78 / 50 | .95965 → .96800 | 3 / 2 | .41660 → 1.34973 |
| 2015-03-26 | 141 / 102 | 1.02516 → 1.02508 | 11 / 5 | 3.06241 → 2.38567 |
| 2015-03-31 | 181 / 144 | .83240 → .83331 | 2 / 1 | 2.17440 → 2.10126 |
| 2015-04-01 | 91 / 48 | .92899 → .92905 | 9 / 4 | 2.23778 → 2.12178 |
| 2015-04-07 | 17 / 8 | 1.23701 → 1.23829 | 1 / 0 | 12.52400 → 11.67113 |
| 2015-04-10 | 92 / 61 | .66291 → .66380 | 5 / 2 | .91774 → .65890 |
| 2016-04-24 | 19 / 7 | 1.00420 → 1.00575 | 3 / 1 | 1.05500 → 1.12607 |
| 2016-05-12 | 58 / 27 | 1.18611 → 1.18597 | 0 | — |
| 2016-05-13 | 16 / 8 | 1.54473 → 1.54526 | 2 / 0 | 12.12698 → 8.79325 |

All 11 slopes pointed to a **shorter** wait, opposite to the hypothesis.
Date-weighted error fell from 3.662693 to 3.254246 (11.15%, eight dates
improved, 69/109 misses). Shuffles tied or beat this 4/999 times and
rotations 18/999 times. Savings survived every single-date deletion and
refit (+3.60% to +23.56%). On lines 1253–1254, however, B started only
75.8 ms after issue; three clicks moved the forecast from 1.55 to 5.03 s.
On lines 1847–1848, 15 clicks moved it from 1.00 to 0.37 s; actual 34.1 ms.

**[Post-score check](../../experiments/wait-count/diagnosis.md):** keeping
forecasts fixed, six observations on four dates with just one or two cases
contributed 117% of the net saving. On the other seven dates error **rose
6.82%** (1.641460 → 1.753450). Weight each decision equally instead and
error rose 26.04% (2.316498 → 2.919707); March 2 supplied 65/109. This
changes the question, not the prespecified result. With the planned 10 s
lockout, 71 distinct targets remained (35 misses): date error fell 15.37%
(3.987934 → 3.374948), still down 12.77% on the five dates with more than
two cases, but row error rose 2.58%. All slopes were still negative.

## Limits and next test

The Dominica Sperm Whale Project collected and originally annotated the
recordings. Sharma et al. used visual and acoustic evidence including
arrival angle and pulse intervals. We use `Whale` as a local label only.
[Assayag et al., S19A](../../SOURCES.md#s19a-retagged-deployment) supplies
[dates](../../experiments/wait-count-plan.md#pre-score-corrections), not
new observations. Wearers recur; another tag can hear the same event.
No cross-tag clock alignment or claim about attachment. The second
implementation verified both main comparisons on the same recordings.

Times are stored `TsTo` seconds plus successive gaps on one recorder,
not emission times. The 600 ms checks found 28 intervening starts, eight
B entries before A's annotated end and no competing mark within 2 ms of
a prefix click in the same excerpt. That does not resolve missed clicks,
echoes, travel time, clock or filtering error. A positive recorder gap
cannot establish order at an animal. No continuous coverage, direct paths,
prior movement or shared environment were verified. A common rhythm or
which starts got marked could account for the apparent earlier returns.

Retire the longer-wait forecast here. On new synchronized pairs, identify
both whales independently and verify arrivals, motion and full follow-up.
Test the opposite direction **before** seeing outcomes with multiple
prefix counts at similar spans on each date, including unmarked returns
only where coverage is documented.
