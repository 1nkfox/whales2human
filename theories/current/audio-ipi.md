# Can the published pulse intervals of other whales' codas be trusted?

[T-748] · [#748](https://github.com/DenisSergeevitch/whales2human/pull/748) · @egbred · 2026-12-21 · audit of reused recordings and tables

Detail page of the [tag audio audit](caller-audio.md), which also checks
the caller labels. This page holds the IPI estimator, the blind
adjudication and the sensitivity bounds.

**No, and the waveform is not a clean replacement either.** On codas
made by a whale other than the tag wearer, the published inter-pulse
interval (IPI) is wrong in an estimated **22.5 %** of views on
sw061b (2 March 2015), the one S19A tag that joins to public audio
([S19A](../../SOURCES.md#s19a-retagged-deployment); stratum Wilson bounds
17.0–29.5 %), and **36.7 %** in the 2018
worksheets ([S04](../../SOURCES.md#s04-may-recordings); 16.1–47.6 %).
"Wrong" means outside a blind reading of the waveform by more than
0.08 ms or 3 %. For the wearer's own codas the table is wrong in
**0 %** (S19A, bound 0–0.9 %) and **9.1 %** (S04, 3.8–14.7 %, mostly
small offsets). A careful waveform estimator does no better than
the table on these codas: its error is **16.9 %** (11.4–25.2 %) and
**29.9 %** (14.0–42.7 %), and both methods were wrong together on 9 of
the 29 largest S19A disagreements. By the rules written in advance
the table is *not trustworthy* for non-wearer codas and the waveform
estimator is *neither a replacement nor a validated screen*.

## What was measured

A sperm whale click is a train of pulses: the direct pulse and
reflections inside the head, spaced by the IPI (about 2.5–4 ms for
Dominica females). The IPI is used across this repository as a
proxy for which whale made a coda. Two tables publish it per click:
Assayag et al.'s retagged DSWP deployment (S19A, quantized to
1/120 ms) and the 2018 worksheets of [S04](../../SOURCES.md#s04-may-recordings)
(0.01 ms). For 2 March 2015 the stereo clips of
[S07](../../SOURCES.md#s07-wham-clips) are the same codas as
S19A lines 2–219 in recording, whale and time order (one clip,
1390, has no row; all 218 lengths match `Duration` within two
samples). S04 has 847 worksheet views with audio.

The [estimator](../../experiments/audio_ipi.py) was frozen before any
comparison with a table ([plan](../../experiments/audio-ipi-plan.md)):
band-pass 2–40 kHz, Hilbert envelope anchored on the largest peak
within 2 ms of the cue, envelope autocorrelation over 1–8 ms
averaged over the coda with a guard against IPI/2 and IPI/3
(a sub-multiple must be a local maximum at least half as strong and
carry comb energy at odd multiples), then per-click refinement with
sub-sample interpolation, and a cross-check against pulse spacing
and the cepstrum. It reports *confident*, *low* or *abstain*.
Clipped clicks are kept and flagged (35 % of S04 views contain one,
mostly the wearer's; S07 has almost none).

**Synthetic check.** 686 clean synthetic codas at SNR ≥ 15 dB with
confident output: median |error| **0.0034 ms**, one gross error
(0.15 %). With a strong surface echo or an extra pulse at 25–40 dB,
1–3 of 30 confident codas per condition read IPI/2. That is the
same failure seen in real data below.

**Label-free stability.** Confident on 70.2 % of the 218 S07 views
(87.0 % wearer, 53.6 % other) and 64.9 % of the 847 S04 views
(74.2 % wearer, 58.2 % other; 66.9 % of the 604 S04 views labelled
wearer or not). Among confident views the median spread of
per-click values is 0.003 ms. On confident wearer views that agree within 0.10 ms, the
estimator reads below the table by a median of 0.020 ms (S07) and
0.004 ms (S04). That is a method offset between envelope
autocorrelation with sub-sample interpolation and the tables' peak
picking, not an error of either.

## The blind adjudication

Disagreements between table and audio were drawn at random within
source × wearer × size strata (6 per disagreement stratum, 2 controls
with |d| ≤ 0.03 ms, seed 20261221), rendered as coded plots with no
values shown ([renderer](../../experiments/audio_ipi_cases.py)), and
read by eye as a point or range, or marked ambiguous. The readings'
SHA-256 was written into the plan before the key was opened. After the first sample was scored, a census was planned (plan
addendum) and read every remaining S19A non-wearer view with
|d| > 0.25 ms (23 more; readings hash recorded before the key was
opened). The first sample alone gave a non-wearer table error of
31.6 %; the census replaces it for that stratum. Either value gives the
same frozen decision (not trustworthy). Before submission a separate review agent had judged the
first prototype's 19 largest sw061b disagreements from its own plots.
On the nine clips where both made a table call, the verdicts agree 9/9.
The reader here knew that agent's overall split but not which coded
case was which clip.

| Group | Cases | Table wrong | Audio wrong | Both wrong | Both right | Ambiguous |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Controls, \|d\| ≤ 0.03 ms | 8 | 0 | 0 | 0 | 8 | 0 |
| Wearer, \|d\| > 0.10 ms | 13 | 6 | 3 | 1 | 3 | 0 |
| Other whale, \|d\| > 0.10 ms, sample | 22 | 5 | 1 | 5 | 5 | 6 |
| Other whale, S19A \|d\| > 0.25 ms, census | 29 | 11 | 6 | 9 | 0 | 3 |

The table's errors on other whales' codas are of two kinds: about a
quarter are IPI/2 (an arrival halfway along the train taken as the
first reflection); most of the rest read 0.64–0.85 of the true
spacing, with single cases near IPI/3 and 1.8 × IPI. The waveform's
errors are similar in kind: IPI/2, or a strong early arrival at
1.0–1.6 ms or 2.0–2.4 ms taken as the first reflection. Neither side
is systematically right, which matches a review agent's earlier
count of implausible values (< 1.75 ms or > 4.5 ms) on both sides.

Error rates are stratum-weighted over all views with both values;
views where table and audio agree within 0.10 ms count as right for
both, since all eight controls were.

| Source, codas | Table error | Waveform error |
| --- | ---: | ---: |
| S19A wearer, sw061b | 0.0 % (0–0.9) | 1.2 % |
| S19A other whale, sw061b (census) | 22.5 % (17.0–29.5) | 16.9 % (11.4–25.2) |
| S04 wearer | 9.1 % (3.8–14.7) | 4.1 % |
| S04 other whale | 36.7 % (16.1–47.6) | 29.9 % (14.0–42.7) |

The waveform's replacement test needed (a) synthetic accuracy,
(b) at least 90 % of confident readings right where the two sides
disagree decisively, and (c) confident coverage of at least 70 % on
each source. (a) passed; (b) gave 7/8 in the first sample and 10/12
with the census; (c) gave 66.9 % of labelled S04 views (S07 70.6 % on the
original join, 70.2 % on the full one).

## What depends on non-wearer table IPIs

Each check below re-runs the published script unchanged on perturbed
inputs: with probability equal to the measured error rate, a
non-wearer table value is replaced by a plausible truth (half the
time doubled, otherwise divided by U(0.64, 0.91)). This is a worst
case: on the two-tag pairs the S19A values of the same coda from the
two tags agree within 0.10 ms on 60/68 and 39/48 links, and the far
view is off by more than 25 % on only 2/68 and 4/48.

| Finding | Published | Under the error profile | Reading |
| --- | --- | --- | --- |
| [Pair voice](https://github.com/DenisSergeevitch/whales2human/pull/747), 31 Mar 2015, 090a/b | two voices; 38/55, 13/13 | near view only 41/55, 13/13 (42/55 in floating point; one view sits exactly at the midpoint); far view only 33/55, 13/13, mixed (38/55 if the five midpoint views count); consistent links only 34/47; random far-view errors: two voices in 165/200 draws at 22.5 %, 117/200 at 31.6 % (first-sample rate) | sensitive by the frozen rule (35/200 draws change; far view alone mixed); near view alone keeps two voices |
| Pair voice, 1 Apr 2015, 091a/b | two voices; 24/24, 19/24 | near only 24/24, 24/24; far only at the 2/3 bar (16/24); random errors two voices 165/200, 88/200 | sensitive by the frozen rule (35/200 draws change); near view alone keeps two voices; far view only at the 2/3 bar |
| [Alternating voices](alternating-voices.md) | A-B-A-B 17/75, alternatives 0 | A-B-A-B median 10/75, alternatives 0 in every draw | grouping verdict holds |
| Alternating voices, "36 disagreed within a role" | 36/75 | if every window were truly consistent, about 32 of 75 would still contain a wrong non-wearer value | not evidence against the roles |
| [Size and reply](../failed/size-reply.md) | larger 11/41 vs smaller 94/226, −0.148 | larger group median 100 codas (82–122), difference −0.115 (−0.199 to −0.020) | direction holds, groups are mostly misassigned |
| [Two tags disagree on the pulses](../../discoveries/pulse-views.md) | 1.37 ms change on one tag only | S19A row 3648 reads 0.533–0.556 of the same coda on the other tag in every click (0.544 for the coda; inside the audit's half band, 0.44–0.56) | most likely a half-type table error in one view |
| [Voice marker](voice-marker.md) | wearer rule from table IPIs | uses views where the two tags agree | low exposure |

By the plan's rule a finding is *sensitive* if its verdict changes in at
least 10 % of draws or under either single-view recount. The T-176 and
T-403 rows report how their key counts move, and their comparative
verdicts hold.

## Limits

One reader made all readings, by eye, from plots that show the
estimator's annotated peaks. Ambiguous readings (9 of 66) are left
out of their stratum, which favours whichever side is easier to
read. The S04 non-wearer rate rests on a sample of 6 per stratum,
hence its wide interval. Truth here is "what the waveform plainly
shows"; surface echoes that mimic a pulse train can fool both the
reader and the estimator. No S04 non-wearer stratum was censused.
The perturbation applies the measured error shapes in the table-to-truth
direction; it bounds sensitivity and does not reconstruct the truth.

## Next test

Read the S19A non-wearer IPI from both tags' audio for the 2015
two-tag pairs (31 March and 1 April) and keep a view only where the two
receivers agree. That audio is not public. That is the measurement the pair and voice
findings need, and it does not depend on either table.
