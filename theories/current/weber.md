# T-1427 · Does Weber's law hold for the timing of a sperm whale?

**Open, because the marks are about as uncertain as the whales.** People and many animals time an interval with an error in proportion to its length. In even sperm whale calls the gaps scatter by about 7 ms around the speed of the call, or 3.4% of a gap in the Pacific. Marking the clicks alone would give about 5 ms. How the whale's own error grows with the gap depends on how much of this we take away.

One thing is usable now: **in these tables the scatter is closer to a fixed number of milliseconds than to a fixed percentage.**

2026-12-22 · exploratory · @boris-timofeenko · [#1427](https://github.com/DenisSergeevitch/whales2human/pull/1427) · [Plan](../../experiments/weber/plan.md) frozen in [2ec9651](https://github.com/boris-timofeenko/whales2human/commit/2ec9651a7ad68bb4c1fc46a43adc5e9692276610) before any scatter was compared with a gap · [Output](../../experiments/weber/results/)

## The question in one number

**beta** is the slope of ln(error in ms) on ln(gap in ms). An inner timer that follows Weber's law gives 1. A process that counts random pulses gives 0.5. A pure motor error gives 0. We took even calls of 5 to 10 clicks, so that the place of a gap in a rhythm is not mixed up with its length, and removed the speed of each call and any steady slowing.

| | Pacific: 181 groups, 63 dates, 6,391 calls | Dominica: 30 groups, 24 dates, 1,288 calls |
| --- | --- | --- |
| Gaps | 81 to 366 ms | 77 to 326 ms |
| Typical error | 6.7 ms, 3.4% | 8.8 ms, 6.0% |
| beta, marking error removed (**verdict**) | +0.71 (−0.37 to +1.25), open | +0.58 (+0.15 to +0.90), counter |
| beta as marked | +0.26 (−0.14 to +0.44) | +0.28 (+0.08 to +0.40) |
| beta within a group, faster against slower calls | +0.04 (−0.21 to +0.42) | −0.42 (−1.12 to +0.82) |

The plan asked for the same verdict in both seas and from the comparison within groups. It is **open**. Without the clan with the most calls beta becomes +1.12 in the Pacific and +0.72 off Dominica, again with wide intervals. A second program, which uses differences of neighboring gaps and pairs of groups, gives +0.22 and +0.15 as marked.

## Why it is open

In simulations with the real groups the method names the right story in 60 to 87% of sets and a wrong one in at most 5%. So it could have answered, if the errors were the whale's own. The error of a mark is taken as 2.8 ms from calls marked on two tags off Dominica ([T-1374](inner-clock.md)). It is not known for the Pacific. Removing it moves beta from 0.26 to 0.71, across the whole question.

## What to do with it

- **Give a forecast of the next click a tolerance in milliseconds, not in percent**, when it is scored on these tables. For even calls 7 to 9 ms is one standard error around the speed of the call. As marked, Weber's law with beta = 1 is excluded in both seas.
- Do not read that as a fact about whales. It is a fact about whales and marks together.
- 3.4% is an upper limit for the unsteadiness of Pacific whales in even calls. It includes the marks.

**Next decisive test.** Mark the clicks of even calls again from sound, to a tenth of a millisecond, for slow and fast calls. With marks that good, 200 calls across gaps of 80 to 350 ms should separate 0, 0.5 and 1.

## Limits

One marking error is used for all gaps and seas. Fast calls may be marked less precisely, because clicks and their pulses crowd together, and this would lower beta. Groups mix whales. Many catalogue gaps are rounded to 1 ms, which adds .3 to .4 ms. All catalogues have served other questions here.
