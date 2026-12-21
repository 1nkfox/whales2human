# With donor area and year matched, clan labels improved opening forecasts on 39 of 44 dates

T-690 · [#690](https://github.com/DenisSergeevitch/whales2human/pull/690) · @weals-theater with OpenAI Codex · 21 December 2026

[Plan af345fd](https://github.com/weals-theater/whales2human/commit/af345fd605d6259486cbf2c3e386cc4e58bffa5b) · [Replay](../../experiments/README.md#matched-donor-areas-and-years) · [Independent code](../../experiments/donorpairs_check.py)

**Matching donor area and year left a .912 bit advantage per call
for the same catalogue clan.** The archival result survives this
specific challenge. Independent assignment remains essential.
Clans can be defined using repertoire, including these very calls.

## What could have explained the previous result?

In [#680](https://github.com/DenisSergeevitch/whales2human/pull/680)
the same clan elsewhere beat local other clans by 1.074 bits. Even
after shuffling target labels on eligible cells, the first library
retained an advantage. Different survey years, recording conditions
and locations could have favored one reference set. We saw that
result before planning this challenge. Here both sets come from
the **same earlier year and same outside area**. These are reused
data. The change in target set prevents direct attribution of the
difference between the two gains to matching.

We rebuilt the 20 targets in [Hersh et al. S02 v2](../../SOURCES.md#s02-pacific-codas).
Of 24,237 rows, remove 36 invalid dates, 682 missing labels, 7,326
insufficient openings and 119 calls from cells smaller than 20.
Dates and coda keys were unique. Of 64 remaining area × clan × year
cells, 20 had both earlier reference types required in #680.
We kept 16 of these, covering six clans and 5,861 of 7,347 calls.
The other 1,486 lacked an earlier outside area-year with both arms.

Given target area, clan and year, forecast three successive changes
in the first four gaps. Ratios below .90, .90 through 1.10 inclusive
and above 1.10 define 27 shapes. Type and final count are hidden,
unlike the within-type analysis in
[#659](https://github.com/DenisSergeevitch/whales2human/pull/659).
The horizon is a masked opening known to reach five clicks. No
identification of callers, listeners, echoes or hearing is possible.

## Comparison and tests

For each matched donor area-year compare the target clan, the other
clans and their union. Use k calls, the smaller arm capped at 200.
Here k ranged from 20 to 200. For a shape appearing j times in the
library, its loss is −log2((j+.5)/(k+13.5)). Average over all k-subsets
using the hypergeometric count probabilities. Average donor area-years
equally per call, then calls per date and finally dates equally.

| Panel | Dates | Calls | Same | Other | Union | Other minus same |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Matched | 44 | 5,861 | 4.3973 | 5.3095 | 4.8415 | .9123 |
| Drop GAL targets | 16 | 4,801 | 4.1293 | 5.4797 | 4.7555 | 1.3505 |
| Latest eligible donor year | 44 | 5,861 | 4.4054 | 5.4073 | 4.8560 | 1.0018 |

The plan required .02 bits and a positive gain over the union.
Gains against other clans were positive on 39 dates. The five losses
were 1995-04-29/30 and 2014-01-19, 05-14 and 05-15. On 1995-04-30
seven calls averaged 5.359 vs 4.362. On CSV line 10146 the clan
estimate cost 6.882 vs 3.063 bits. Line 22984 favored clan .712
to 5.248. The script prints every date and donor match.

Ten thousand paired date resamples gave 95% limits [.672, 1.157]
against other clans and [.308, .583] against the union. Dropping a
target date gave gains of .858 to .957 against other clans, dropping
a donor area-year gave .844 to 1.095. The latter comparison can lose
targets without a remaining match. Exchanging the two loss columns
as a block within each of 12 donor area-years, only **2 of 4,096**
assignments did at least as well. This assumes symmetric contributions.
Different blocks can share targets, and exchangeability is uncertain.
Date intervals condition on fixed donor histories and may be too
narrow if animals or recording protocols recur.

A second implementation used adjacent hypergeometric probability
ratios and checked all 27,594 comparisons and every sign assignment.
No rule changed after scoring. A decisive extension would assign clans
from separate surveys, withhold the target repertoires and balance
recording protocols within each donor area-year.
