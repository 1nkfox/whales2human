# T-1268 · The 2.5-second cutoff after both roles' recent pace

**The cutoff made prediction worse.** On 181 starts from seven reused
[S01](../../SOURCES.md#s01-dominica-dialogues) dates, adding the 2.5 s
indicator increased equal-date Brier loss from .18087925 to .19208708.
Before adjustment the role changed on 66 of 86 short gaps and 29 of 95
longer ones. That raw difference did not yield extra predictive value
over the frozen model of recent calling history.

@SeiOkami with OpenAI Codex · 2026-12-22 ·
[#1455](https://github.com/DenisSergeevitch/whales2human/pull/1455) ·
[Plan](../../experiments/personal-pause-plan.md) ·
[Replay](../../experiments/README.md#the-25-second-cutoff-after-both-roles-recent-pace)

## What we tested

In [#1268](../current/shared-pause.md), very short gaps on S19A marked
changes of role. [#1340](../current/pause-floor.md) showed that some short
switches were forced by the existing order and each role's intervals.
[#1294](../current/role-clocks.md) measured the two roles' elapsed times.
Here we used the known onset of the next S01 coda and asked whether a
fixed short-gap indicator improves the forecast when both roles'
elapsed times are included along with their recent personal and shared
pace. Each role's pace is the median of up to three completed gaps
from the end of one coda with that label to the start of its next.
Elapsed times are available only once the next onset is marked.

We withheld one date at a time. In both fits the baseline models the
recent sequence of role labels, coda length and pace, and both absolute
and relative elapsed times. A comparison model marks whether the
**previous** completed gap is short. This checks whether the current
indicator is better than a past one from the same context. The baseline
already has smooth transforms of the current gap. The question is
whether the abrupt threshold adds to them.

## Support and scores

Sharma, Gero and colleagues, Project CETI and the Dominica Sperm Whale
Project supply the pinned dialogue annotations. We started from 3,030
marks in 153 excerpts on seven development dates. The onset aligner
identified 31 links between potential duplicate excerpts. One view
per connected group retained 2,661 marks in 123 excerpts. Of those
marks, seven were unusable, 24 were tied, 61 followed a gap over 10 s,
661 overlapped the previous marked coda and 1,727 lacked qualifying
history in the continuous segment of marks. The last category includes
443 starts with a two-role prefix but too little earlier timing for
at least one of the roles. This leaves 181 starts and 95 changes.
Of the changes, six introduce a third label and 89 return to the
other role already known at onset.

| Held-out date | Short switches / starts | Longer switches / starts | History loss | Cutoff loss | Gain |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 3/4 | 2/6 | .312695 | .313492 | −.000797 |
| 2014-04-24 | 5/5 | 0/0 | .022937 | .026603 | −.003666 |
| 2014-04-29 | 1/2 | 1/1 | .223318 | .295675 | −.072357 |
| 2015-03-02 | 38/52 | 17/43 | .178663 | .178663 | −.00000045 |
| 2015-03-19 | 9/10 | 4/13 | .155935 | .157208 | −.001273 |
| 2015-03-26 | 7/7 | 2/5 | .235450 | .235419 | +.000032 |
| 2015-03-31 | 3/6 | 3/27 | .137156 | .137549 | −.000393 |
| **Equal date mean** | **66/86 pooled** | **29/95 pooled** | **.180879** | **.192087** | **−.011208** |

The cutoff won on one of seven dates and its slope was positive in one
of seven fits. The mean gain using the previous-gap indicator was
−.001951. The descriptive 95% date-bootstrap range for the cutoff gain
was −.031772 to −.000341. Training folds overlap. The prediction failed
its .005 gain criterion. The 29 April fold, with only three starts,
supplies most of the loss difference. Deleting any single saved date
score leaves a gain from −.013081 to −.001016. Omitting and refitting
without 2 March (95 starts) gives −.015910. Keeping only one tag per
date gives −.014072 (174 starts). For the 2.0–4.1 s refit there are
87 starts and the gain is −.003811, below the plan's coverage floor
for a deciding result. That subset contains only 24 starts below 2.5 s
across five dates.

The fitted cutoff model misses 45 switch/repeat classifications at a
.5 decision threshold. The replay can list all these and the misses
of the two comparisons against the original source line numbers.
For one false switch, S01 line 3446, adding the cutoff raises the
probability from .776 to .867 even though the annotation repeats.
For a false repeat at line 3147, it raises the probability from .081
to .088 and the role changes. Line locators count the CSV header as 1.

The independent replay walks backwards from each source row using
decimal times and reproduces all 181 locators and their date tables.
It then uses the frozen predictors and independently solves the
weighted fit by coordinate descent. Every date and model agrees
within 3.1 × 10⁻¹² in Brier loss.

## What remains open

The failed prediction concerns the increment from a fixed step
over flexible timing terms on a selected, reused sample. The model
cannot apportion the raw effect among shared activity, either role's
recovery, and annotation practice. The recorder gaps cannot establish
silence or the order of sound arrival at a second whale. Neither a
listener nor its earlier movement was verified. A stepped association
is compatible with these results, and these selected S01 rows cannot
independently test the S19A pattern. The next test should use new
continuous recordings with independently localized callers and compare
a forecast made before the next onset against both roles' own timing
and independently measured common activity. No discovery check moves.
