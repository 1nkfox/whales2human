# A second recording component misses two true alerts and keeps both false ones

[T-2171](https://github.com/DenisSergeevitch/whales2human/pull/2171) · [Plan 346ac53b3](id-presencealert-plan.md) · [Daily decisions](id-presencealert-decisions.csv) · [Votes](id-presencealert-votes.csv) · [Results and omissions](id-presencealert-results.txt)

**Negative.** Requiring two distinct PCM components produced 3 true
alerts in 5. Recall was 3/13 (23.1%), below 50%. The 2/21 false alert
rate among absent opportunities (9.5%) is based on just seven days.
The strongest single score selected exactly the same names at matched
daily volume. The outcome is a label anywhere in that day's sample.
Neither presence nor absence of the animal itself can be established.

## Natural test

For each date from 1 February through 2 March 2005, fit [#1538](id-verifier.md)
on all earlier dates and give each test clip one vote if its unique winner
reaches .80. Test all previously observed names without grouping clips
by test label. Require the same name to win in two distinct connected
components. Shared background may join distinct events, and separate
components may still come from the same exchange.

| Rule | True / 13 | False / 21 | Correct / alerts |
|---|---:|---:|---:|
| Any vote | 5 | 2 | 5/7 |
| Two clips | 3 | 2 | 3/5 |
| Two components | 3 | 2 | 3/5 |
| Maximum score, same daily count | 3 | 2 | 3/5 |
| Earlier day frequency, same daily count | 1.2 | 3.8 | 1.2/5 |

Boundary ties earn fractional credit. Matching uses the component
rule's daily count retrospectively. The frequency comparison differs
on three days. Removing the single-clip last day gives 3/12 true
and 2/17 false. Every date omission ties the matched maximum.

* On Feb 1, incoming label 5130 generated six votes for 5561 and
  two for 5727 across six and two components respectively. Neither
  predicted label had a clip that day. Both false alerts disappear
  on omitting this one date.
* On Feb 3, 5560 and 5561 were present. Only one of three votes for
  5560 came from a clip labelled 5560. Both others came from 5561.
* The extra requirement discarded correct single votes for 5727
  on Feb 7 and 5561 on Feb 17. On Feb 18, 27 votes in 26 components
  correctly supported 5703.

## Hidden-name challenge

All latest-gallery clip decisions agree with
[#2143](https://github.com/DenisSergeevitch/whales2human/pull/2143).
Across 12 correlated masks, two components gave 5/14 true and 2/34
false alerts on the remaining enrolled names. The matched maximum
gave 6/14 true and 1/34 false. These masks reuse the same queries.

Only after scoring, isolate the 115 deliberately hidden clips.
Twenty received a wrong name. In four masks the same error occurred
in multiple components. On Feb 3 hidden 5560 produced 5561 in six
components and hidden 5561 produced 5560 in seven. On Feb 17 hidden
5561 produced 5560 twice. In all three cases another clip carried
the predicted name that day. On Feb 7 hidden 5560 produced 5561 in
two components with no 5561 among the labels that day. Scoring only
daily presence therefore conceals repeated attribution errors.

## Replay

Use [#1754 features](id-pooledlag-features.csv) from S01/S07 via
[#1399](id-pulse.md) (Sharma et al., Paradise et al. and DSWP,
CC BY 4.0). [#2144](https://github.com/alitsvin/whales2human/blob/cfe16459a3ecb736d6f6f8a968b207cd2ed27646/experiments/id-pcmfolds-results.txt)
has 172 components among 231 clips (126 singles, 38 pairs, 4 triples,
3 groups of four and 1 of five). Component IDs are minimum clip numbers.
All 1,723 #2144 decision rows covering 190 eligible clips match the
reconstructed assignment. The other clips use the same edge closure.

Python 3.11, NumPy 2.4.6, SciPy 1.17.1 and scikit-learn 1.7.2.
Only three CSV inputs are external. The script checks their SHA-256.

```bash
set -eo pipefail
tmp=$(mktemp -d)
base=https://raw.githubusercontent.com/alitsvin/whales2human
pcm=$base/cfe16459a3ecb736d6f6f8a968b207cd2ed27646/experiments
audit=$base/42dceee02db1197fac2bb23d423962248645cec0/experiments
curl -fsSL "$pcm/id-pcmfolds-edges.csv" -o "$tmp/edges.csv"
curl -fsSL "$audit/id-forwardaudit-decisions.csv" -o "$tmp/audit.csv"
curl -fsSL "$pcm/id-pcmfolds-decisions.csv" -o "$tmp/pcm.csv"
OPENBLAS_NUM_THREADS=1 python3 -IB experiments/id_presencealert.py "$tmp/edges.csv" "$tmp/audit.csv" "$tmp/pcm.csv" | cmp - experiments/id-presencealert-results.txt
git diff --exit-code -- experiments/id-presencealert-decisions.csv experiments/id-presencealert-votes.csv
```
