# A global gallery adds six dates but little evidence for detecting new names

The global score compares 109 of 1,066 missing-template calls with
300 enrolled calls on the same date, supplied type and click count.
For **first recorded names** only 84 of 793 calls qualify, from seven
IDs across six dates. Their shape AUC is 0.491 by date and 0.569
by ID pair. Dropping one date gives 0.410–0.530 by date.

## Changing templates versus changing comparisons

Entries show AUC by date / by ordered missing–enrolled ID pair.
Larger distance divided by half the nearest rival separation predicts
a missing template. See the [fixed protocol](id-newglobal-plan.md).

| Comparison | Dates | ID pairs | Shape | Duration |
|---|---:|---:|---:|---:|
| Original local |7|11|.604 / .543|.626 / .558|
| Same queries, local nearest with global rivals |7|11|.603 / .542|.621 / .551|
| Same queries, global nearest |7|11|.572 / .507|.504 / .431|
| All global comparisons on original dates |7|12|.538 / .499|.476 / .415|
| Six additional dates |6|9|.611 / .633|.572 / .523|
| All global |13|21|.572 / .556|.520 / .461|
| Global, queries within one unit |10|15|.628 / .567|.539 / .469|
| Global, queries from different units |5|6|.577 / .531|.511 / .443|

Changing radius alone has little effect on original comparisons.
Global nearest shape crosses units on 53/75 missing and 119/205
enrolled calls. The extra old-date comparison is J 5R1 on May 3,
2008 (shape .410). New dates add 21 missing calls. Same-unit and
cross-unit subsets can share queries and dates. Raw global shape
scores .672 / .653 overall and .871 / .810 across units on only
11 missing calls. Within unit it scores .637 / .591. Raw shape on
the original pairs falls from .618 / .570 local to .603 / .568 global.

## Sparse later tests

Across 2014–16, 54 missing and 70 enrolled calls meet on four dates,
five ID pairs (.497 / .458 shape versus .456 / .385 duration).
Of 488 first-date calls, just 43 qualify. March 19, 2015 adds two
cross-unit comparisons against 5151 (5133 and 6070, one call each).
April 1 supplies the other 41 missing calls, all 5726 versus 5759
in S across three types. Together shape scores .346 / .331,
duration .252 / .201. No late first-date comparison survives outside
2015. The 333 calls of 5586 have no mixed comparison. Across all
years the same-unit first-date control has four dates (.562 / .631).
For previously seen names lacking this type/count, only 25/273
calls qualify globally (.641 / .545). Calls and repeated ID pairs
are dependent. First S01 appearance measures archive availability,
with no independent source confirmation.

## Reproduction

Run `../inputs/env/bin/python -IB experiments/id_newglobal.py ../inputs`.
Uses the Dominica Sperm Whale Project [S01](../SOURCES.md#s01-dominica-dialogues)
catalogue. Reproduces offerglobal's supplied-type #2333 check
(65 correct, 173 incorrect) and newcaller 7e3fa5001's 1,946 local
comparisons. The extension measures continuous missing-name ranking.
Of 2,676 calls, 343 lack two global candidates and nine enrolled 8I
calls lose joint support on three dates through zero duration radii.
See [queries](id-newglobal-queries.csv), [pair scores](id-newglobal-pairs.csv)
and [summaries with omissions](id-newglobal-summary.csv). Unprefixed
metrics use global templates throughout, including on local support.
Blank metrics indicate unavailable comparisons.
