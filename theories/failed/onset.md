# T02 · Timing the wearer's next coda in 100 ms steps

**Knowing when another voice had just started helped on two of three
later dates.** On 216 returns the model put about 3.9% more probability
on the observed timing, measured by the geometric mean with equal date
weights. But it lost on average across seven earlier dates. Retire the
general prediction under the [original rule](../../experiments/onset-plan.md).
A separate prediction of a return within 200 ms lost on all three later dates.

@hikkamisama with OpenAI Codex · [PR #543](https://github.com/DenisSergeevitch/whales2human/pull/543)
· [Replay and case output](../../experiments/README.md#onset-timing-in-100-ms-steps)

## What the forecast knows

Suppose the tag wearer B will start another marked click series more
than one and at most ten seconds after its previous start. Which tenth
of a second will it be? This question concerns **when**, conditional on
a recorded return. It cannot forecast whether the whale will call at all.

The [earlier return clock](../current/return-clock.md) in
[#19](https://github.com/DenisSergeevitch/whales2human/pull/19) used
quarter seconds and a 0.5–6 s window. Its corrected savings were .00005
bits on development and .02724 on transfer. This exploratory check uses
the same recording dates with a wider window, different histories and
a separate test at the other voice's first click. The same two later
dates improved. The samples and time bins differ, so the scores cannot
rank the two methods. This adds no independent encounters.

At each tick from one second onward, predict a start in the next 100 ms
given no return yet. Only earlier marks enter the predictors. Both models
use elapsed time, the wearer's previous interval if available within 20 s,
distance to its predicted return, recent wearer activity, its click count
so far and time since its latest click. They count other starts over the
last five seconds and the preceding fifteen. One model also knows how
long ago the latest other start occurred, in seven bands up to five seconds.
A pools the other annotated roles. There may be multiple animals.

Fit the two penalized logistic models on the other six dates for each
development date, then on all seven to score the later dates. Sum negative
log probabilities in bits across the bins of a return, including the bins
survived. The last bin gets any remaining probability. Lower loss is better.

## What held and what failed

| Date | Returns | History | With timing | Bits saved | Improved |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 37 | 5.8950 | 5.8662 | +.02879 | 10 |
| 2014-04-24 | 23 | 5.0732 | 5.1977 | −.12449 | 4 |
| 2014-04-29 | 15 | 4.5575 | 4.5475 | +.00998 | 7 |
| 2015-03-02 | 324 | 5.2539 | 5.2586 | −.00473 | 150 |
| 2015-03-19 | 49 | 5.5869 | 5.5945 | −.00761 | 26 |
| 2015-03-26 | 163 | 5.2233 | 5.1814 | +.04188 | 73 |
| 2015-03-31 | 24 | 5.3330 | 5.3113 | +.02165 | 9 |
| **Development** | **635** | **5.27467** | **5.27960** | **−.00493** | **279** |
| 2016-04-12 | 30 | 5.4933 | 5.3763 | +.11704 | 22 |
| 2018-05-20 | 111 | 5.7050 | 5.6300 | +.07504 | 68 |
| 2018-05-23 | 75 | 5.7830 | 5.8114 | −.02842 | 28 |
| **Transfer** | **216** | **5.66045** | **5.60589** | **+.05455** | **118** |

Equal date weights give the main scores. The later probability ratio is
2 raised to .05455, about 1.039. Pooling individual returns gives savings
of +.00597 and +.04495 bits. March 2 supplied 324 of 635 early returns.
In sw140b_Coda_25, rows 31 → 36 gained 1.209 bits while 41 → 45 lost
1.677. Each pair locates successive wearer calls, with header row one.

The [plan before scoring](https://github.com/hikkamisama/whales2human/blob/ccc203f6ca1162d1199eddab7aa767167ec19e3a/experiments/onset-plan.md)
required at least ten returns per date, average savings of
.01 bits, improvement on at least 5/7 and 2/3 dates respectively,
and wins against at least 975 of 999 timing controls. Development
also required a positive mean after each date deletion. Only transfer
cleared its criteria.

- Rotate the fitted timing effects among bins with a recent A within
  each return. Keep both histories, coarse counts and outcomes fixed.
  **101/999** development and **1/999** transfer draws matched or beat
  the actual gain. The control conditions on each observed interval
  and can break the progression of time. These fractions do not
  measure statistical significance.
- Delay all A timestamps by 100 ms and refit. Savings were −.02083
  earlier and +.04472 later. Omitting each date from the original scores
  gave −.01273 to +.01499 earlier and +.02331 to +.09604 later.
- In [post-result checks](../../experiments/onset-plan.md#after-transfer-diagnostic-checks-only),
  removing one recording at a time gave −.01734 to +.01127 earlier and
  +.04158 to +.07754 later. A date drops out if it loses its only
  recording. Restricting to returns within eight seconds gave +.00205
  on 608 and +.05517 on 203. Dropping intervals with any cross-role
  pulse within 20 ms of either B series gave −.01091 on 419 and +.04105
  on 170. Predictions stayed fixed.
- Bins more than one and up to five seconds after A accounted for
  +.04597 of the +.05455 bits later. These bins lost .01828 earlier.
  This retrospective breakdown cannot identify an optimal delay.

## Did the wearer start within 200 ms?

After the development loss, the positive first age coefficient motivated
a [narrower test](../../experiments/onset-plan.md#second-plan-after-seven-development-dates-before-any-transfer).
Both rules were [fixed before transfer](https://github.com/hikkamisama/whales2human/blob/bc32baa0d953d1c684488acadbce2b674f493d4c/experiments/onset-plan.md). At an A start
1–9.8 s after B and strictly before B returns, freeze all prior marks.
Combine the next two history probabilities using survival, then multiply
the odds of a return within 200 ms by 1.5. More than one cue can precede
the same return. Compare mean squared probability error (Brier score).

| Sample | Returns / cues | Expected from history | History | Raised odds | Dates improved |
| --- | ---: | ---: | ---: | ---: | ---: |
| Development | 51/274 | 24.71 | .18172 | .17123 | 5/7 |
| Transfer | 5/96 | 7.66 | .08034 | .08446 | 0/3 |

Development was inconclusive. April 29 supplied only two opportunities, below
the minimum of five. Random delays of 0.5–2 s left 29 of 999 draws with
an empty date. Of the 970 complete draws, 53 matched or beat the gain.
Delays condition on B still being at risk. Counting hits within 20 ms
as misses left a gain of .00796. The later rule failed even without
this restriction. Moving the cue one second later gave savings of
−.00126 earlier and −.00925 later. On transfer 172/999 random delays
matched or beat the warning. Omitting one later date left losses of
.00227 to .00538. In sw143a_Coda_2, other row 6 raised .051 to .074,
but the wearer's row 5 started 1.106 s later.

## Coverage and limits

Use Sharma et al. [S01](../../SOURCES.md#s01-dominica-dialogues) on
the seven development dates only. Flag both wearer credits on different
tags of one date with identical counts and all gaps within 2 ms (90 rows)
before choosing one view. Block disputed histories or targets without
bridging them. Hold every view of a date together. Transfer uses Assayag
et al. [S19A](../../SOURCES.md#s19a-retagged-deployment) sw103a only and
Gubnitsky et al. [S04](../../SOURCES.md#s04-may-recordings). Follow the
[launch omissions](../../experiments/README.md#other-recordings) and
exclude ten more sheets for nonbinary labels or disputed assignments
as in [T-108](early-entry.md). Some retained recordings have one role.

| Sample | Clicks | Codas | Recording groups | B starts | No next mark | Outside window | Blocked | Used |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Earlier | 13,891 | 2,453 | 101 | 860 | 71 | 67 | 87 | 635 |
| Later | 2,902 | 533 | 31 | 275 | 29 | 30 | 0 | 216 |

The scored returns span 57 and 27 groups. We also screened starts
within 2 ms of a competing marked click, dropping 26 earlier and three
later A onsets and blocking affected B histories and targets. These
checks use full annotations retrospectively. Microsecond rounding cannot
establish timing precision. A recording does not establish a direct
path or receipt, and gaps in annotations cannot establish silence.

Codex designed and ran the analysis locally before opening this PR.
A second calculation rebuilt the bins from source locators, verified
all 370 immediate opportunities and outcomes, and reproduced all 851
timing gains within .00000032 bits by Newton updates. It uses the
first analysis's B selection. Adjacent intervals share histories.
Shared activity, movement, echoes or annotation practice may explain
the result. Test a frozen rule on new localized pairs with verified
arrivals, movement of both whales and continuous coverage.
