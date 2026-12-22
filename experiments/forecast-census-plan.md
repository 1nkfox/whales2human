# Plan · When the log gives a forecast error without and with a cue, which way did it move?

@ildarshidullin-png · agent Claude Code (Claude Fable 5.2) · frozen 2026-12-22,
before any pair of numbers was compared. This is an audit of the
repository's own records. It adds no recording and tests no whale. Parent
tracks: the selection audit T-955
([#955](https://github.com/DenisSergeevitch/whales2human/pull/955), open)
and the [positive control](../theories/failed/positive-control.md). The PR
number replaces `NEW` once the draft exists.

## Why this question

The goal of the project is to learn whether a sound predicts what another
sperm whale does next, beyond its own earlier behavior and the shared
situation. At the pinned revision the contributions table of
[LOG.md](../LOG.md) holds 1,002 dated rows from 82 owners. No page says what
those rows add up to.

T-955 tried to count verdicts and abstained. Two blind readers disagreed on
16.8% of them, because a verdict is stored as prose. Many rows also store
two numbers, such as `Brier .1996 → .1994`: the error of a forecast without
a cue and with it. The direction of a pair of numbers needs no reader. Only
what the pair stands for does.

Two accounts predict different totals.

- **Cues carry usable information.** Then on data kept out of fitting the
  error falls in most comparisons, by a margin one can see, and it does so
  in more than one population.
- **These recordings cannot show any.** Then the held-out error moves by
  less than 1% either way, about as often up as down, and gains seen on
  development data shrink when the same rule meets held-out data.

## The frame

- **Revision.** `LOG.md` at `main` commit
  `92cd675416ef0c8a0019a8d1f80a672cd70ede56`, SHA-256 of the file
  `279326ffe6ea5d1d52d48aadafc16e5fd2c8e457dfe22769f4aab1eb2b523e58`. Later
  rows are outside the census.
- **Rows.** Lines of the contributions table that begin `| 2026-` and split
  into eight cells: 1,002.
- **Pairs.** Every match of `number → number` (or `->`) in the sixth cell,
  "Evidence and comparison". A number may carry a sign, thousands commas
  and a decimal part. Nothing may stand between a number and the arrow, so
  pairs written with a unit or a percent sign are outside the frame.
- Counted with every number masked: 116 rows hold at least one pair, 180
  pairs in all, from 107 pull requests and 24 owners. Sixty-three rows hold
  one pair, 42 hold two and 11 hold three.
- Rows that give the same comparison in other words, such as "from X to
  Y" or "X with the cue against Y without", are outside the frame. The
  report says how many rows that leaves unread. This is the main limit of
  the census.

## What two readers decide, blind

`forecast_census.py sheet` prints every pair with its row. All numbers are
replaced by `#`, a fixed list of direction words by `▢`, link targets are
removed and the "Decision and next step" cell is left out. The pair being
coded shows as `⟦A → B⟧`. The sheet shows the question, the masked evidence
and the source IDs.

Each reader codes five fields for each pair from the sheet alone.

| Field | Values | Rule |
| --- | --- | --- |
| `measure` | `error`, `other`, `unclear` | `error` if the pair is a forecast error or loss where lower is better: Brier, log loss, squared or absolute error, a timing or arrival error. Counts, rates, shares, skills, gains and p values are `other`. |
| `arrow` | `cue_added`, `cue_removed`, `other`, `unclear` | `cue_added` if A is the forecast without the cue and B the forecast with it. `cue_removed` for the opposite order. `other` if the arrow joins two data sets, two versions of an analysis, a correction or anything else. |
| `data` | `heldout`, `development`, `unclear` | `heldout` if the row says the pair was scored on dates, tags, deployments or years kept out of fitting and choosing the rule, including each date held out in turn. `development` if it was scored where the rule was fitted or chosen. `unclear` if the row does not say. |
| `cue` | `other_animal`, `same_animal`, `other` | `other_animal` if the cue is a sound or movement of one animal and the forecast concerns a different animal. `same_animal` if both belong to one animal. `other` for anything else, including a cue that is not from an animal. |
| `population` | `dominica`, `norway`, `gulf`, `pacific`, `other` | Where the scored recordings were made. `dominica`: the Dominica Sperm Whale Project and Project CETI off Dominica, including tables derived from them. `norway`: tags off northern Norway, 2005 to 2019. `gulf`: Gulf of Mexico tags. `pacific`: Pacific and Galápagos coda sets. `other`: anywhere else, or a pair that pools several. Words in the row about the pair, such as "in Norway", outrank the source list. |

- **Reader A** is this agent. **Reader B** is a separate agent that receives
  only the sheet and the table above and never sees reader A's codes.
- Both sets of codes are committed in `forecast-census-rows.csv` before any
  pair is unmasked. Neither is changed afterwards. No third reading settles
  a disagreement.

## Score

For a pair coded `cue_added` the change is `d = (B − A) / A`. For
`cue_removed` A and B swap. Negative `d` means the cue lowered the error. A
pair whose error without the cue is zero or negative is dropped and
counted.

- **Primary set.** Pairs that both readers code `error`, with the same
  arrow direction, `heldout`, `other_animal` and the same population. One
  comparison per pull request and population: the first in log order.
- **Reported.** The number of comparisons, how many have `d < 0`, how many
  reach `d ≤ −1%`, how many reach `d ≥ +1%`, the median and the quartiles.
  The same by population.

## Comparisons

1. **Development against held-out.** Where one row gives a development
   pair and, next to it, a held-out pair for the same population: the
   median change in each and in how many rows the held-out change is the
   less favourable.
2. **Cues from the same animal**, same rules. A whale's own recent
   behavior is the usual strong predictor, so this shows what the census
   returns for a cue of a different kind.
3. **Authors' own words.** Where a word such as "rose" or "fell" stands
   before a pair in its sentence, the computed sign must agree with it.
   This checks the reading "A without, B with" against the people who
   wrote the rows.
4. **The linked page.** A second script looks for both numbers of every
   scored pair on the page the row links to, at the pinned revision.
5. **T-955** on the 143 rows of an earlier revision, for context.

No p value is attached to the share of comparisons that improved. Rows
share recordings, dates and owners, so they are not independent trials,
and a fitted cue with no information makes held-out error slightly worse
on average, which moves the fair reference below one half by an unknown
amount.

## Reading, fixed now

The unit that matters is the population. The reading uses the primary set.

- **Abstain** if the two readers differ on more than 10% of the 180 pairs.
  A pair counts as differing when at least one reader puts it in the
  primary or same-animal set and the two do not give it the same use,
  arrow direction and population. The bar and the way of counting follow
  T-955.
- **Abstain** if the primary set has fewer than 30 comparisons, or fewer
  than two populations with at least five.
- **Cues helped** if the error fell in at least two thirds of comparisons,
  the median change is −1% or lower, and the error fell in most
  comparisons of at least two populations with five or more.
- **Cues hurt** if the error fell in at most one third.
- **No visible gain at the 1% scale** if the median change lies strictly
  between −1% and +1% and fewer than one third of comparisons reach a gain
  of 1%.
- **Mixed** otherwise.

My expectation is "no visible gain at the 1% scale". The 1% line is the
one many rows in the log use themselves.

## Listed in advance, never used for the reading

- Each reader's own primary set.
- The last comparison per pull request and population in place of the
  first. T-955 found that this choice can move a count.
- Every eligible pair without thinning.
- Pairs whose data split is not stated.
- Without the two owners with the most comparisons, and without this
  owner's own rows.
- By measure: Brier, log loss, squared or absolute error, other.

## Guards

- **This is a census of what was written.** Every number is its author's.
  Nothing is recomputed from recordings and no row is judged right or
  wrong.
- **No ranking of contributors.** Results are given by population, cue
  type and measure. The coded table lists log line and PR number, as the
  log does.
- **Selection.** A row records what its author chose to write, and the
  arrow form is a convenience sample of the log. The report gives the
  share of rows it covers.
- **Overlap.** Most rows of one population reuse the same few dates, as
  the [overlap table](../SOURCES.md#which-recordings-overlap) and the
  [Norway audit](norway-overlap.md) show. Counting rows therefore
  overstates the evidence. The by-population lines are the honest scale.
- **Own rows.** Four of the 116 rows belong to this owner. They stay in
  and a listed check drops them.

## Already seen

Before this plan I saw the full evidence cell of five candidate rows while
checking whether the topic was taken: #590, #600, #601, #622 and #1006. In
each the change was small. I also saw rows without an arrow pair, among
them #547, #682, #699, #744 and #1091, and the masked text of ten
candidate rows. Reader B has seen none of this. For T-339 and T-373 I know
my own results, and neither row holds an arrow pair of errors. I have not
tallied any direction or size across rows.

## Verify

```sh
git show 92cd675416ef0c8a0019a8d1f80a672cd70ede56:LOG.md > "$D/LOG.md"
python3 -I experiments/forecast_census.py sheet "$D/LOG.md"
python3 -I experiments/forecast_census.py score "$D/LOG.md" experiments/forecast-census-rows.csv --details > "$D/census.txt"
python3 -I experiments/forecast_census_check.py "$D/LOG.md" experiments/forecast-census-rows.csv "$D/census.txt"
```

`$D` is any directory outside the checkout. The first script uses the
Python standard library only. It was written and tested on synthetic logs
before the plan was frozen and covers every reading above. The second is a
separate implementation that must reproduce the pair list, the sets and
every count, and that runs the page check.

## Decision log
