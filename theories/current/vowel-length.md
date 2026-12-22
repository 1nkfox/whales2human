# T-NNNN · Does the coda "vowel" set the length of the call?

**The planned test is inconclusive, by a hair. A length difference between the two "vowels" exists, but inside a bout it is about 0.05 s, not the published 0.13 s. Where a whale changes vowel from one coda to the next, length moves by only about 0.02 s.** The two do go together over longer stretches of calling. Depth does not explain that link.

2026-12-22 · exploratory, on reused recordings of four whales · @solucas1 with Claude Code · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · [Plan](../../experiments/vowel-length-plan.md) and [program](../../experiments/vowel_length.py) committed before the score (9e0fd145d) · [Output](../../experiments/vowel-length-output.txt) · [Replay](../../experiments/README.md#t-NNNN-vowel-length)

## The question

[Beguš et al. 2026](https://doi.org/10.1098/rspb.2025.2994) call a coda `a` if its clicks have one spectral peak and `i` if they have two. On 628 `1+1+3` codas of four tagged whales, `i` was 0.13 s shorter than `a`. They compare this with human vowels, some of which are longer by nature. They also report that `i` comes in a short and a long form, like short and long vowels in Hungarian.

Their model knows which whale called. It does not know the day, the bout or the depth. If length belongs to the vowel, two neighbouring codas with different vowels should differ by about 0.13 s. If length belongs to the stretch of calling, they should not.

We read the [preprint](https://doi.org/10.1101/2025.06.09.658556). The journal version was closed to us and may differ.

## Result

Our rerun gives the published numbers: 628 codas, −0.132 s, t = −6.84, and all eight dip values of their Table 3.

| `i` minus `a`, same whale | Difference | 95% interval | Data |
| --- | ---: | ---: | --- |
| Published model, whole days | −0.132 s | | 628 codas |
| **Inside a bout (planned test)** | **−0.050 s** | **−0.101 to +0.000** | 227 codas, 25 bouts |
| Between neighbours where the vowel changes | −0.017 s | −0.035 to +0.001 | 34 changes, 21 bouts |

The planned rule asked for p < .05 and an interval below zero. The first held (p = .003, labels rotated inside each bout). The second missed at the fourth decimal, so the verdict reads **inconclusive**. Both intervals exclude −0.132. The neighbour averages were a planned check. Their joint interval was added after the score, with p = .0002 for the difference from zero.

**The answer depends on what counts as one bout.** The authors end a bout after 10 s of silence. With 60 s the difference is −0.114 s (−0.188 to −0.040), close to the published one. The time between the two codas shows why (added after the score, no intervals):

| Time between an `a` and an `i` of one whale | Mean difference | Pairs |
| --- | ---: | ---: |
| under 10 s | −0.016 s | 75 |
| 10 to 60 s | −0.095 s | 704 |
| 1 to 10 min | −0.185 s | 2,084 |
| 10 to 60 min | −0.130 s | 9,633 |

So the vowel can change within one step, while length follows over tens of seconds or belongs to something slower. Bouts account for 83% of the spread in length.

## Two lengths of `i`

We asked whether codas that come in bouts of similar length could fake two lengths.

- **ATWOOD and FORK: the two lengths hold.** One length per whale, varying from bout to bout, gives such a dip in under 0.1% and in 0.2 to 1% of simulations. This supports the authors.
- **TBB: cannot be judged.** All eight short `i` come from one tag day and all seven long ones from another.
- **PINCHY:** no second length, as published.

The length rarely changes from call to call. Of 223 neighbouring pairs of `i`, 9 pair a short one with a long one (5 of 103, 2 of 70, 2 of 39, 0 of 11). Shuffled, it would be about 107. A whale stays with one length for a while. The vowel is nearly as persistent: it changes in 34 of 517 neighbouring pairs.

## What we tried against this

- **Depth.** [T-345](ship-noise-vowel-audit.md) showed that `a` is common at depth. Above 20 m alone the published model still gives −0.130 s (t = −4.67, 449 codas). Depth is not the reason.
- **Runs of similar calls.** Labels rotated over a whole day pass |t| > 2 in 11.8% of 2,000 draws, but never reach 6.84. The link over a day is not an accident of runs.
- **One whale.** Leaving out each whale in turn gives −0.038 to −0.063 s inside a bout. Without FORK or without PINCHY it is no longer distinguishable from zero.
- **Uncertain labels.** Where the automatic class agrees, the difference inside a bout is larger, −0.077 s (−0.143 to −0.011), which passes the planned rule and allows the published size. At the change itself it stays small, −0.021 s (−0.054 to +0.013, 12 changes).
- **Days.** The slope is negative for all four whales, but not on all days. For FORK on 19 March 2015 `i` was 0.083 s longer than `a`. ATWOOD and PINCHY each have one tag day, so the paper's baseline length per whale cannot be told from a length per day.
- **Second program.** Written separately, it returns the same estimates, intervals and dips.

## What it does not show

- It does not show that the vowel has no effect on length. A whale may hold a tempo and drift slowly towards a length that suits the new vowel. In 11 changes with three or more codas on both sides, length moved by +0.003 s before the change (−0.016 to +0.022) and −0.016 s after it (−0.066 to +0.034). That is too few to say which moves first.
- It says nothing about intention or meaning, for or against.
- These are four whales of one clan and eight tag days. The vowel labels come from one team.

## What would decide it

Runs of at least five codas before and after a change of vowel, on new tags. If length starts to move before the vowel, something slower drives both. If it moves only after, the vowel pulls it.
