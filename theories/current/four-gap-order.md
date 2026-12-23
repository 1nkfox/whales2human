# Does gap order still identify the archive under common annotation?

23 December 2026 · T-1996 · [#1996](https://github.com/DenisSergeevitch/whales2human/pull/1996) · @apodgaiko with OpenAI Codex ·
[Plan](../../experiments/four-gap-order/plan.md) at
`1647fc79c6ac907c18d4f44fcf1a324398b66b8d` ·
[Replay](../../experiments/README.md#four-click-archive-attribution)

**CONFIRMED for archive labels only.** For four-click codas, the three
gaps in order identified the collection with 84.63% balanced accuracy.
The final gap alone scored 78.62%. It actually beat the full sequence
in the Balearics. These archives differ in recording and annotation
history. No individual, clan, listener or dialect mechanism is identified.

## A closed choice between two collections

Use [S19 v2](../../SOURCES.md#s19-idcall-watkins-and-balearic-codas)
from Hersh, Gero, Rendell and Whitehead, including the Balearic Sperm
Whale Project, Watkins archive and Caribbean field teams. Predict the
region only after the fourth mark and the catalogue boundary are given.
Compare the fifth percentile of distances to earlier calls in each
region, keeping the same training calls for each representation.
The [split](../../experiments/four-gap-order/split.tsv) connects dates
sharing a repertoire label even through other call lengths. Each
component has equal weight within region and each region half the total.
Unlike [clan speed across lengths](accent.md) and [edge matching](shared-order.md),
the label here is the source region of one completed call.

Of 1,749 BAL and 11,641 CAR annotations, 338 and 10,494 respectively
had another length. Train on 390 BAL and 205 CAR fours. Exclude 314 CAR
fours in the dialogue era and 15 in small groups. All remaining calls
scored, with no invalid rows, abstentions or ordered ties. The 49 test
dates share no dates with training. Treat them as 26 groups, not 1,634
independent observations. [Overlap](../../experiments/table-overlap.md)
with other catalogues precludes a fresh replication claim.

| Representation | BAL, 12 groups | CAR, 14 groups | Balanced |
| --- | ---: | ---: | ---: |
| Ordered | 92.38% | 76.89% | 84.63% |
| Sorted | 84.29% | 62.78% | 73.53% |
| Total span | 77.97% | 53.60% | 65.78% |
| First | 69.89% | 71.36% | 70.63% |
| Middle | 64.69% | 58.86% | 61.78% |
| Last | 93.80% | 63.45% | 78.62% |
| Constant BAL | 100% | 0% | 50% |
| Mean of six test orders | 39.73% | 64.86% | 52.30% |
| Reversed | 3.48% | 42.45% | 22.97% |

For the JSON constant column, split credit equally between the two
constant guesses. This gives the same balanced score as always BAL.
Reordering preserves the exact gaps. It can produce unusual calls,
so the six-order mean is a stress test, not a chance distribution.

**The gain depends on which region is tested.** Ordered beat sorted
in 17 groups, lost in six and tied in three. The descriptive one-sided
sign tail is 145499/8388608 (0.01734), assuming independent fair signs.
The gain over the best baseline was 6.0094 percentage points. All
deletions kept a positive gain, ranging from 3.8291 to 7.2956 points.
Dropping CAR groups starting 2018-05-13 or 2012-06-02 brought the
gain below five points. The plan required positive deletion gains,
with five points required on the full benchmark only. Shared years
or repeated animals may make sign uncertainty optimistic.

Raw ordered hits were 956/1,021 BAL and 485/613 CAR. Of the 193 errors,
27 were right when sorted. On 2019-04-30 in the Caribbean, ordering
got only 33/100 right against 48/100 sorted. The table gives hits by
component, with the first date as key and the gain after omitting it.

| Group | Calls | Ordered | Sorted | Last | Omission gain (pp) |
| --- | ---: | ---: | ---: | ---: | ---: |
| BAL/2005-07-19 | 409 | 391 | 371 | 393 | 5.97 |
| BAL/2005-07-22 | 42 | 38 | 40 | 42 | 6.38 |
| BAL/2006-07-23 | 123 | 114 | 98 | 116 | 6.02 |
| BAL/2007-07-11 | 19 | 18 | 18 | 18 | 5.94 |
| BAL/2008-07-20 | 35 | 31 | 32 | 32 | 6.07 |
| BAL/2013-07-15 | 54 | 50 | 50 | 50 | 5.94 |
| BAL/2013-08-01 | 61 | 48 | 30 | 47 | 5.87 |
| BAL/2014-07-27 | 85 | 85 | 83 | 85 | 5.94 |
| BAL/2017-08-04 | 52 | 45 | 31 | 44 | 5.86 |
| BAL/2017-08-23 | 54 | 54 | 49 | 54 | 5.94 |
| BAL/2018-07-19 | 49 | 46 | 42 | 49 | 6.22 |
| BAL/2018-07-24 | 38 | 36 | 32 | 36 | 5.94 |
| CAR/2010-01-16 | 43 | 41 | 5 | 39 | 6.35 |
| CAR/2010-01-20 | 52 | 25 | 19 | 5 | 5.05 |
| CAR/2010-01-23 | 140 | 139 | 134 | 139 | 6.53 |
| CAR/2010-01-26 | 11 | 10 | 1 | 10 | 6.53 |
| CAR/2010-02-11 | 22 | 21 | 22 | 22 | 6.70 |
| CAR/2010-02-26 | 5 | 5 | 5 | 5 | 6.53 |
| CAR/2010-03-21 | 59 | 59 | 57 | 59 | 6.53 |
| CAR/2012-06-02 | 9 | 7 | 8 | 1 | 3.96 |
| CAR/2018-05-11 | 5 | 1 | 0 | 1 | 6.53 |
| CAR/2018-05-13 | 77 | 57 | 54 | 3 | 3.83 |
| CAR/2018-05-25 | 9 | 9 | 4 | 7 | 5.67 |
| CAR/2019-04-14 | 72 | 72 | 69 | 72 | 6.53 |
| CAR/2019-04-20 | 5 | 2 | 4 | 3 | 7.30 |
| CAR/2019-04-25 | 104 | 37 | 52 | 26 | 6.12 |

**Post-score precision check.** All three gaps fell on an integer
millisecond grid in 390/390 BAL and 38/205 CAR training calls, then
574/1,021 BAL and 170/613 CAR test calls. This difference flags a
possible acquisition or processing cue. Sorting preserves grid
membership but cannot remove position-specific annotation habits.
Only two BAL training groups supplied the entire BAL library.

For a new test, use new dates from both regions, matched equipment and
blind reannotation under one boundary rule and clock resolution.
Repeat the frozen comparison with the existing libraries and at least
ten groups and 500 calls per region. Failure to retain five points
would challenge transport. No progress check changes on this audit.
