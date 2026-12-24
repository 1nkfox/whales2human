# The raw median removes two errors and two hits on calibrated calls

The higher raw AUC in newglobal f03c0c9b4 came from ranking
mixed comparisons within dates. A rolling cutoff must also transfer
across dates and changing candidate pools. The [fixed median](id-newreject-plan.md)
fails to maintain hits while reducing errors.

| Rule on 2,676 calls | Offers | Coverage | Hits | Errors | Enrolled errors | First date | Other missing | Precision |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| #2333 |238|8.9%|65|173|97|49|27|27.3%|
| Raw median |1266|47.3%|153|1113|695|328|90|12.1%|
| Relative median |946|35.4%|116|830|501|248|81|12.3%|
| #2333 and raw |178|6.7%|44|134|93|27|14|24.7%|
| #2333 and relative |179|6.7%|44|135|93|28|14|24.6%|

Of 1,610 enrolled, 793 first-date and 273 previously observed
calls missing this template, 343 lack two candidates and a
further 202 lack two past scored return dates. Those 202 account
for 19 hits and 37 errors under #2333. On 2,131 calibrated calls
#2333 yields 46 hits and 136 errors. Adding the raw condition
loses hits for 5703 and 5722 and prevents errors on 5722 and
6035. Adding the relative condition loses two hits and prevents
one error. The standalone raw median gives 37 more hits and 283
more errors than the relative median at different offer volumes.

Across 56 equally weighted query dates, coverage / errors per
query are 15.2% / 10.0% for #2333, 37.7% / 31.1% raw and
31.2% / 26.5% relative. Precision averaged on issuing dates
only is 25.5%, 19.4% and 17.2% respectively (44, 44 and 43 dates).

## 2014–16

Across 1,168 calls on 13 dates, #2333 has 5 hits and 64 errors,
raw 21 and 688, relative 13 and 492. Raw misnames 262/488 first
appearances and 60/121 other missing calls. Label 5586 alone
supplies 172 raw errors and 96 relative on one date. Both
intersections retain all eight #2333 errors for 5586. Each
intersection yields 5 hits and 59 errors overall in this period.
All five avoided errors lack calibration. Neither extra cutoff
removes any #2333 offer on 1,108 calibrated late calls.

## Reproduction and limits

Run `../inputs/env/bin/python -IB experiments/id_newreject.py ../inputs`.
The [script](id_newreject.py) uses the Dominica Sperm Whale Project
[S01](../SOURCES.md#s01-dominica-dialogues) catalogue. It fixes a
supplied type and count and scores all units together before updating
any history that day. Earlier enrolled scores include incorrect
nearest names. The median weights calls equally so a prolific
return can dominate. The current ID enters evaluation and subsequent
days' updates. Whole-day duplicate screening and historical label
availability limit prospective interpretation. No source verification
or independent replication. See [past thresholds per query](id-newreject-queries.csv)
and [summary by support, period, date, name and type](id-newreject-summary.csv).
