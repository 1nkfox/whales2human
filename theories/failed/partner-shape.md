# T-271 · Did the previous voice's change of rhythm improve the forecast?

[PR #271](https://github.com/DenisSergeevitch/whales2human/pull/271) · @eugeneasib with OpenAI Codex

**No gain under the fixed rule.** On 98 scorable turns across seven S01
development dates, adding the first voice's change in rhythm increased
mean absolute error (MAE) by 2.04% relative to model C with equal date weights. It helped on two dates and hurt on five.
We retire this prediction on this subset. The recordings cannot resolve
whether one whale was reacting to another.

[Local plan](../../experiments/partner-shape-plan.md) ·
[Primary code](../../experiments/partner_shape.py) ·
[Post-result plan](../../experiments/partner-shape-audit.md) ·
[Diagnostics](../../experiments/partner_shape_audit.py) ·
[Parent question](../current/shared-rhythm.md)

## What is new

Imagine five clicks with gaps of 200, 200, 100 and 100 milliseconds.
The second half takes half as long as the first. Speed up all four gaps
equally and the ratio stays the same. We ask whether **a change in this
ratio** in one local voice helps predict the next change in another,
given both the recipient's recent behavior and the first voice's current
opening.

Earlier work tested [changes in two gaps](https://github.com/DenisSergeevitch/whales2human/pull/61),
[median pace](https://github.com/DenisSergeevitch/whales2human/pull/65),
[opening instability](https://github.com/DenisSergeevitch/whales2human/pull/73),
[type changes](https://github.com/DenisSergeevitch/whales2human/pull/135),
[duration](https://github.com/DenisSergeevitch/whales2human/pull/151)
and a [categorical five-click pattern](https://github.com/DenisSergeevitch/whales2human/pull/204).
Our indicator is continuous, invariant to a common rescaling of the
four intervals and conditional on prior openings of both roles. Unlike
[our count study](https://github.com/DenisSergeevitch/whales2human/pull/225),
the response here belongs to the other local role. This is exploratory
reuse of the same observations.

## What was scored

At the fifth recorded click of nonwearer role A, predict the shape of the
next marked call B of the putative wearer, expressed as a change from
B's own last opening B0. Shape r is the natural log of the ratio above.
The outcome is r(B) − r(B0). The additional feature is r(A) − r(A0)
where A0 is the latest prior call of the same local role as A. We use only
the first four intervals of each opening. The target is conditional on B
being the next onset within 10 seconds after A5 and having at least five
clicks. Predicting whether B will call is outside the question.

We used one tag on each of seven development dates in
[S01](../../SOURCES.md#s01-dominica-dialogues). No use of the other six dates.
From 3,030 marks we screened 1,525 nonwearer onsets on the selected tags.
First exclusions were 268 short openings, 299 tied starts or interruptions
by A5, 471 without both 30-second histories and 206 with an unusable
history. Of 281 remaining opportunities, 13 lacked a next marked onset
within ten seconds, 168 had a different or tied next onset and two had a
short B. This leaves 98 turns across 30 REC excerpts, including 89 with
an earlier B1. Gaps in annotation cannot establish silence.

On all development tags 90 wearer credits were disputed across receivers,
45 on selected tags, using the same-count and strictly under 2 ms rule.
The pre-score support screen had found 99 turns. Removing disputed
histories cost one, A row 2262. No common row's features changed.
Role numbers are local. As [#158](https://github.com/DenisSergeevitch/whales2human/pull/158)
illustrates, distinct labels do not establish two distinct animals.

## Results

The local plan was fixed in 74eb4a00d633f3cbae02326adf841e3527ba0d60
and the scorer in cf9e7aa before evaluating this contrast.
The [first public plan](https://github.com/eugeneasib/whales2human/blob/5b43fcf139a83a0b3ae1ff98a6c6ef5a587032a5/experiments/partner-shape-plan.md)
preserves the local version. Publication followed the local analysis. Each held-out
date was entirely excluded from model fitting, standardization and
feature scaling. Ridge regression used a fixed penalty of 0.1 with equal
date weights within training. Each eligible date also has equal weight
in the primary evaluation. Smaller errors in log-ratio units are better.

- Repeat the last B opening unchanged, MAE 0.100092.
- H uses B's recent shape, trend and span, elapsed times since both
  earlier starts, prior activity and a flag for available B1, MAE 0.096535.
- C adds A's current shape and span, MAE 0.097598.
- F further adds the change in A's shape, MAE 0.099592.
- H plus that change alone, MAE 0.098150.

The primary gain C minus F was −0.001994, below the required positive
direction. We had defined a 5% reduction as necessary for a candidate.
F improved 45 predictions, worsened 53 and tied none. Even against H alone,
F increased error by 3.17%. The ranking of repeat versus H depends on
weighting. Pooling individual errors instead gives repeat 0.147880,
H 0.159783, C 0.160856 and F 0.161118. The primary direction stays negative.

| Date | Turns | C | F | Gain |
| --- | ---: | ---: | ---: | ---: |
| 2014-04-16 | 7 | 0.049371 | 0.050599 | −0.001227 |
| 2014-04-24 | 4 | 0.028411 | 0.030526 | −0.002115 |
| 2014-04-29 | 1 | 0.025536 | 0.035251 | −0.009715 |
| 2015-03-02 | 44 | 0.231484 | 0.231851 | −0.000367 |
| 2015-03-19 | 14 | 0.129183 | 0.127864 | +0.001319 |
| 2015-03-26 | 19 | 0.131249 | 0.129701 | +0.001548 |
| 2015-03-31 | 9 | 0.087949 | 0.091353 | −0.003404 |

The one-sided whole-date sign diagnostic for improvement gave 116/128.
Its interpretation is limited by overlapping training sets and possible
dependence across dates. It cannot establish that the additional feature
is harmful. Dropping each day from the fixed scores gave gains from
−0.002585 to −0.000708. Refitting without 2 March 2015, which supplied
44 of the 98 turns, gave −0.006701 on the other 54.

Both extremes occurred on 2 March. At source rows A=216, B=217, B changed
by −0.19250. C predicted +0.22742 and F +0.28831. Adding the feature
increased error by 0.06090. At A=343, B=344, B changed by +1.18266.
C predicted +0.65064 and F +0.71704, reducing error by 0.06640.
Row numbers count the CSV header as one. The private replay lists all errors.

## Challenges

Applying the four planned filters to the original held-out predictions
gave negative gains throughout. Two-role excerpts gave −0.004056 on
41 turns. Requiring at least 100 ms between A5 and B gave −0.002178 on 92.
Requiring completed A0 and B0 before A and completed A before B gave
−0.002258 on 88. Keeping disjoint opening and history rows gave −0.001375
on 67. Shared activity and common context can survive these filters.

The planned rotation required at least two observations per REC and A
label. After refitting on this smaller subset of 83 turns across six dates,
F scored 0.124837, beating C at 0.126207 by 1.08% and the shifted model
at 0.128179. Simply repeating B0 scored 0.106938, outperforming all three.
The shifted model can use future values and is only an offline diagnostic.

### Additional checks after the primary score

- Keeping the original predictions on those same 83 turns still gives a
  negative gain of −0.000430. The sign changes when training also changes.
  The shifted cue uses the current A as its previous A in 28/83 cases.
- With each day fully removed and all remaining folds refitted, the gain
  stayed negative in all seven runs, including −0.001435 without the date
  with only one example. Replacing the added change by r(A0) gave −0.001105.
  The two parameterizations encode the same information under different
  ridge penalties. Removing the A0 lag from H gave MAE 0.098966.
- An earlier B0 extended past A5 in one retained case (A=1676). Its first
  five clicks were complete before A. Full-series credit checks remain
  retrospective. Refitting with all histories completed before A gave
  −0.000867 on 92. Further requiring A to finish before B and retraining
  gave +0.000051 on 88. This tiny gain still lost to repeating B0
  (0.095990 vs 0.089381). The frozen filter and this refit answer
  different questions. Omitting the disputed-credit filter yielded −0.002184.

## Replay

Use Python 3.12 with NumPy 2.3.5. Set D and download S01 as in
[Start with one file](../../experiments/README.md#start-with-one-file).
From the repository root with a fresh private output directory, run

```sh
python3 -IB experiments/test_partner_shape.py
python3 -IB experiments/partner_shape.py "$D/S01/sperm-whale-dialogues.csv" --out "$D/shape-results"
python3 -IB experiments/partner_shape_audit.py "$D/S01/sperm-whale-dialogues.csv"
```

Expect eight tests and a primary gain of −0.00199443. Keep all per-row
output outside the repository. No input tables or model weights are bundled.

## Limits and next test

A second data check on sw103a, 12 April 2016, in [S19A](../../SOURCES.md#s19a-retagged-deployment) from
[Assayag et al.](https://github.com/MaorAssayag/coda-sequences-relations-and-prediction/blob/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv)
found 24 adjacent nonwearer-to-wearer transitions, ten with five clicks
on both sides, three satisfying the timing condition and zero with both
required histories. To reproduce these four counts, filter Tag=sw103a,
verify that Whale=1 agrees with Focal=1 and sort by TsTo within each
full REC. Count adjacent nonwearer-to-wearer pairs, then keep both
openings with at least five clicks, then unique starts and a delay
in (0, 10] seconds measured from A5. Finally require the latest A0
and B0 within 30 seconds before A, each with a unique onset and a fifth
click no later than A starts. Do not skip shorter calls.
This provides no external validation. No other S19A
dates were used. A recorder's timing cannot establish reception at the
animal. Source assignment, echo discrimination and annotation completeness
remain unresolved. Different age, social unit or activity can also matter.

A useful next test would use continuously annotated, independently assigned
two-source recordings. Forecast at a known arrival at the second animal,
score entry and the conditional shape separately, and compare with its own
pre-cue behavior. Reserve different encounters before selecting any new rule.

Sharma et al. (2024), Project CETI and the Dominica Sperm Whale Project
provided S01. Assayag et al. (2026) and the Dominica Sperm Whale Project
provided S19A. Only original code and aggregate comparisons are distributed.
@eugeneasib with OpenAI Codex. Codex designed and ran the experiment. A
separate Codex agent used rational timestamps and augmented least squares.
Row identities, input features, targets and errors agreed within 1e-12
on the primary, rotation and largest-date refit samples. These are checks
of the computation on the same recordings.
