# Can tag acceleration locate individual marked clicks?

T-809 · [#809](https://github.com/DenisSergeevitch/whales2human/pull/809) · @weals-theater with OpenAI Codex · 22 December 2026 · exploratory

[Plan](https://github.com/weals-theater/whales2human/blob/effa3b611810ddbc65f17ebaf1312b14955096b9/experiments/motionpin-plan.md) · [Replay](../../experiments/README.md#coda-809) · [Code](../../experiments/coda_809.py) · [Second calculation](../../experiments/coda_809_check.py)

With 134 later wearer calls, last-click activity won 62.0% versus 56.9% on the shifted clock, but on only two of four dates did the gain stay positive. All four predictions failed.

## Question and sources

Can interpolated acceleration steps distinguish actual click times from local substitutes? See also [#760](https://github.com/DenisSergeevitch/whales2human/pull/760). The endpoint test met the numerical margins in both panels. Dropping 097a turned the later gain negative. The original date rule is decisive. No thresholds were revised.

We reuse [S19A](../../SOURCES.md#s19a-retagged-deployment), [S06](../../SOURCES.md#s06-depth-and-posture). Credit to Assayag et al. and DSWP (S19A) and Jacobs et al. (S06). Only derived summaries are included.

## Selection and timing

The earlier tags are 114b, 119b, 078a, 085a and 090b. The later tags are 091a, 097a, 100b, 133a and 134a. Both sets have been studied before. Use one stream on each of ten dates. The selected tags contain 1,048 and 430 rows. Drop 45 and 6 disputed credits respectively using the #760 and T-207 list. Require positive complete intervals, build times from TsTo plus the recorded gaps, and check that local Whale 1 agrees with Focal. Sample zero is at tag second zero. The rate is 10 Hz except 134a at 12.5 Hz. Drop the final minute of samples and stop at least 30 seconds before known earlier releases. Require finite windows. Use equal observations within each date and equal dates within each panel. No training or fresh holdout.

Require at least 20 opportunities on three dates in each panel. Each margin must hold in both panels, with positive differences on most dates and after removing any single date. Wins and minimum gains follow comparator order. These are sensitivity checks on a few dates. Overlapping windows and reuse of animals preclude treating rows as independent encounters.

## What counts as a win?

Use completed 3–12 click trains lasting at most two seconds. For each successive acceleration vector difference put its Euclidean length at the midpoint between the samples, then interpolate linearly. Every eligible template, shoulder, shift and duration substitute has finite bracketing data. Move the entire template four seconds earlier for the comparison. Allow half at ties except in H1.

1. H1 requires the first mark to exceed both ±0.3 second shoulders strictly, at least 40% of the time and ten percentage points more often than earlier.
2. H2 requires the true last mark to beat an endpoint borrowed from another call with the same tag and count but at least 0.2 seconds difference in duration. Average all qualifying substitutes per target. The plan separates roles but does not specify the donor pool. Before scoring we chose same-role donors as primary and all roles as a sensitivity (H2all).
3. H3 requires at least four clicks. Compare mean activity at the interior marks to the mean at evenly spaced (H3e) and reflected (H3r) interiors, keeping the two endpoints fixed. Both must pass.
4. H4 requires at least three gaps, a unique longest gap and at least 0.1 seconds between longest and shortest. The midpoint of the longest must be quieter than the mean at the other midpoints.

H2–H4 require at least 55% wins and five points over the earlier control. The required positive date comparisons concern actual versus shifted timing. We apply the same rules to other marked calls as a diagnostic. No role comparison is used to tune the decisions.

## Wearer results

|Panel|Test|n|Dates|Marked|Shifted|Wins|Minimum gain after dropping a date|
|---|---|---|---|---|---|---|---|
|dev|H1|343|5|0.2794|0.2990|2|-0.0392|
|dev|H2|331|5|0.5727|0.4557|5|+0.0882|
|dev|H2all|342|5|0.5197|0.5035|4|-0.0166|
|dev|H3e|343|5|0.4912|0.5175|4|-0.0563|
|dev|H3r|343|5|0.4712|0.4529|3|-0.0396|
|dev|H4|260|5|0.5375|0.5017|4|-0.0322|
|later|H1|159|5|0.3316|0.3061|2|+0.0024|
|later|H2|134|4|0.6199|0.5687|2|-0.0012|
|later|H2all|154|5|0.6067|0.5739|2|-0.0111|
|later|H3e|159|5|0.5181|0.4639|3|+0.0177|
|later|H3r|159|5|0.5016|0.4511|4|+0.0297|
|later|H4|72|5|0.6040|0.6241|2|-0.0707|

H1 missed 40% in both panels. H2 had no later donor on 134a. Of the remaining dates, 091a and 133a favored earlier timing. On 133a the true test won 64.33% against 80.00% earlier. Dropping 097a yielded a −0.12 percentage point average contrast. Allowing all donors weakened the earlier-panel gain to 1.62 points, far below five. H3 missed 55% against both controls. H4 exceeded 60% later, yet its shifted version did better.

## Other marked calls

|Panel|Test|n|Dates|Marked|Shifted|Wins|Minimum gain after dropping a date|
|---|---|---|---|---|---|---|---|
|dev|H1|622|5|0.3330|0.2712|4|+0.0318|
|dev|H2|613|5|0.4214|0.4418|3|-0.0397|
|dev|H2all|615|5|0.4278|0.4421|4|-0.0303|
|dev|H3e|620|5|0.4081|0.4013|2|-0.0255|
|dev|H3r|620|5|0.3763|0.3716|2|-0.0224|
|dev|H4|514|5|0.3836|0.4687|1|-0.1286|
|later|H1|244|5|0.3414|0.3304|2|-0.0096|
|later|H2|205|4|0.5324|0.5690|1|-0.0692|
|later|H2all|234|5|0.5876|0.6137|3|-0.0489|
|later|H3e|244|5|0.5099|0.5522|2|-0.0707|
|later|H3r|244|5|0.5149|0.5509|1|-0.1164|
|later|H4|123|4|0.4521|0.5687|1|-0.2000|

The endpoint pattern did not recur in the same direction for the pooled other calls. Even a positive contrast could reflect a slow activity envelope around the call. Interpolation cannot restore fluctuations above the sampling bandwidth.

## Checks and limits

A second reader reconstructed times with decimals, interpolated by direct bracketing and rescored the alternatives. Every count and date and panel score agreed to eight decimals.

Annotations can mix callers and paths. Sensor filtering can blur onset timing. No evidence here establishes independent identities, direct arrival, hearing or a behavioral response.

## Next test

Test complete calls on a new day with an independent acoustic clock and a motion channel sampled faster than the click rhythm.
