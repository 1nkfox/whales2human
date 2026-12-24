# Fixed-frame movement coverage in Mauritius vocal sparring

T-2717 · [#2717](https://github.com/DenisSergeevitch/whales2human/pull/2717) · @hey-dmitri with OpenAI Codex · 24 December 2026 · exploratory source eligibility, not a forecast.

**The optical table cannot supply independent silent-recipient observations.** Four released rendered clips can be viewed at fixed video times independent of whether an overlay is present. Their duration, occlusion and shared encounter preclude independent validation of a movement prediction. Do not interpret the results as evidence for or against semantic meaning.

## Parent and scope

[S130, Berkenbaum et al.](../../SOURCES.md#s130-mauritius-sparring), recording date 4 May 2023, Mauritius. The closest tests are [#2545](https://github.com/DenisSergeevitch/whales2human/pull/2545) (tempo) and [#2548](https://github.com/DenisSergeevitch/whales2human/pull/2548) ([click-triggered image positions](../failed/sparring-view.md): error 2.047° with partner pace vs 1.974° holding position; retired). The latter specifically requests fixed-frame motion coverage independent of the recipient's clicks. No pace model is repeated here. See [listener forecasts and limits](listener-map.md). Related [plan](../../experiments/mauritius-optical-coverage/plan.md), preserved at [first remote commit](https://github.com/hey-dmitri/whales2human/blob/9b210c79fede7f35f7bdad3324d80ce776681ee6/experiments/mauritius-optical-coverage/plan.md). Optical counts and initial video exploration preceded remote publication; this is not preregistered independent confirmation. The formal fixed-grid review also preceded remote publication of the locally committed plan. 

Credits: Lara Berkenbaum, Hervé Glotin, François Sarano, Walter M. X. Zimmer, Véronique Sarano, Olivier Adam and Pascale Giraudet, [preprint v1](https://arxiv.org/abs/2609.12593v1); the field/video teams Longitude 181, Un Océan De Vie and Label Bleu Productions. Thanks @Shalimov04 for #2548 and prior source audit. No separate license identified; only our original code, audit counts and annotations are included, not source media, coordinates or click times.

## Optical-table eligibility

Downloaded the original [optical table](https://cian.lis-lab.fr/pub/CIANSCAPE/JASA_Physeter_VocalSparring/01_data/ground_truth_optical/localization_optical_dataset.csv) and read the [dictionary](https://cian.lis-lab.fr/pub/CIANSCAPE/JASA_Physeter_VocalSparring/02_notebooks/README.md). The input hash and exact eligibility rules are in the plan and replay. The table has 1,672 rows; 637 have the two named IDs, finite horizontal and vertical image coordinates, focal and optical-subset flags, and finite receiver time. 471 are in four scenes with both IDs; 166 in groups with one named animal only. The remaining 1,035 do not satisfy strict optical eligibility. There are no within-scene/ID duplicate times among qualifying rows.

| Receiver-clock coverage on 471 qualifying sender rows in the four two-ID scenes | Rows |
| --- | ---: |
| At least one other qualifying mark within 1/30 second | 95 |
| Within 0.1 second | 176 |
| Within 0.25 second | 244 |
| At least one other mark strictly before and after, within one second on each side | 243 |

These are nominal arrival-time comparisons, not emission times or video alignment. The denominator is sender clicks with optical coordinates, not independent events, frames or all calls. Recipient marks are themselves conditional on recipient clicking and retention/localization; therefore even the 243 bracketed cases do not measure the motion of a silent recipient. Bisection counting and SQL existence joins independently agree in every scene/identity/time window. See [per-scene counts](../../experiments/mauritius-optical-coverage/coverage.txt).

## Rendered video feasibility

Four original rendered files from the [video directory](https://cian.lis-lab.fr/pub/CIANSCAPE/JASA_Physeter_VocalSparring/03_videos/) were downloaded and checked with ffprobe (1920×1080, nominal 29.97 fps; audio stream present). No independent annotation of the audio was done. The same named pair and field date as #2548, not four replicates. On the fixed video-clock grid (1, 3, 5, ... seconds, at least one second before clip end), Codex conservatively scored obvious distinct bodies (partial allowed) and fully visible, separable head-to-tail axes (at most two). This manual model-based annotation is unblinded and independently unverified; ambiguous/overlapping/surface/cropped tips are not counted as complete. No identity inferred from an overlay or from size. No identity assignment independent of the source click labels. No marker-free silence inference.

| Scene | Duration (s) | Sampled frames | At least two distinct visible bodies | One confirmed complete axis | Two confirmed complete axes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3 | 17.817818 | 8 | 8 | 4 | 0 |
| 4 | 22.925771 | 11 | 11 | 2 | 0 |
| 8 | 23.790457 | 11 | 11 | 0 | 0 |
| 9 | 16.850184 | 8 | 8 | 1 | 0 |
| Total | 81.384230 | 38 | 38 | 7 | 0 |

The seven are conservative lower-bound visual assessments, not reliable labeled movements or proof that no additional axes can be recovered. Zero confirmed two-axis frames under this strict review does **not** mean there are no two-whale tracks in the clips; zoom/camera motion, partial visibility, off-frame tails, overlapping heads and reflections constrain this assessment. Several frames show more than two silhouettes. The visual review does not assign them to the named pair, infer the number of actual animals present, or measure physical positions/angles. [Exact grid and manual decisions](../../experiments/mauritius-optical-coverage/video-grid-review.csv). Full-resolution review or original camera frames might yield better visibility; a second blinded annotator would be required for any movement endpoint.

## What could a future test detect?

One encounter gives no independent held-out sample; these counts cannot distinguish a call-induced coordination maneuver from already ongoing social interaction, body orientation, optical selection or camera movement. The clips do not alone establish a calibrated audio-to-video emission/arrival timebase, silent-recipient identity, a metric motion endpoint or comparable negative windows. There is no effect estimate, power claim or evidence of absence of an acoustic response.

Next test: obtain independent dates of defined two-identified-whale encounters with common timebase and recipient tracking at a fixed interval regardless of clicking, with camera pose/range or validated camera-invariant relative posture. Before unblinding, freeze a behavior endpoint (e.g. independently rated change in body-axis alignment within a fixed horizon), matched no-call and recipient-history/shared-context controls, minimum independent date support, misassignment sensitivity, noncall timing shuffles and held-out scoring. Until then this is a source coverage audit only, not a claim on conversation structure, behavioral meaning, or coordination.

## Replay

See [input and commands](../../experiments/mauritius-optical-coverage/README.md).
