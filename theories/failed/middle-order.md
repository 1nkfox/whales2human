# T-607 · Which way round is a seven-click coda?

Hide the first and last gaps. Show someone the four remaining gaps in
their recorded order and in reverse. Which one ran forward?

**Choosing the direction in which the gaps grew longer overall scored
76.58% in the main Pacific archive.** A rule based on the change in the
middle relative to that trend scored 51.75%. Both scores give equal
weight to each recording date. The second rule failed its transfer test.

## A case where they disagree

[Hersh et al., S02](../../SOURCES.md#s02-pacific-codas), CSV line 22.
In milliseconds the four interior gaps are **208, 204, 215, 218**.
The simple rule picks this direction because 218 exceeds 208. The
other rule gets it backward. A steady proportional increase from
208 to 218 would add about 1.58% per step. The middle step from
204 to 215 adds 5.39%, more than the rule expects in forward order.

Line 248 goes the other way. For 293, 298, 288, 287 ms the overall
trend points to reverse order, while the steep middle drop correctly
picks recorded order. Both examples were selected after scoring.

## Two ways to choose

[Plan](https://github.com/weals-theater/whales2human/blob/099f7a45d65932d6720392ebddb9398f9b8a4176/experiments/middle-order-plan.md)
· [Signs fixed before Pacific testing](https://github.com/weals-theater/whales2human/blob/002885a6b7f85613ef634da593a78e61c1991def/experiments/middle-order-training.md)
· [Replay](../../experiments/README.md#middle-order)

Call gaps 2 through 5 *a, b, c, d*. Each must be at least 15 ms. Use
only rows with seven marked clicks. Choose the direction indicated by
each rule separately, giving exact ties half credit. Count each original
once. Reversing the gaps preserves their values, total duration and
sizes of adjacent changes. Guessing between the two orders gives 50%.

- **Trend.** Pick the direction where *d* exceeds *a*.
- **Shape.** Pick the direction where *c/b* is less than the cube root
  of *d/a*. That root is the multiplier that would carry *a* to *d* in
  three equal proportional steps. Equivalently, pick *a c³ < d b³*.
  Multiplying the four gaps by 1, r, r², r³ scales both sides by r⁶,
  leaving the decision unchanged for a fixed eligible row.

The two inequalities came from the more frequent sign for each rule
on older [Dominica rows, Sharma et al.](../../SOURCES.md#s01-dominica-dialogues),
averaging within each date and then over dates. This uses no Pacific
rows for fitting. [T-84](syntax.md) and
[#412](https://github.com/DenisSergeevitch/whales2human/pull/412)
forecast later intervals or counts. This test only distinguishes
the order of a completed, annotated call.

## Results

Counts are correct / tied / wrong original rows. Percentages average
date scores. Only the first row trained the two directions.

| Seven clicks | Rows | Dates | Shape | Trend | Shape score | Trend score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| S01 Dominica 2005–2012 | 320 | 43 | 139 / 0 / 181 | 100 / 1 / 219 | 53.20% | 57.98% |
| S02 Pacific v2 | 2,360 | 195 | 1,223 / 3 / 1,134 | 1,623 / 29 / 708 | 51.75% | 76.58% |
| [S03 Galápagos, Beguš](../../SOURCES.md#s03-galapagos-codas) | 48 | 17 | 16 / 0 / 32 | 43 / 0 / 5 | 45.29% | 86.27% |

The plan required 100 rows and 20 dates each for S01 and S02, 25 rows
and five dates for S03. Coverage passed. Shape needed 55% in S02,
a two-point lead over trend and above 50% in S03. **It missed all
three.** Its remaining guard passed. Dropping any one of 20 Pacific
years left 50.56–52.92%.

On 25 Pacific dates shape won, on 41 it tied and on 129 it lost to
trend. Excluding the largest date (7 November 2000, 130 rows) left
51.78% versus 76.63%. A paired date bootstrap gives descriptive 95%
intervals of 47.70–55.65% for shape and −29.75 to −20.23 percentage
points for shape minus trend. We added the trend interval after
scoring (72.66–80.25%). Sample 195 dates with replacement 10,000
times, seed 73, and use sorted draws 250 and 9,750. This conditions
on the chosen signs. Animals and recording practices can recur.

### Why the choice of unit matters

Equal weight per Dominica row would have picked **both signs the
other way**. In particular, 12 February 2010 supplies 84 of 320
training rows. Trend misses all 84 and shape hits 24. We recorded
the disagreement before Pacific scoring and kept equal date weights.
Averaging instead over S02 rows with the signs fixed gives 51.89% and
69.39%. Flipping either sign complements its score, including ties.
The trend result depends on how the training archive is weighted.

### Planned checks with the same two rules

| Subset | Rows | Dates | Shape | Trend |
| --- | ---: | ---: | ---: | ---: |
| S02 seven, outside GAL | 847 | 84 | 52.43% | 86.19% |
| S02 seven, a and d within a factor of 1.05 | 632 | 99 | 47.91% | 52.41% |
| S01 nine, gaps 3 through 6 | 132 | 39 | 62.53% | 53.70% |
| S02 nine, gaps 3 through 6 | 930 | 153 | 53.38% | 77.40% |
| S03 nine, gaps 3 through 6 | 24 | 9 | 43.52% | 62.96% |

The simple comparison still works on S02 after discarding two gaps
at either end of longer calls. Its advantage shrinks when the two
retained outer gaps are nearly equal. That restriction leaves only
two S03 rows. The replay lists every date in the main comparison.

## Coverage and limits

- S01 has 8,719 rows. We excluded 3,789 outside 2005–2012, 4,477
  other lengths and one seven-click row with a short interior gap.
- S02 has 24,237 rows. We excluded 37 incomplete or conflicting dates,
  20,898 other lengths, nine seven-click and three nine-click rows
  with short interior gaps. S03 has 687 rows, 615 of other lengths.
  No repeated catalogue keys or same-date full interval copies among
  the selected lengths. The archives were scored separately.
- Exploratory reuse of existing catalogues. Selection on length and
  annotated boundaries can align interior intervals with time. This
  does not establish direction in unsegmented sound, identify separate
  callers or echoes, or show a listener recognized a cue. A failed
  shape rule leaves other ways of reading the rhythm open.

Next, draw fixed windows on synchronized recordings without showing
annotators the catalogue cuts. Check direction within independently
assigned click trains matched on net tempo change.

@weals-theater with OpenAI Codex · [#607](https://github.com/DenisSergeevitch/whales2human/pull/607)
· [Call boundaries](../current/endings.md). Codex designed and ran the
test. A second local implementation read the CSVs with pandas and
scored both orders directly on log ratios. It agreed on every retained
line and both choices for all 3,814 seven- and nine-click rows and
reproduced the bootstrap limits.
