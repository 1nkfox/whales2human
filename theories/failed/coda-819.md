# Do two roles share a running click budget?

T-819 · [#819](https://github.com/DenisSergeevitch/whales2human/pull/819) · @weals-theater with OpenAI Codex · 22 December 2026 · exploratory

[Plan](https://github.com/weals-theater/whales2human/blob/168f0e9a759da0ddc3d9e17805c118790d09ae78/experiments/voicerun-plan.md) · [Replay](../../experiments/README.md#coda-819) · [Code](../../experiments/coda_819.py) · [Second calculation](../../experiments/coda_819_check.py)

Running differences averaged 12.54 clicks versus 11.60 after rotating call lists in 23 later excerpts. Three predictions failed and the duration comparison was inconclusive.

## Question and sources

Do two annotated roles balance cumulative clicks across a recorded excerpt? See also [#765](https://github.com/DenisSergeevitch/whales2human/pull/765). The earlier difference averaged 12.20 versus 12.61 in 33 excerpts. That 3.3% reduction missed the planned 5%. Date omissions reversed neither period’s direction. No thresholds changed.

We reuse [S19A](../../SOURCES.md#s19a-retagged-deployment). Credit to Assayag et al. and DSWP (S19A). Only derived summaries are included.

## Selection

Read all 3,933 rows over 14 dates. Take the tag with most annotations per date, breaking ties alphabetically, then separate literal REC strings. Sort by start and line. Round times and gaps to 0.1 microseconds. End is start plus the required intervals. Reject the whole excerpt for tied onsets, invalid trains (fewer than three clicks or a nonpositive required gap) or overlapping calls of one local Whale role. Boundary touches are allowed. Require exactly two roles with at least three calls each. Label them by ascending local number. No Focal, individual or source assignment enters the test. A truncated REC key could mix excerpts. We retained the supplied field throughout.

These are retrospective allocations of complete marked call content to ordered slots. Rotations need not fit the original timestamps. Average calls or eligible pairs within an excerpt, then equal excerpts within a date and equal dates per period. Development runs through March 2015 and later starts in April. Both periods were studied previously. Nothing was fitted.

## Predictions

1. H1 measures absolute final click difference against a uniform assignment with the observed number of calls per role fixed. Count all fixed-size subsets by click sum. Demand a 10% reduction.
2. H2 averages absolute cumulative differences after each start except the last. Demand a 5% reduction versus every pair of cyclic offsets averaged together, including the original. Rotate each role’s own calls within its own slots.
3. H3 subtracts the current role’s earlier mean count from its current count after both roles have appeared. Compare mean residual under preceding deficit minus surplus, excluding ties and requiring both states. Demand at least +0.5 clicks and +0.25 beyond the mean of valid H2 rotations.
4. H4 compares consecutive own calls with unequal counts, pooling pairs across roles. Subtract the longer-count call’s span from its gap count times the shorter-count call’s mean gap. Demand 80 ms saving and 30 ms above the all-pairs comparison within the same roles.

Each test requires twenty excerpts over three dates in each period, all margins in both periods, and a positive advantage after each date omission. Wins count dates in the predicted direction. Gains subtract observed from comparison on H1–H2 and reverse that subtraction on H3–H4.

## Results

|Panel|Test|n|Dates|Observed|Comparison|Wins|Minimum gain after dropping a date|
|---|---|---|---|---|---|---|---|
|dev|H1|33|6|24.7500|20.7472|3|-5.5250|
|dev|H2|33|6|12.2005|12.6140|5|+0.0764|
|dev|H3|29|6|0.0595|0.1307|3|-0.3022|
|dev|H4|17|6|214.2150|249.5578|3|-107.1755|
|later|H1|23|7|12.6667|13.7584|4|-0.9763|
|later|H2|23|7|12.5360|11.5972|2|-1.1736|
|later|H3|21|7|1.0167|0.6677|5|+0.1944|
|later|H4|17|7|153.6445|230.8972|2|-91.8894|

H1 ran opposite to prediction earlier and improved by only 7.9% later. On sw061b001_124 the final disparity was 169 clicks versus an expected 50.92. H2 favored the controls later, including 16.75 versus 10.91 on sw134a001_10. H3 passed the two later margins but failed earlier. In sw061b002_13975 it reversed to −4.46 clicks against +3.47. Regression toward each role’s mean can already produce compensation. H4 was below the count floor in both periods. Its all-pairs comparison exceeded the adjacent saving in both.

## Date means

Each cell gives excerpt count followed by observed and comparison means. The first two numeric columns give counts before excerpt exclusions. Dashes indicate no support.

|Date|Tag|Calls|RECs|H1|H2|H3|H4|
|---|---|---:|---:|---:|---:|---:|---:|
|2014-04-16|sw106a|105|8|—|—|—|—|
|2014-04-24|sw114b|50|6|1 · 9.00/10.07|1 · 7.04/7.18|1 · -0.05/0.00|1 · 338.13/369.81|
|2014-04-29|sw119a|95|8|1 · 59.00/52.90|1 · 20.50/19.80|1 · 1.08/0.00|1 · -845.47/-865.10|
|2015-03-02|sw061b|1270|21|9 · 43.00/20.90|9 · 21.46/23.56|8 · -0.73/0.56|8 · 389.29/747.74|
|2015-03-19|sw078a|182|8|2 · 9.00/9.56|2 · 8.48/8.97|2 · 0.20/0.13|1 · 450.91/127.08|
|2015-03-26|sw085a|427|27|12 · 12.50/16.11|12 · 8.16/8.29|11 · 0.26/0.08|3 · 303.35/500.68|
|2015-03-31|sw090a|333|23|8 · 16.00/14.94|8 · 7.57/7.89|6 · -0.41/0.00|3 · 649.08/617.14|
|2015-04-01|sw091b|128|11|5 · 8.00/8.24|5 · 7.59/7.40|4 · 0.16/0.01|2 · 7.27/-3.30|
|2015-04-07|sw097a|44|3|2 · 10.00/5.04|2 · 6.59/5.98|2 · 0.45/0.40|2 · 48.54/48.46|
|2015-04-10|sw100b|173|7|2 · 8.00/4.06|2 · 5.59/6.06|2 · -0.27/0.11|2 · 184.33/212.31|
|2016-04-12|sw103a|134|14|4 · 29.50/24.61|4 · 20.33/19.32|4 · 0.57/0.08|4 · 36.17/50.54|
|2016-04-24|sw115b|45|2|1 · 9.00/22.50|1 · 27.70/23.90|1 · 1.28/0.00|1 · 44.32/101.07|
|2016-05-12|sw133b|157|14|6 · 15.83/20.50|6 · 11.47/11.66|6 · 0.84/0.96|4 · 421.21/539.90|
|2016-05-13|sw134a|42|5|3 · 8.33/11.36|3 · 8.49/6.87|2 · 4.09/3.12|2 · 333.68/667.30|

## Near coincidences

Exclude an entire excerpt if any two click positions assigned to opposite roles are within 2 ms inclusive. This may remove real overlaps. No later test retains twenty excerpts. H3’s later estimate even changes sign.

|Panel|Test|n|Dates|Observed|Comparison|Wins|Minimum gain after dropping a date|
|---|---|---|---|---|---|---|---|
|dev|H1|20|6|22.4542|19.4983|2|-3.7906|
|dev|H2|20|6|11.7087|11.8597|3|-0.0411|
|dev|H3|18|6|-0.0910|0.1728|2|-0.5332|
|dev|H4|11|5|36.1680|103.9974|1|-89.6958|
|later|H1|11|6|12.3611|10.6071|2|-2.6658|
|later|H2|11|6|8.5839|8.8177|2|-0.0126|
|later|H3|9|5|-0.3374|0.1716|1|-0.7359|
|later|H4|8|4|138.9725|156.8858|2|-29.5627|


## Checks and limits

The second program reread the source by column position, grouped equal counts with binomial weights, rebuilt rotations by index and calculated duration differences as fractions. Every date and period summary agreed to seven decimals.

These are reused excerpts with possible repeated animals, incomplete marks and uncertain role boundaries. They do not establish who heard whom, a response or an exchange rule.

## Next test

Collect longer, independently delimited two-caller excerpts with verified timing and caller identity.
