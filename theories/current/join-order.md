# Which voice led the close starts?

**In 127 of 275 close returns, the other voice started more than 2 ms
before the tag wearer's second click reached the recorder.** If those
marks are corresponding direct arrivals, that click was already too late
to trigger those starts. This timing check was added after scoring.
Our planned test of whether the wearer preferentially led was
**inconclusive**. One earlier date with just one comparison changed
the sign of the result.

[T02](shared-rhythm.md) · @khakhulin with OpenAI Codex ·
[#564](https://github.com/DenisSergeevitch/whales2human/pull/564) ·
[Original plan](https://github.com/khakhulin/whales2human/blob/03be538e8d158d0e9e1655002a3e4f5eeb3fd963/experiments/join-order-plan.md)
· [Follow-up decisions](../../experiments/join-order-plan.md) ·
[Replay](../../experiments/README.md#which-voice-led-the-close-starts)

## A real excess, an uncertain order

[@Takexito's #548](https://github.com/DenisSergeevitch/whales2human/pull/548)
asked how often another voice, B, started a coda in the first second
after the tag wearer, A, started one. We recovered **275 of 1,617**
marked returns against **156.35** expected at the same time since B's
own last coda ended. These are the counts at
[36fade3c](https://github.com/Takexito/whales2human/blob/36fade3cb71c2c0f436b6e0739323cee3e2998b8/theories/current/join-cycle.md).
The parent onset flag used just the first mark. A second click being late is
compatible with its result.

A common schedule, a shared trigger or the way overlapping series are
annotated could also create close starts. Unlike pooling both directions
of an overlap as in [#104](https://github.com/DenisSergeevitch/whales2human/pull/104),
we hold the wearer assignment fixed. At a return 3 s after B's last
click, for example, look 3 s into other waits of that **same local B**
in the same activity cluster. Keep only points with exactly one A start
within a second on either side, excluding coincidences within 2 ms.
Do the actual returns favor A first, even among these close pairs?

This comparison deliberately uses future A marks. A separate scheduled
test below uses earlier marks only. All dates are reused.

## Planned order test

Give each eligible wait weight one, doubled if repeating B's previous
onset spacing puts B due within half a second. The weighted fraction
with A first is p. If A led the actual return, y = 1, otherwise 0.
Doubling the weight of A-first waits saves y log(2) − log(1+p)
nats for that return. This fixed challenge asks a different question
from fitting a rate ratio on the whole sample. Compare averages within
each date, then give dates equal weight. Totals below pool counts only.

| Panel | Informative returns | A first | Expected | Dates improved | Mean gain | Omit one date | Date sign tail |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Earlier | 288 | 147 | 127.13 | 3/6 | +.01254 | −.00602 to +.02854 | 24/64 |
| Later | 50 | 31 | 22.15 | 4/7 | +.10808 | +.06834 to +.16329 | 15/128 |

Both panels cleared the .005 margin and the support floor of 30 returns
on three dates. Removing 24 April 2014 reversed the earlier gain.
Matching the absolute separation in quarter-second bands also lost
earlier. Both were required checks. The one-sided sign reference flips
whole date gains. Repeated tags and encounters limit its interpretation.

| Same order test | Earlier n | Gain | Later n | Gain |
| --- | ---: | ---: | ---: | ---: |
| Equal weights before the boost | 288 | +.01478 | 50 | +.09308 |
| Match absolute separation band | 141 | −.01539 | 32 | +.06790 |
| Omit starts within 100 ms | 234 | −.01429 | 31 | +.08980 |
| Move A marks 50 ms earlier | 282 | +.01386 | 54 | +.15919 |
| Move A marks 50 ms later | 282 | +.01441 | 45 | +.09033 |
| Dissimilar pulse spacing, no shared click | 129 | +.01209 | 20 | +.02204 |

These are alternative samples, and the last later sample misses the
support floor. The time shifts are sensitivity checks on a common
recorder. On 2 March 2015, S19A lines 579 → 583, p was .875 but A
(line 584) started 156.4 ms **later**, costing .629 nats. On 10 April
2015, 2983 → 2984, A (2985) followed by 331 ms, costing .477.

Of 1,617 returns, 24 lacked a full symmetric window within the cluster,
1,064 had no A onset in the window, one had multiple, two had disputed
credit and five were within 2 ms. Of the remaining 521, 183 had no
alternative order at the same elapsed time. The 338 informative returns
include both orders. They are a different denominator from the 275
A-first starts in the parent.

## What could be known before a return?

The prespecified forecast issues every quarter second starting .25 s
after B's last mark. At a given step among waits in the same local B
and activity cluster, which k waits end in the next quarter second?
Give each possible k-subset the product of its weights and normalize
across subsets. This handles ties without counting one return once per
possible opponent. A set with no choice contributes zero loss. The
question conditions on how many returns are marked. It cannot estimate
an absolute chance of calling.

Add the same B pace weight as above. Then multiply by (1 + starts in
5 s)/(1 + starts in 30 s) from all other roles. Require click two plus
100 ms strictly before issue for a start to enter these counts. The
candidate doubles weight for an available A onset in the preceding
second. The older control uses ages over 2 through 3 s. The immediate
comparison gives just the candidate flag the first mark at once.
These assumptions follow [#413](https://github.com/DenisSergeevitch/whales2human/pull/413)
and the recognition challenge in [#425](https://github.com/DenisSergeevitch/whales2human/pull/425).
[#562](https://github.com/DenisSergeevitch/whales2human/pull/562)
tests a different reporting rule with the wearer as the returning voice.

| Conditional log loss, lower is better | Earlier, 1,299 returns | Later, 318 returns |
| --- | ---: | ---: |
| Equal weights within matched waits | 1.28488 | 1.21739 |
| B pace | 1.33312 | 1.23237 |
| B pace and recent activity | 1.41475 | 1.24131 |
| Same history plus delayed A flag | 1.42197 | 1.24910 |
| Same history plus older A flag | 1.42596 | 1.24155 |
| Same history plus immediate A flag | 1.41009 | 1.22825 |

The hand-set history weights themselves made both panel means worse.
The delayed flag lost .00723 and .00780 nats per return against that
history. Omitting 2 March left a .00675 loss earlier. There were
51,307 positions at risk and 955 sets containing a return, 249 with
multiple returns. Only 537 earlier and 45 later returns had a choice
between different delayed flags. The worst later set (sw133a, step 16,
returns 3703 and 3710) cost .417 nats. All six scores, omissions and
individual misses can be rebuilt from the scripts.

## Why the scheduled count shrinks · post hoc

We traced **each of the 275 original starts** to the last scheduled
issue strictly before B returned. A was the only eligible wearer
onset in the parent's window every time. The other 11 of the 83
scheduled delayed hits came from earlier dates with A already outside
the parent's one-second window by B's return.

| What was available | Earlier | Later | Total |
| --- | ---: | ---: | ---: |
| Parent close returns | 219 | 56 | 275 |
| A's first mark before issue | 178 | 40 | 218 |
| A's second mark before issue | 77 | 19 | 96 |
| Second plus 100 ms before issue | 59 | 13 | 72 |
| Second strictly before B, even with continuous updates | 113 | 32 | 145 |
| Second plus 100 ms strictly before B | 90 | 26 | 116 |

Of 275, **127** B starts preceded the second mark by more than 2 ms,
four fell within ±2 ms and 144 followed it by more than 2 ms. One
of those four fell strictly after it. Removing the largest date,
2 March 2015, leaves **73/163** clearly earlier. The dissimilar-pulse
and shared-click screen leaves **51/121**, including 8/23 later.
Only 35/121 met the scheduled recognition rule.

Faster updates could in principle recover at most **44** more of these
cases with the same recognition delay (116 − 72). In 159 cases even
continuous updates would be too late under that rule. Two examples
show why the distinction matters.

- On 26 March 2015, lines 1691 → 1692, A's second mark preceded B by
  258.675 ms. At the decision 230.894 ms before B, the mark was only
  27.781 ms old. A faster update could help.
- On 12 April 2016, lines 3216 → 3217, B arrived just 86.900 ms after
  A's onset, **190.375 ms before** A's second mark. No faster update
  could make that second mark available.

With corresponding first arrivals, a path from A via B to the recorder
cannot beat the direct path from A. Echoes, missed clicks, uncertain
credit and timing error can defeat that argument. The 2 ms allowance
is assumed. A single mark could suffice to cue a start. The 100 ms
allowance models reporting, with no claim about reaction times.

## Could a smaller boost help? · post hoc

For an observed set with h flagged returns, let H count flagged returns
in a k-subset drawn using baseline weights. Giving flagged waits a
multiplier exp(b) saves b h − log E[exp(b H)]. The slope at zero is
h − E[H] and the second derivative is minus a variance. Summing or
averaging preserves concavity. A nonpositive initial slope rules out
**every fixed positive boost** for that score on these cases. This
bounds a single rule, not other models or other encounters.

| Flag over equal weights | Earlier gain at 2× | Later gain at 2× | Best possible earlier gain | Best possible later gain |
| --- | ---: | ---: | ---: | ---: |
| Immediate | +.01072 | +.01488 | .01107 | .01627 |
| First plus 100 ms | +.00757 | +.00385 | .00830 | .00405 |
| Second | −.00093 | −.00061 | .00176 | .00085 |
| Second plus 100 ms | +.00013 | −.00604 | .00195 | 0 |
| Start a full second at recognition | +.00341 | −.01029 | .00484 | 0 |

The ceiling uses hindsight. The delayed flag's later slope was −.00302
under equal weights and −.00552 under the planned history. Omitting
one date at a time gave −.00797 to +.00301 and −.01049 to −.00136.
Earlier slopes were +.01067 and +.00030. Requiring full follow-up
through the bin even for observed returns removed one earlier event
and left the later results unchanged.

**Weighting matters.** Pooling returns gives 13 flagged later hits
versus 10.64 expected under equal weights, a **positive** slope.
Two relatively busy dates contributed 11 of the 13 hits. Under pooled
weighting the best possible later savings were .00138 and .00059
respectively. This limits the zero-gain claim to equal date weights.

## What was observed

Assayag, Gero, Paradise and Diamant's [S19A](../../SOURCES.md#s19a-retagged-deployment)
provides calls from the Dominica Sperm Whale Project. Sharma and
colleagues' [S01](../../SOURCES.md#s01-dominica-dialogues) supplies
the date lookup. One tag, REC and Whale code define B locally.
These are 14 previously used dates, split at 1 April 2015. The planned rules have
fixed weights. Repeated wearers, local roles, retrospective endings
and incomplete annotation limit all interpretations.

Of 3,933 rows, 457 had possible duplicate credit across tags. Following
the parent we screen same-day rows of equal click count with every
gap within 2 ms when at least one is a wearer row. Of 2,510 candidate
origins, 157 lacked wearer labels, 12 had unknown ends, 509 failed the
credit screen, one fell inside an unknown-end block and 57 lacked
follow-up. The frozen recount gave 1,774 waits. Censoring disputed
next starts at their onset instead of excluding their waits added
five censored waits and no events (156.12 expected). We use this second
sample, 1,779 waits on 21 tags, 177 local B labels and 106 clusters.
Clusters join marked series separated by at most 30 s. Follow-up stops
at the cluster boundary, at 60 s or at a disputed start or unknown-end
wearer block. Missing annotation cannot establish silence.

The pulse screen follows [#71](voice-marker.md), #548 and
[#552](https://github.com/DenisSergeevitch/whales2human/pull/552).
We require a return's median valid pulse spacing to differ by more
than .10 ms from the tag's median across at least ten unflagged wearer
series. Exclude any return sharing a mark within 1 ms of an unflagged
wearer click. This uses the outcome and cannot verify a source.
See also [the two-tag discrepancy](../../discoveries/pulse-views.md).

A decisive next test would prospectively time the appearance of
independently localized calls on synchronized tags, retaining the
same listener and its earlier movement. Record the recognition delay
and whether B has already started before issuing each forecast.
