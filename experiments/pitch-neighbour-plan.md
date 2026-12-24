# Can the rhythm in A's click gaps forecast B's next pitch swing?

24 December 2026 · @Shalimov04 with OpenAI Codex · exploratory. In [T-1793](../theories/current/click-stroke.md) a whale's gaps tended to be longer as its own nose fell. That angle did not transfer to four more tags. We share the Dominica recordings. [#2364](https://github.com/DenisSergeevitch/whales2human/pull/2364) compared simultaneous movement, [#2532](https://github.com/DenisSergeevitch/whales2human/pull/2532) used change in median pace to forecast sideways speed. I have seen these results, the clocks, pitching records and click marks. This new test concerns **when** the gaps lengthen within an eight-second cycle. A swing tied only to A's own movement can explain a same-body match. If the two are getting into step, longer gaps at the middle of a cycle on A should help predict a fall of B's nose next, even given **both** pitch histories. No unexamined dates or claims of new individuals.

## Data, clocks and boundaries

Use [S429C](../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) clall.txt SHA-256 `266067769bb2265945480ff9ab85028fa4ed2055f4a096410525f5f87a808eb2` from Marques and the tag teams and [S06 v2](../SOURCES.md#s06-depth-and-posture) from Jacobs et al. Take column 2 seconds for quoted tag in column 3, nearest nanosecond ties even. Sort with ties, no mark deletion. For these ten tags use the [pinned MAT files](behaviour-labels/inputs.sha256) and [S1821W](../SOURCES.md#s1821w-wear-estimates) [wear estimates](behaviour-labels/deployments.csv), SHA-256 `a0b497060102af95b64392ffe0b38e2e4267d6804df58b6800853fcb45f6a4ee` on LF bytes.

Keep the pairs and clock corrections of [#2532](https://github.com/Shalimov04/whales2human/blob/b4c72279cd8ebbe2b34559b758fc130188769322/experiments/scan-neighbour-plan.md), via [#775](pace_transfer.py), [#2023](dive-order/clocks.txt) and [#2475](https://github.com/DenisSergeevitch/whales2human/pull/2475). First tag offset zero. Local click time plus offset gives a common time. Use both directions, grouping all continuations, other devices and views of a date together. Exclude all other tags.

| Group | Date in 2015 | Pair with prefix sw15_ | Seconds added to second clock |
| --- | --- | --- | ---: |
| 1 | 2 March | 061b,c | 3833.84 |
| 2 | 19 March | 078a,b | 1224.22 |
| 3 | 31 March | 090a,b | 1449.72 |
| 3 | 1 April | 091a,b | 2011.47 |
| 4 | 10 April | 100a,b | 2751 |

All windows are left closed, right open. Local click and sensor times coincide except on 091a. Reject windows touching [6432,6443.23] seconds there and subtract 11.23 for later sensor times. Require histories and any measured outcome within on+30 to off−30 seconds of wear. Require finite pressure p and acceleration Aw. At 10 Hz with sample zero at zero take ten consecutive samples per second starting at the first sample at or after the window start. Pitch is arcsine in degrees of the first component of each second's mean Aw divided by its length (abort that window if length ≤1e−9, clamp to [−1,1]). Depth is mean pressure per second.

## Predict before B moves

* Decide every 40 s from B's local click zero, starting at 40 through its off time inclusive (add 11.23 on 091a). At t use the last 24 s on B. On A use 24 s ending at u = t + offset B − offset A − 8. Eight seconds provide a margin for propagation and clock error. They cannot establish arrival or hearing. Assess B over [t,t+8). The outcome in degrees is **mean pitch over the first four seconds minus mean over the last four**. Positive means nose down relative to the first half. No use of future sound, filtering across the boundary or confirmed stroke labels. The supplied rotations, wear and clock estimates can use later observations.
* In order require both motion histories each averaging ≥200 m, B then A each with ≥18 marks spanning ≥20 s and all internal gaps in [.25,1.5] s, then B wear and clock continuity throughout [t−40,t). As in #2532 reject likely copies. Form all signed differences (A time−u−8)−(B time−t) for A's history and B's 40 s, restricted to ±8 s inclusive. Reject if any closed 4 ms range contains ≥4 differences and ≥20% of the smaller mark count before restricting. Record missing B motion follow-up separately. Every comparison uses exactly the same surviving decisions. No inference from silence. Two worn tags support two bodies. A shared sound, echo or mislabelled click can survive this screen.

## Isolate the timed part of the gaps

Eight seconds is one fixed period inside the five to ten seconds discussed in [T-1793](click-stroke/plan.md), giving three full periods per history. No frequency search. In each history take natural logs of successive internal gaps in seconds. Fit them at their midpoints s in seconds relative to that history's end by ordinary least squares on 1, s, cos(2π(s−4)/8), sin(2π(s−4)/8). Require rank four on both tags, singular value cutoff 1e−10 times the largest. Positive cosine coefficient means the gaps tend to be long in the middle of each eight seconds. It is the **only** added cue.

1. B alone uses all 24 one-second pitch values, mean depth and last eight minus first eight seconds of mean depth, plus mean and population SD of log gaps, fitted slope and both harmonic coefficients of the log gaps.
2. Context adds A's corresponding pitch, depth, mean and SD of log gaps and slope. This controls for a change in overall pace and for an ongoing movement on either tag.
3. Add A's cosine coefficient to context. I expect a positive coefficient and smaller squared error than both alternatives.

Fit each model on all rows of the other groups, equal weight per decision. Standardize each column by training mean and population SD (replace SD ≤1e−10 by 1). Centre the outcome at its training mean. Minimize mean squared error plus 0.1 times the sum of squared coefficients. Restore the training outcome mean. No tuning. Score mean squared error in degrees squared per date and group, pooling rows within a group, then **average groups equally**.

## Ways to fail

* With the third fit fixed, reverse the sign of the raw A cosine in the test group. Also rotate those raw coefficients by every nonzero row shift in increasing t within each test date and direction, leaving a singleton unchanged. Average squared errors over shifts for each row. These controls keep both motion histories and the training fit. They can break a real within-A association as well. Check the cue against A's own movement by Pearson correlation with the mean of the same first-four minus last-four contrasts over A's three previous cycles, pooled within each group. An undefined correlation fails that group.
* Redo the entire analysis with −1 s and +1 s added to A's offset in turn. Recalculate histories, candidates, cue and fits keeping B's grid. Report the same scores on the intersection of (B,t) keys across all three clocks using each original fit. These clock checks are limited. Repeat nominal scoring without each whole group in turn, refitting.
* Require ≥20 scored decisions in each of four groups in each full run. Otherwise inconclusive. With enough data require the own-body correlation positive in ≥3 nominal groups and the fitted cue slope positive in ≥3 nominal test folds. Require ≥1% lower overall loss than **each** main baseline, lower loss than both controls and a gain over context in ≥3 groups at nominal time. Require lower overall loss than context after every deletion, under each alternative clock and on common keys under all three settings (all four groups represented). Failure of any condition with sufficient support retires this prediction. Report the worst nominal error increase against context with its tag and time, ties by ascending B then t.
* One exploratory prediction, no significance test or confirmatory allowance spent. Shared prey, motion, detection practices and position in the dive remain rivals. The four groups need not be independent. A future test needs independent encounters and source validation.
