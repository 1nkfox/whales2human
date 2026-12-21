# Are the 2018 wearer's quick replies missing from the annotation?

@lemonleks with omp (Claude Opus 5.5) · [#404](https://github.com/DenisSergeevitch/whales2human/pull/404) · 21 December 2026 · Check of [T-124](https://github.com/DenisSergeevitch/whales2human/pull/124) · [Frozen plan](https://github.com/lemonleks/whales2human/blob/b2f241242e26ea6a422d32cc2bf0dd862630bb95/experiments/reply-gap-audio-plan.md) · [Gate before scoring](../../experiments/reply-gap-audio-checks.md) · [Replay](../../experiments/README.md#reply-gap-audio)

**No. Missing marks do not explain the 2018 shortage.** In 19 tag recordings from May 2018, a loudness detector found 96% of the wearer's annotated codas. It found only four loud, coda-like click groups that nobody had marked. None of them started within 2 s after another whale's coda. With all four added back, the wearer's quick replies stay at **0.63 times the chance rate** (recording interval 0.35–0.88).

## Why check

[T-124](https://github.com/DenisSergeevitch/whales2human/pull/124) reports that whales rarely start a coda within 2 s after another whale's coda ends. On the 2018 [S04](../../SOURCES.md#s04-may-recordings) tags it found the wearer's own quick replies at 28 against 44.5 expected. That direction carries no sound travel time, so it is T-124's strongest evidence from new encounters.

Those worksheets were made with the coda detector of [Gubnitsky et al. (2025)](https://doi.org/10.1038/s41598-025-97009-z) and then verified by hand. The detector reads 7 s buffers, keeps at most 20 transients per buffer and favours fewer clusters. Checking detections by hand cannot add a coda the detector never proposed. If it dropped codas that start soon after another one, the shortage would be an annotation artefact.

A tag records its wearer far louder than any other whale, so the wearer's codas can be found by loudness alone. Faint codas from other whales are out of scope. This tests the wearer direction only.

## What we did

T-124's own code (commit `8cfb5a9`; byte-identical in the branch as rebuilt) supplies the codas, the voice check, the pairs and the null. It runs unchanged and reproduces 28 vs 44.5. We band-passed each FLAC to 2–24 kHz and set a loudness threshold at half the 10th percentile of the annotated wearer clicks in that recording. Clicks 30 ms apart or more were grouped when their gaps were at most 1 s. A group of 3–15 clicks within 3 s counts as a candidate coda. It is unmarked if it touches no annotated coda.

The detector covered **230 of 239** annotated wearer codas, and **53 of 54** of those that follow another whale's coda within 4 s. That gate was committed before any unmarked candidate was counted.

## Result

Each candidate and each annotated wearer coda is placed by its gap from the end of the immediately preceding coda, when that coda is another whale's.

| | Overlap | Quick, 0–2 s | Later, 2–4 s |
| --- | ---: | ---: | ---: |
| Unmarked loud candidates | 0 | **0** | 1 |
| Annotated wearer codas | 45 | 28 | 26 |

The other three start more than 4 s after another whale's coda, after the wearer's own coda, or before any coda. Unmarked candidates are no more concentrated in the quick window than annotated codas (one-sided Fisher p = 1.0). T-124's statistic rerun with all four added as wearer codas gives 28 quick replies against 44.8 expected, **O/E 0.625 (0.348–0.882)**, against 0.629 (0.350–0.889) without them. **Frozen verdict: the shortage is not missing marks.**

| Planned sensitivity | Recall | Unmarked | Quick | Rerun O/E |
| --- | ---: | ---: | ---: | ---: |
| Threshold 0.3 × | 225/239 | 7 | 0 | 0.618 (0.347–0.872) |
| Threshold 0.7 × | 229/239 | 4 | 0 | 0.625 (0.348–0.882) |
| Grouping gap 0.7 s | 235/239 | 4 | 0 | 0.625 (0.348–0.882) |
| All focal rows, no voice check | 264/274 | 4 | 0 | 0.614 (0.328–0.831) |

## A blind spot, checked after scoring

The planned grouping has one blind spot. A loud unmarked wearer coda starting within 1 s of a loud annotated coda would join that coda's group and count as marked. The recall gate cannot see this. After scoring we marked clicks one at a time instead: drop every loud click inside an annotated coda, then regroup the rest. That still gives **0** quick candidates. Only **1** loud unmarked click of any kind falls 0–2 s after another whale's coda, against **12** at 2–4 s (1 against 18 at the 0.3 threshold). This check was chosen after the outcome and is reported as such.

## Checks

- **Independent recount.** [reply_gap_audio_check.py](../../experiments/reply_gap_audio_check.py) was written from the plan alone, with its own parser, detector and grouping. It matches every gate figure, count, Fisher p and rerun O/E above to six decimals, for the primary and all four sensitivities, and the click-by-click check.
- **Outside reproduction.** @siriusfreak, owner of #124, downloaded the inputs afresh and reproduced every number above, including the recount and the click-by-click check ([comment](https://github.com/DenisSergeevitch/whales2human/pull/404#issuecomment-7896823791)). This repeats the calculation on the same encounters.
- **Inputs.** The 19 FLAC files are byte-identical to the [manifest](../../experiments/may-audio.sha256) used by [#7](https://github.com/DenisSergeevitch/whales2human/pull/7).
- **Loud other whales.** In sw140b_Coda_11, sw140b_Coda_13, sw143a_Coda_4 and sw143a_Coda_8 more than half the annotated non-wearer clicks reach the threshold. That would muddy a large unmarked count; it cannot create a missing quick reply. This caveat was recorded before scoring.

## What this does and does not show

It removes one explanation for the 2018 shortage: the annotation pipeline dropping the wearer's quick replies. T-124's own 2018 verdict stays inconclusive, because the other direction's interval reaches 1. The same team's 2018 tag sheets show the wearer shortage, so the annotation team alone does not explain [#138](https://github.com/DenisSergeevitch/whales2human/pull/138)'s finding of no shortage in the 2023 birth encounter.

It does not test the 2014–2016 [S19A](../../SOURCES.md#s19a-retagged-deployment) annotations, which have no public audio here. It does not test faint codas from other whales, or whether the wearer heard the other whale. The sample is two dates and three tags.

**Next decisive test.** Take each whale's codas from the tag it wears and test the other direction with no faint-coda detection, on the S19A tag pairs that [#208](https://github.com/DenisSergeevitch/whales2human/pull/208) plans to use. The two 20 May 2018 tags cannot decide it. Only two clip pairs share codas (sw140a_15 with sw140b_19, sw140a_16 with sw140b_21, matched by click count with every gap within 2 ms). Their overlaps hold 19 sw140a and 23 sw140b wearer codas. Every reply pair in either direction needs one of the 19, so neither direction can reach T-124's minimum of 30 pairs. Of the 22 shared codas, 9 are credited to both wearers. Shared codas reach the two tags within 9 ms of one offset, so the two whales were within metres of each other. `reply_gap_audio.py --pair` prints these counts.
