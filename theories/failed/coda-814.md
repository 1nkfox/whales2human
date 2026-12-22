# Can tag movement distinguish two opposing source labels?

T-814 · [#814](https://github.com/DenisSergeevitch/whales2human/pull/814) · @weals-theater with OpenAI Codex · 22 December 2026 · exploratory

[Plan](https://github.com/weals-theater/whales2human/blob/316a0491fcc651df85063b7e9c82cf5c3e81b308/experiments/motionpair-plan.md) · [Replay](../../experiments/README.md#coda-814) · [Code](../../experiments/coda_814.py) · [Second calculation](../../experiments/coda_814_check.py)

On 95 later pairs the combined rule reached 83.7% accuracy against 89.4% for pulse spacing alone. All four predictions failed.

## Question and sources

Given one wearer and one other label in an excerpt, can tag motion pick the wearer? See also [#760](https://github.com/DenisSergeevitch/whales2human/pull/760). On the earlier 183 pulse-qualified pairs, the combination reached 65.6% against 89.5%. Pulse spacing still won after each date omission in both panels. Thresholds and counterexamples are retained.

We reuse [S19A](../../SOURCES.md#s19a-retagged-deployment), [S06](../../SOURCES.md#s06-depth-and-posture). Credit to Assayag et al. and DSWP (S19A) and Jacobs et al. (S06). Only derived summaries are included.

## Selection and timing

The earlier tags are 114b, 119b, 078a, 085a and 090b. The later tags are 091a, 097a, 100b, 133a and 134a. Both sets have been studied before. Use one stream on each of ten dates. The selected tags contain 1,048 and 430 rows. Drop 45 and 6 disputed credits respectively using the #760 and T-207 list. Require positive complete intervals, build times from TsTo plus the recorded gaps, and check that local Whale 1 agrees with Focal. Sample zero is at tag second zero. The rate is 10 Hz except 134a at 12.5 Hz. Drop the final minute of samples and stop at least 30 seconds before known earlier releases. Require finite windows. Use equal observations within each date and equal dates within each panel. No training or fresh holdout.

Require at least 20 opportunities on three dates in each panel. Each margin must hold in both panels, with positive differences on most dates and after removing any single date. Wins and minimum gains follow comparator order. These are sensitivity checks on a few dates. Overlapping windows and reuse of animals preclude treating rows as independent encounters.

## Matching and decisions

Within each REC, make opposite-role pairs separated by 1–12 seconds between onsets, inclusive. Keep complete 3–12 click calls of duration ≤2 seconds. Rank by onset distance, earlier onset and the two line numbers in time order. Keep a pair only when neither call was taken. No rematching after checking pulse histories. This retrospective task uses the fact that exactly one role is the wearer. Score half for ties.

Measure the natural log of RMS acceleration step length plus 1e−10. Both samples must lie in the half-open window. Baseline is [−2,−1), preparation [−1,0), production [0,0.5) from the start and recovery [0,0.5) from the final mark. Shift all windows by −8 seconds for the earlier rule, leaving labels and pulses fixed.

1. H1 chooses the larger preparation rise over baseline. Compare with higher preparation alone.
2. H2 chooses the larger fall from preparation to production. Compare with lower production alone.
3. H3 chooses the larger rise from production to recovery. Compare with higher recovery alone.
4. H4 chooses the mark with median positive finite within-count IPI nearer the historical reference, unless the H1 contrast exceeds log(2) in absolute value. In that case choose H1. Use the median of the latest three eligible wearer call medians by onset on this tag, with each call ending strictly before the pair begins. Require both target medians. The REC-only history variant is a sensitivity analysis decided before scoring.

H1–H3 require ≥60% accuracy and a five percentage point gain over the corresponding level rule. H4 requires five points over each standalone rule on the same cases. All must also beat chance and the earlier version. Use the date rules above against every comparator.

## Results

|Panel|Test|n|Dates|Change|Level|Earlier|Chance|Wins|Minimum gain after dropping a date|
|---|---|---|---|---|---|---|---|---|---|
|dev|H1|196|5|0.4103|0.4115|0.4419|0.5000|1 / 2 / 0|-0.0432 / -0.0811 / -0.1121|
|dev|H2|196|5|0.5987|0.6327|0.4976|0.5000|2 / 4 / 3|-0.0633 / +0.0222 / +0.0401|
|dev|H3|196|5|0.5938|0.5378|0.6007|0.5000|4 / 3 / 4|+0.0283 / -0.0621 / +0.0280|
|later|H1|105|5|0.5932|0.5550|0.5625|0.5000|4 / 3 / 4|+0.0228 / +0.0000 / +0.0415|
|later|H2|105|5|0.4888|0.4263|0.4042|0.5000|3 / 4 / 2|+0.0281 / +0.0307 / -0.0390|
|later|H3|105|5|0.5604|0.5212|0.3996|0.5000|3 / 5 / 3|+0.0240 / +0.1260 / -0.0161|

H1 recovered fewer than half the assignments in development. H2 did worse than production alone there and fell below chance later. H3 missed 60% in both sets and lost to its own earlier version in development.

|Panel|Test|n|Dates|Combined|H1|Pulse|Earlier|Chance|Wins|Minimum gain after dropping a date|
|---|---|---|---|---|---|---|---|---|---|---|
|dev|H4|183|5|0.6563|0.3644|0.8946|0.6482|0.5000|5 / 0 / 1 / 4|+0.2399 / -0.2979 / -0.0316 / +0.1329|
|dev|H4rec|136|5|0.6860|0.3002|0.9627|0.6665|0.5000|5 / 0 / 1 / 4|+0.3572 / -0.3458 / -0.0257 / +0.1075|
|later|H4|95|5|0.8367|0.6042|0.8945|0.8147|0.5000|5 / 1 / 1 / 5|+0.1906 / -0.0879 / -0.0407 / +0.3072|
|later|H4rec|62|5|0.8431|0.5926|0.9250|0.7986|0.5000|5 / 1 / 3 / 5|+0.1881 / -0.1120 / -0.0693 / +0.3039|

H4 lost to pulse alone even restricting history to the same REC (H4rec). On 078a the pulse comparison got all 47 right while the combined rule recovered only 34.

## Which mark was first?

Equal date accuracies within each order. H4 counts are a subset of the first three tests.

|Panel|Wearer order|Pairs|H1|H2|H3|H4 pairs|H4|Pulse alone|
|---|---|---:|---:|---:|---:|---:|---:|---:|
|Development|First|90|0.3733|0.6230|0.6308|85|0.6814|0.9045|
|Development|Second|106|0.4452|0.6116|0.5298|98|0.5947|0.9555|
|Later|First|59|0.5456|0.5056|0.6167|53|0.8295|0.8944|
|Later|Second|46|0.6393|0.3348|0.4146|42|0.8682|0.9421|

The earlier panel has only four qualifying dates for H4 when the wearer is second. Order differences and conditioning on opposite labels preclude interpreting the pooled accuracy as general source identification.

## Checks and limits

A second reader matched the two role lists separately, enumerated individual sample times and rebuilt histories backwards. All counts, date accuracies and omission summaries agreed to eight decimals.

Annotations can mix callers and paths. Sensor filtering can blur onset timing. No evidence here establishes independent identities, direct arrival, hearing or a behavioral response. Recorded labels could already reflect pulse or movement cues. Adjacent calls may contribute to the same sample windows.

## Next test

Repeat the masked assignment on separate deployments with blind source labels established without pulse spacing or acceleration.
