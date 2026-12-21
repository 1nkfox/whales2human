# T-114 · Selection reveals part of the hidden ending

**For 397 of 1,419 masked calls at the birth, the visible neighbors
settle whether the hidden call was still open at the next start.**
They settle 699 if we also use a count already present in the
design. These deductions are consequences of how the examples
were selected. They give us neither a whale identity nor evidence
that a listener predicted an ending.

[Plan and prior exposure](https://github.com/GusevV1987/whales2human/blob/3db300e4d536507c56e46a0b2150400ce8367107/experiments/masked-overlap-plan.md)
· [Original study](../theories/failed/masked.md)
· [Replay](README.md#masked-overlap-check)
· [Birth data from Aluma and colleagues](../SOURCES.md#s05-birth-encounter)

## How a call can be hidden but still constrain its neighbors

The [T-114 check](https://github.com/DenisSergeevitch/whales2human/pull/114)
by @weals-theater replaced a selected call with a dummy. The
features stayed the same. That tests direct use of the hidden
clicks once the window is fixed. We asked how the window got
there. This is an offline check of the **birth** comparison.
The failed prediction on three other dates is unchanged.

On [S05](../SOURCES.md#s05-birth-encounter) the rule from
[PR 159](https://github.com/DenisSergeevitch/whales2human/pull/159)
reconstructs every number. At each onset assign one plus the
highest number still open, or 1 if none. Count exact endpoint
contact as open. Order equal starts by source row. This is a
property of the table. We do not know the original implementation.

The hidden start B lies between two calls L and R with its same
number k. They are the closest such neighbors. The mask requires
at least one different number on either side. M immediately
precedes B and N immediately follows it in the **whole** file.

    L  ...  M  B  N  ...  R
    k       ≠k k  ≠k      k

The two tests below need no numeric value of k. We know the
selection rule. We only use start distances and durations available
before standardization in the [richer design](https://github.com/DenisSergeevitch/whales2human/blob/b909aaf13cf7626e7b73068d01e27c2dc7b4a448/experiments/masked.py).
No intervening call is dropped for quality before assigning ranks.

1. **M reaches N.** At B, M is still open. It outranks every
   earlier call still open because they were already open when M
   started. M therefore has number k−1. If B had ended before N,
   M would still be highest at N. That would give N the number k,
   forbidden by selection. B must reach N.
2. **N reaches R.** If B were open at N, N would get a number
   greater than k. While N was still open, R could not get k.
   B must have ended before N.

We required 25 µs of clearance on each visible duration. The
ledger version uses nanoseconds for the check on hidden endpoints.
Rounding at most 39 intervals and two start times separately to
microseconds can cost less than 21 µs. The code checks the
rounding bounds. Equality counts for the underlying rule even
when a near-tie makes the diagnostic abstain.

## A third implication from the review

After our primary count, [@vezmenov pointed out](https://github.com/DenisSergeevitch/whales2human/pull/437#issuecomment-7899224015)
that T-114 also supplied the number of intervening starts between B
and R. **If only N intervenes and N ends before R, B must reach N.**
Otherwise every call open at N would predate B and have a smaller
number. N would have number at most k. With B and N closed and
no further onset, R could get at most N’s number. Since R gets k,
N would also have to get k. This contradicts selection.

We verified that extension separately with the same clearance.
Dropping the count condition produces 474 errors in 1,138 attempts.
The extra information really matters.

| Information after selection | B reaches N | B ended before N | Abstain | Wrong |
| --- | ---: | ---: | ---: | ---: |
| Two original implications | 117 | 280 | 1,022 | 0 |
| Plus the count rule | 419 | 280 | 720 | 0 |
| Two original, durations shifted to the next mask | 121 | 277 | 1,021 | 20 |

The extra rule added 302 disjoint conclusions across all 17 files.
Zero errors follow from the logic. The empirical question was how
often the premises held. The 15-case, three-file minimum was a
descriptive screen against a handful of special cases. Among all
masks, 664 calls reached N and 755 ended earlier. All 17 files
come from **one encounter**, 8 July 2023.

## What remains unknowable

Take seven onsets at 0, 10, 20, 30, 40, 50 and 60 ms. Let the
ends be 12, 13, 35, **31 or 42**, 45, 62 and 63 ms. Hide the call
at 30 ms. Its two same-number neighbors start at 10 and 60 ms.
With the short ending the numbers are 1,2,1,2,1,1,2. With the
longer one they are 1,2,1,2,3,1,2. Every other duration, start,
selected neighbor and count is the same. Both overlap answers are
possible. The script checks this pair and enumerates 57,344 small
five-call tables, including ties.

## Try to remove the effect

- Out of 5,731 possible targets the original selection lost 186
  at the edges, 339 to the 30 s limit, 3,398 without intervening
  starts, seven to quality checks and 382 to close ties. We matched
  T-114’s 1,419 masks. A separate implementation reproduced both
  original counts. The earlier full-number check and the restricted
  test use the same observations.
- Pair each mask with the next mask’s M and N durations in its
  file, wrapping once. That made 20 mistakes in 398 decisions.
  Shifting backwards gave 17 in 394. Neither made a conflicting
  pair of deductions.
- Replace **each possible target separately** by 1 µs before
  numbering, keeping the measured quality flags. Of the original
  1,419 targets, 664 changed at least one label, 530 no longer
  qualified and three formerly excluded targets now did. The
  resulting 892 masks gave 315 decisions, 35 wrong against the
  original endings. These windows describe the placeholders.
- Copy the nearer B neighbor’s duration and cap it by the next
  same-number start with a 25 µs allowance. Imposing just the two
  original conclusions changed **nine** guesses. Mean absolute
  duration error fell from 154.86 to 154.14 ms. The saving ranged
  from 0.35 to 0.84 ms on omitting each file. Adding the count
  rule changed 27 guesses in total and gave 151.53 ms error.
  Clipping to a correct interval cannot increase absolute error.
  This is a mechanical example, not the T-114 model’s score.
- With the original earliest-closing greedy pass, 394 nonoverlapping
  windows remain. The first two tests settle 111, the count extension
  brings it to 216. Errors were 159.98, 159.40 and 158.14 ms.
- [Optional post-score check](masked_columns.py). Reconstruct the
  training scaling on 326 masks from [S01](../SOURCES.md#s01-dominica-dialogues)
  with [S19A](../SOURCES.md#s19a-retagged-deployment) role checks.
  Invert only the five relevant clipped columns at their least
  favorable endpoints. Two of 7,095 entries clipped, both on an
  abstention. All 397 conclusions survive. Using the count as
  well keeps the extra 302. Even this does **not** show that a
  linear model implemented these nonlinear comparisons.

For a blind reconstruction choose the mask before using its true
duration to define any context. For a listener forecast also require
independent caller assignments and exclude all later starts.
