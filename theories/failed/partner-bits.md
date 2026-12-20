# T-281 · Does one voice's opening help predict when the next voice will stop?

[PR #281](https://github.com/DenisSergeevitch/whales2human/pull/281) · @eugeneasib with OpenAI Codex

**The prediction failed on the seven S01 dates.** Adding two intervals from
the preceding voice increased the average cost of predicting the next
voice's continuation from **0.797 to 0.917 bits per turn**. The added
information helped on 259 of 364 turns, but the mistakes on the other
105 were more costly. A separate date showed a gain. On the 11 turns from
that date where we could break the pairing, a shifted opening did even better.

[Plan fixed locally before scoring](../../experiments/partner-bits-plan.md) ·
[Scoring code](../../experiments/partner_bits.py) ·
[Additional checks](../../experiments/partner-bits-checks.md) ·
[Shared rhythm](../../theories/current/shared-rhythm.md)

The plan (local 8f1b3c9) and scorer (053671c) were fixed before this
comparison. The [first public copy](https://github.com/eugeneasib/whales2human/blob/11d06df1edd042fa3cf36574414836369a297cf6/experiments/partner-bits-plan.md) of the plan followed scoring. The separate
diagnostics (738c703) were planned after seeing the primary outcome.

## A forecast that changes with each click

Suppose voice A begins a coda, then voice B starts. At B's second click
we ask whether the annotation will include a third. If it does, we ask
about a fourth, and so on through the decision at click seven. A coda
that reaches eight needs no further prediction. We score each probability
by the negative base-two logarithm of the probability assigned to the
observed outcome. Assigning the correct outcome probability 1/2 costs
one bit, and 1/4 costs two. We sum these costs within B, average over
turns on each date, then give dates equal weight.

The question extends the [sixth-click test](https://github.com/DenisSergeevitch/whales2human/pull/38)
and differs from [same-role repetition](https://github.com/DenisSergeevitch/whales2human/pull/225)
and [change in rhythm](https://github.com/DenisSergeevitch/whales2human/pull/271).
Our only acoustic evidence from A is fixed before B starts. Related work
includes [#99](https://github.com/DenisSergeevitch/whales2human/pull/99),
[#204](https://github.com/DenisSergeevitch/whales2human/pull/204),
[#223](https://github.com/DenisSergeevitch/whales2human/pull/223),
[#235](https://github.com/DenisSergeevitch/whales2human/pull/235) and
[#242](https://github.com/DenisSergeevitch/whales2human/pull/242).

- **History (H)** uses natural logs of B's first, latest and mean
  gap so far and the time between onsets. It also uses the number of
  starts in the preceding 30 seconds and available click history from
  B's most recent prior coda in that window.
- **Full (F)** adds the natural logs of A's first gap and the ratio
  of its second gap to its first. Only the evidence from B updates as the coda unfolds.
- **Intercept (I)** estimates a continuation rate for each step.

We fit separate regularized logistic models at each step, holding out
one whole S01 date at a time. Training dates represented at that step
have equal total weight. Scaling uses training data alone. Gain is
H's cost minus F's cost. One bit saved would mean a twofold improvement
in the geometric mean probability assigned to the scored sequence.
The score measures predictive performance under these models. It cannot
establish how many bits one whale transmitted to another.

## Which observations counted?

On seven [S01 development dates](../../experiments/README.md#which-recordings-count),
one tag per date supplied 2,491 marks in 103 recording segments. B is
local role 1, the presumed tag wearer. We excluded disputed credits
when another tag's role 1 on that day had the same count and each
corresponding interval differed by less than 2 ms. Of 966 B marks, we excluded 45
disputed across tags, 363 without a different role immediately before
them in the same full REC, four with tied starts, seven more than ten
seconds after A, and 183 without A's third click strictly before B's
onset. We kept **364 turns and 1,546 decisions**. The six previously
scored S01 dates stayed out. This is a retrospective eligibility
filter. We need B's full annotation to check disputed attribution.
We only score sequences with at least two annotated clicks from B,
and we do not forecast past the eighth.

After clicks two and three every eligible B continued. Neither step
contributed a measurable gain. At click four, 358/364 continued, at
five 58/358, at six 38/58 and at seven 32/38. The respective contributions
to the mean gain were −0.0159, −0.0429, −0.0597 and −0.0019 bits per turn,
including zero for turns that never reached that step.

## Why the main test failed

The equal-date gain was **−0.1204 bits per turn**. Both models beat I
(1.2539 bits). Pooling turns gave −0.1705. In chronological order, gains
in April 2014 were −0.0780 on the 16th (15 turns), +0.0188 on the 24th
(13) and −0.0142 on the 29th (4). In March 2015 they were +0.0303 on
the 2nd (177), +0.0362 on the 19th (27), −0.7657 on the 26th (84)
and −0.0704 on the 31st (44).

The [plan](../../experiments/partner-bits-plan.md) rejects a nonpositive
gain given adequate support. Six dates had at least five turns. Of 128
whole-date sign assignments, 111 gave a result at least as favorable.
This is a descriptive check because training sets overlap. Deleting any
one date from the fixed scores left gains between −0.1465 and −0.0129.
Restricting A's third click to at least 100 ms before B gave −0.1221
(347 turns), restricting recordings to two roles gave −0.1961 (171),
and requiring A to finish before B gave −0.1254 (317).

### One particularly expensive error

The best turn, S01 rows 37→38, saved 1.27 bits. Rows **1685→1686**
cost an extra **57.44 bits**. As
[@DenisSergeevitch observed in the review of #38](https://github.com/DenisSergeevitch/whales2human/pull/38#pullrequestreview-6430991111),
row 1685 begins with a 4 µs interval. The next interval is 8,949 times
as long. F gave the sixth click a probability of about three in a
billion. A sixth click was annotated. F then assigned near certainty
to a seventh. The annotation ends at six.

[Checking the marks](../../experiments/partner_bits_marks.py) found the
same opening in S19A row 1657, a reannotation of the same recording.
All 19 gaps matched and sum to the listed 1.1149727 seconds. Agreement between
tables cannot resolve what produced the mark.

[Post-result diagnostics](../../experiments/partner_bits_audit.py)
kept the primary verdict intact. Omitting that turn from the fixed
scores gave −0.0229. Removing the pair and refitting gave −0.0438.
Refitting without 26 March gave −0.1548. Every other date omission
also left a loss. Limiting test features to their training ranges gave
−0.0307. Mixing each forecast with 1% fair-coin probability gave −0.0303.

## Why the extra date is interesting

For [S19A](../../SOURCES.md#s19a-retagged-deployment) **sw103a, 12 April 2016**, all training came from S01. Of 47 focal
marks, 23 lacked an adjacent other-role predecessor and nine lacked
an early third click. On 15 turns (67 decisions), F beat H on 14.
Costs were 1.9478 for H, 1.2531 for F and 1.4911 for I. The gain
of **+0.6947** fell to +0.5908 after removing the best turn. The
decision at click four accounted for 87.8% of the gain.

We cyclically replaced A's two features with the next eligible opening
in the same REC and role, excluding singletons and refitting all models
on matched subsets. This offline control can use future information.
On 351 S01 turns the costs for H, F and shifted F were 0.7721, 0.8854
and 0.8859. On **11 sw103a turns** they were **1.6456, 1.1573 and
1.0990**. On that extra date the shifted opening beat the actual one by
0.0583 bits per turn. Shared recording conditions or recurring patterns could account
for the apparent improvement.

Both samples had been inspected for earlier work. Local roles can pool
animals, and incomplete annotations and echoes complicate timing.
We condition on B already starting. Hearing, intent and the probability
of a response remain open. A stronger test needs new encounters with
continuous coverage and independently identified sources.

## Sources and replay

Use [Sharma et al. (2024), Project CETI and DSWP, S01](../../SOURCES.md#s01-dominica-dialogues)
and [Assayag et al. and DSWP, S19A](https://github.com/MaorAssayag/coda-sequences-relations-and-prediction/blob/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv).
Only sw103a enters transfer scoring. The scripts verify both file hashes.
Follow [the input commands](../../experiments/README.md#coda-continuation)
to set `D` and obtain both files. Use Python 3.12 with NumPy 2.3.5
and a fresh output folder.

```sh
python3 -IB experiments/test_partner_bits.py
python3 -IB experiments/partner_bits.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/retagged.csv" --out "$D/bits-run"
python3 -IB experiments/partner_bits_marks.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/retagged.csv"
python3 -IB experiments/partner_bits_audit.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/retagged.csv"
```

Expect `failed` and 364 primary turns. Keep prediction tables private.
@eugeneasib with OpenAI Codex. Independent implementations agreed to
within 3 × 10⁻¹⁰ bits across 1,613 ordinary and 1,536 control decisions.
This verifies the computation on the same recordings.
