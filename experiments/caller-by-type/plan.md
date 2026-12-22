# T02 · Which coda types identify a known caller?

2026-12-22 · @Nafarion with OpenAI Codex · Exploratory. In #1267
the personal spacing gain was 15.61 ms in 1+1+3 and 0.76 in 5R1.
That ratio compares errors on different scales. Here ask which
name one complete call picks. #1201 assigned two bundles together,
#1195 predicted gap shares and [published work](../../discoveries/published.md)
already reports identity cues. We have seen these recordings for
related outcomes and checked type, ID and date counts. No new sample.

## Freeze a roster before classifying any single coda

Use the [S01 catalogue](../../SOURCES.md#s01-dominica-dialogues)
DominicaCodas.csv, digest in [inputs.sha256](../inputs.sha256).
Inventory all named types, separately per click count. Use 2005–2010
with [#1201](../id_verification.py) eligibility, dropping every copy
of exact within-date interval duplicates, including matches with
unassigned rows. 2011–12 lack identities. No dialogue files or
alternate annotations enter training. For transfer only take April
16 and 24 2014, March 2, 19 and 26 2015, the development days left
after removing [conflict days](../translator/README.md) 119 and 090.
Drop any same-day timing matches within 2 ms per gap on those dates.
Leave all spent dates out. No acoustic verification of the retrospective
caller, group or type. No claim about a listener.

For each type take all clear IDs recorded on at least two dates.
Abstain below two names. Hold out the entire recording date. Choose
the nearest name at the last click using Euclidean distance in log
interclick intervals. Templates average log vectors within training
date, then across training dates per name. No tuning. Ties within
1e-10 in distance split credit. Compare with duration alone (log sum)
and shape alone (subtract each vector's own log mean). Show raw hits,
majority by training count, per-name recall and all misses. Unknown
callers outside the roster cannot be classified in this test.

## What would distinguish individual information?

Primary accuracy weights calls equally within name and date, dates
equally within name and names equally within type. Uniform guessing
gives 1/K. Also test with the unit known and at least two eligible
names in that unit, using the corresponding 1/K for each name.
As a stricter test keep only days with multiple eligible names in
the same unit and type. Randomly assign whole test name blocks
within that day, unit and type. Use the exact expected accuracy
over these permutations on the same supported name-days, equal
weight per block. This preserves effort and shared recording context.
Test different years using names with two or more years and holding
out a year. Show deletion ranges after removing each date or unit
and rebuilding the roster and templates. Report excess over chance
as candidate sets change. Check the later views with early templates
only. Score supported IDs and count all abstentions.

Focus on 1+1+3 and 5R1. Test the claim that the former identifies
better by restricting to the same roster, then additionally to the
same caller-days containing both types, rebuilding templates. Require
four common names and eight dates for each and a five-point edge
on both comparisons. For a type-level lead require four names,
eight dates, two units, 50 calls and at least ten points over chance,
positive excess under date and unit deletions and within units.
Require a gain on shared days and across years when supported
(three names on five dates). Weaker coverage is inconclusive. Treat
other types descriptively. No significance or discovery claim.

Reconstruct the main roster, predictions and score independently.
Run `python3 -I experiments/caller-by-type/run.py "$D/DominicaCodas.csv" --details`
for coverage, decisions, controls and exclusions.
