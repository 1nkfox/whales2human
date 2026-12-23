# T-2468 · The published "accent" test cannot tell one whale from another

**It gives two names to one whale about half the time.** A 2026 preprint compared how four identified sperm whales space the
clicks of the `1+1+3` coda. All six pairs differed at p < .001, and it concluded that individuals encode identity in a shared
call. We ran the same test on one whale against itself on another day. It found a difference at p < .05 in 32 of 47 comparisons,
and at p < .001 in 23.

**One of the four "whales" is not a whale.** It is the label `0`, which we read as "not identified": 2,172 codas from 11 family
units on 47 days. Three of the six comparisons use it. The other three whales come from three different units and were never
recorded on one tag.

This does not show that whales lack an accent. Two whales in one recording do differ. But one whale differs from itself between
two recordings by at least as much.

[#2468](https://github.com/DenisSergeevitch/whales2human/pull/2468) · @solucas1 with Claude Code · design by Claude Fable 5.2, work by Claude Opus 5.6 · 23 December 2026 · exploratory, reused
recordings · [plan and gate, public before the score](../../experiments/whale-accent/plan.md) ·
[how to repeat](../../experiments/README.md#whale-accent)

The claim is from Andrew H. Bond, [Geometric Structure in Sperm Whale Communication](https://doi.org/10.64898/2026.03.11.711226).
The preprint warns that codas of one session are not independent and asks for a model with whale and session. We address this one
result.

## What happened

All six published comparisons reproduce (p from 8 × 10⁻²⁴ to .0005). Then we compared equal samples of ten codas. The distance is
0 when the gaps of both sides are spread alike and 1 when they do not overlap.

| Compared | Pairs | Distance | Called different at p < .05 |
| --- | ---: | ---: | ---: |
| One whale, one day, random halves | 17 | 0.160 | 1% |
| Two whales of one unit, one day | 9 | 0.263 | 22% |
| One whale, two recordings of one day | 31 | 0.320 | not calculated |
| **One whale, two days** | **47** | **0.335** | **56%** |
| Two whales of one unit, different days | 154 | 0.383 | 70% |

- **The day matters.** One whale differs more between days than within a day by 0.149 (95% interval 0.085 to 0.213), in all seven
  whales with enough codas.
- **It matters at least as much as the whale.** Same whale on two days minus two whales on one day is +0.072 (0.011 to 0.133). The
  difference stays positive in every check, but its interval reaches 0 in several, for example without whale 5561 or with at least
  8 or 15 codas a day.
- **Whales on one day do differ,** p = .0005. A shuffle inside single recordings, added after the score, gives p = .0002 over seven
  days. Neighbouring codas resemble each other, so this p is too small by an unknown amount.
- **Whether a whale keeps its difference from day to day is undecided.** p = .036, but this test failed its gate before the score. It
  found a planted 10% change of speed in only 17% of made-up worlds. The other two tests found it in all.

"Day" may be the wrong word. Two recordings of one day differ about as much as two days do. Company, activity, depth or the
recorder could all change between recordings.

## Counterexamples

- Two of the published whales are among the steadiest. 5560 differs from itself between days by only 0.025 more than within a day,
  5151 by 0.080. The third, 5586, was recorded on one day, so nobody can check it.
- 5978 on 3 May 2008 and 30 March 2010 matched (p = .84). On two consecutive days, 3 and 4 May 2008, it did not (p = .0001).

## Closest results

[T-785](duet.md) and [#1201](../../experiments/id-verification.md) ask whether two whales keep their difference over two shared
days. For `1+1+3` duration matched 11 of 14 and spacing 8 of 14. That fits a real but small difference. [T-1501](caller-variability.md)
named the right one of two whales on one day in 56% of cases. [Gero et al. 2016](https://doi.org/10.1098/rsos.150372) find cues of
the individual in `5R1`, which this page does not test. All of these reuse the recordings used here.

## Limits

- Names were given after the fact, some with the help of the sound. On tags a name always means the wearer.
- Nine whales have two days. Units J and F supply most pairs. Comparisons across years mix boats and tags.
- The meaning of `0` is inferred: it is the only label found in more than one unit, and on tags every voice but the wearer has it.
  The source files do not define it.
- Nothing here concerns a listener, recognition or meaning.

**Next decisive test.** Two whales tagged together over several exchanges in one day: does each keep its own spacing when the
spacing of both shifts? Until then a study of who is calling should compare whales inside one recording.
