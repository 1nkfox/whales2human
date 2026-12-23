# Plan · Does the shared tempo survive when the two voices must be two whales?

Owner @maxim-k with Claude Code. Written before any tempo distance was computed by us.
**Exploratory**: every recording has been scored in this repository before.

## Closest result, shared encounters, distinguishing observation

[T-1866](../../theories/current/tempo-agreement-scale.md) and its follow-up
[#2068](https://github.com/DenisSergeevitch/whales2human/pull/2068) found that codas under
**different caller labels** are closer in tempo when they lie within 5 s (15 s in #2068) than when they lie
over 15 s apart in the same exchange. We share **all** their encounters (S19A and S01, the same Dominica
tags of 2014–2016). Both pages leave one rival open: *one whale credited with two labels* would give the
same closeness with no second animal. The observation that separates the two: **the same step, counted only
where the two codas cannot come from one whale.** If split or wrong labels make the step, it vanishes there.
If two animals vary together, it stays.

This tests a different explanation on known encounters. It is not a replication. It does not test whether one
whale answers the other: shared drift, activity and setting remain open whatever the result.

## What we had seen before writing this

- The published numbers of T-1866 and #2068.
- From S19A, counts only: rows, pulse-interval coverage and spread, distances in pulse interval, number of
  overlapping codas. No tempo was compared.

## Data

- **Primary: S19A**, `dswp-2014-2016-retagged-maor-2025.csv`,
  SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`. It alone lists pulse intervals.
- **Secondary: S01**, `sperm-whale-dialogues.csv`,
  SHA-256 `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2`. Overlap certificate only.
  Same recordings, so it is a check on table handling and not a second sample.

**Rows.** Keep `TsTo` and `nClicks` numeric, `nClicks` ≥ 3, all `nClicks − 1` gaps ≥ 15 ms, `Whale` not empty or
`NA`. **Day** = tag name without its last letter (S01: `sw` + digits of `REC`). **Exchange** = (`Tag`, `Bout`),
in S01 `REC`. **Copies on two tags:** rows are read in file order; a row is dropped if an earlier kept row of the same day and
click count on *another* tag has every gap within 2 ms. One copy stays.

**Tempo.** `z` = ln(mean gap) minus the mean of ln(mean gap) over all kept rows of the same kind. Kind =
(click count, which gaps exceed 1.5 × the coda's median gap). This is T-1866's measure.

**Echoes.** A pair of codas in one exchange with equal click count, every gap within 5 ms and starts within 3 s is a
possible echo or double entry. It is left out of every arm and counted.

## The step

For coda `i` and each other label `w` in its exchange:

- near = codas of `w` with 0 < t(i) − t(j) ≤ 15 s; far = codas of `w` with |t(i) − t(j)| > 15 s.
- If both sets are non-empty, `step(i, w)` = mean |z(i) − z(j)| over far − the same over near.

Near and far come from the **same label**, so who is compared does not change with distance (a fault noted
in the review of #1866). Average over `w` within a coda, codas within a day, days equally. Positive = closer when near.
15 s is #2068's window. We also print 5 s.

## Arms

| Arm | Pairs that count, near and far alike |
| --- | --- |
| `ALL` | Every pair of different labels |
| **`OVERLAP`** | The two labels have at least one pair of codas in this exchange that run at the same time: at least two clicks of each lie between the first and last click of the other, and the pair is not a copy (equal count, gaps within 5 ms). One whale does not make two codas at once. This rules out one whale carrying both labels throughout |
| **`SIZE`** | The two *codas themselves* differ in median pulse interval by ≥ 0.3 ms, the smaller is ≥ 0.6 of the larger (to avoid half-interval readings), and each has a range of pulse intervals within the coda ≤ 0.15 ms. This also guards against single wrong labels. S19A only |
| `BOTH` | `OVERLAP` and `SIZE` |
| `SUSPECT` | The labels never overlap as above, both codas pass the 0.15 ms quality limit and differ by < 0.1 ms. One whale under two labels would sit here |

## Score and chance

- **95% interval:** 1,999 bootstrap draws of whole days, percentile.
- **p:** within every exchange, the `z` values of each label are rotated along that label's own sequence of codas by a random
  number of places, zero allowed. Times and arm membership stay. One-sided p = (1 + draws ≥ observed) / (1,999 + 1).
- Leave out each day; days above zero; codas counted equally.
- Seed 1866. A day counts in an arm if it has at least one scored coda; the number is printed.

## Decision, S19A, 15 s

`ALL` must first be above zero (interval and p ≤ .05). Otherwise: **no step to explain**, stop.

- **Labels do not explain it:** `OVERLAP` and `SIZE` both have an interval above zero and p ≤ .05.
- **Labels may explain it:** in both arms the point value is ≤ one third of `ALL`, and the upper end of the interval lies below `ALL`.
- **Undecided:** anything else, including one arm passing alone. We then say which.

`BOTH`, `SUSPECT`, S01 and the 5 s window are reported and do not decide.

## Controls, run before the real arms are scored

1. **Planted split.** Each label with ≥ 6 codas in an exchange is cut at random, coda by coda, into two false labels, 200 times.
   Only false pairs are scored. This is one whale twice, by construction, apart from existing label errors. It gives (a) the step
   a split makes, `W`, and (b) the share of false pairs that slip through `OVERLAP` and `SIZE`. If more than 10% of false near
   pairs pass a certificate, that arm is not a certificate and cannot decide.
2. **How much splitting is needed.** `ALL` / `W` is the share of near pairs that would have to be one whale.
   Compare with the ceiling of 9.7% wrong labels that [T-1232](../../theories/current/wrong-labels.md) gets from overlaps.
3. **Power.** 200 made worlds: every label's `z` rotated as above, then a shared part added to all labels of an exchange, a random walk
   smoothed over about 10 s, with its size set so that `ALL` rises on average by .04, the size reported in #2068. Report how often each arm passes.
   The same with no shared part gives false alarms.
   If the joint rule passes in under 50%, a miss will be called undecided and not evidence for split labels.

## What this cannot show

Different animals are certified, their names are not. A step in the certified arms may be shared drift, shared
activity, one whale following the other, or both following a third. A choice of overlapping pairs also selects whales
that call together, so the size of the step there is not that of all pairs. Annotation gaps are not silence.

A second program that shares no code will recount `ALL`, `OVERLAP` and `SIZE` from this text.

## Notes added on 23 December 2026, before any score

Rules the text above left open, settled while writing the program. No arm had been scored.

1. **Exchange without a number.** If `Bout` is empty the exchange is `REC`, as in T-1866.
2. **Pulse interval of a coda.** The values above zero among `IPI1` to `IPI40`. A coda needs at least three. Its pulse interval is
   their median, its range is largest minus smallest. A coda with fewer than three fails the 0.15 ms quality limit.
3. **Small days.** A day counts in an arm if it has at least **10** scored codas there. The review of #1866 showed one day with
   7 codas moving the day-equal mean by .037. The value over all days with at least one coda is printed beside it and does not decide.
4. **Bootstrap** draws days from the days that count in that arm.
5. **Planted split, which labels.** A split is one whale twice only if the label was one whale. The wearer's label (`Focal` = 1) is the
   best supported. The 10% limit on false pairs that pass a certificate is read on wearer labels. All labels are printed beside it.
   A wearer's label never overlaps itself, so this control can say nothing against `OVERLAP`; its weak point is single wrong
   labels inside a certified pair, which `SIZE` and `BOTH` cover.
6. **Echo guard, reported only.** Every arm is also printed with near pairs limited to 1 s < t(i) − t(j) ≤ 15 s. An echo with one
   click missed would pass the copy screen and lies well within a second.
7. **Smoothed walk in the power worlds.** A Gaussian series over the coda times of an exchange with correlation exp(−|Δt| / 10 s),
   one draw per exchange, added to every label. Its size is set on 30 worlds so that `ALL` rises by .04 on average.
8. **Draws in the made worlds.** 199 rotations and 199 bootstrap draws per world, to keep the run short. The real score uses 1,999.
9. **Program.** The scorer uses NumPy. The recount uses the standard library only and shares no code with it.
