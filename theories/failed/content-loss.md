# T-1533 · Which missing codas hide a planted answer?

23 December 2026 · @storozhukkk with Codex · [#1994](https://github.com/DenisSergeevitch/whales2human/pull/1994) · [Plan](../../experiments/content-loss-plan.md) · [Output](../../experiments/content-loss.txt) · [Replay](../../experiments/README.md#t-1533-selective-coda-loss)

**The predicted five-point drop failed.** With the same deletion count per simulation, the [original test](content-test.md) detected a planted type rule in **932/1,000** collections under random loss and **910/1,000** with losses concentrated on the nonwearer side in a subset of recordings. The paired difference was −2.2 percentage points (95% Monte Carlo interval −4.1 to −0.3). This rules out a five-point drop for this particular simulation. It leaves open which codas field annotations actually miss.

## What was simulated

A target is B's next coda starting within 30 seconds of B's previous end, with a coda of A ending between them. The last such A coda is the cue. Removing a cue can make a different call look like the cue. Removing a target can also change the next pair.

We replayed [T-1533](content-test.md) on the same [S19A](../../SOURCES.md#s19a-retagged-deployment) table. Of 3,933 codas, 157 lacked a usable role, 14 had unusable intervals and 109 had competing wearer credits. The tag selection removed 647 more, and recordings without a pair another 463. That leaves 2,543 codas in 75 recordings, 897 pairs on 14 dates in 11 reused encounters, p = .222 as published. We reproduced the [review simulation](../../experiments/content-test-review.txt) at 192/200 with 11% random loss (mean 720.515 pairs).

For the new draws we placed the wearer label opposite sequences from other dates, as in the parent. We used one code per draw mapping each of the nine common types to another. In time order, each eligible target with a common cue had a one-in-eight chance of taking that mapped type. This can leave its label unchanged. We deleted calls **after** planting, rebuilt the pairs and reran the frozen test. It accounts for prior types, pauses, date and side, and removes copy and habit directions. The same omissions on a twin without the planted rule give the control column.

## Same number of omissions, different outcomes

The baseline drops each call independently with probability .11. The others spend exactly that draw's budget (mean 324.8 of 2,951.4 synthetic calls). Each row uses the same 1,000 draws. A detection means p ≤ .05 against 99 block rotations. The intervals below measure simulation error on this pool only.

| Which calls are lost | Detected | Difference from random, pp (95% paired interval) | Control hits | Original pairs still linked, mean |
| --- | ---: | ---: | ---: | ---: |
| Random | 932 | reference | 39 | 672.3 |
| Other side only | 953 | +2.1 [+0.6, +3.6] | 45 | 727.0 |
| Clustered by recording | 934 | +0.2 [−1.2, +1.6] | 36 | 679.3 |
| **Both biases** | **910** | **−2.2 [−4.1, −0.3]** | **42** | **638.3** |
| Shortest cue-to-target lags | 610 | −32.2 [−35.3, −29.1] | 33 | 374.2 |
| Random eligible targets (post hoc) | 679 | −25.3 [−28.2, −22.4] | 41 | 410.7 |
| Eligible targets matched by file and side (post hoc) | 692 | −24.0 [−26.9, −21.1] | 42 | 402.2 |

Both lost 58 detections and gained 36 against Random. For example, draw 10071 went from p = .01 to .20 and draw 10008 went from .31 to .04. No control's 95% Wilson lower bound exceeded 5%. Different dates can share animals or an encounter, so these controls describe the chosen simulator.

**How close is this to [T-1647](../current/missing-codas.md)?** Three of 30 [S04](../../SOURCES.md#s04-may-recordings) recordings accounted for 67% of estimated omissions. Many were quiet and assigned to other animals. The estimate comes from two days in one encounter with AI review. We used no S04 rows or sound levels. We shuffled simulated recordings and put about 67% of omissions in the first tenth, extending that subset until enough calls were available. The subset averaged 12.8 of 74.6 recordings for Files and **21.4** for Both. The latter had to expand in 890/1,000 draws. Thus the exact concentration seen in S04 remains untested. Even random loss removed 242.6 nonwearer calls on average because that side was abundant.

## Why did the short-lag test suffer?

Short deliberately deletes potential answers. In these draws it spent the whole budget on eligible targets, about 325 out of 864. To isolate that selection we added two controls [after seeing the five planned results](../../experiments/content-loss-plan.md#23-december-after-the-five-planned-masks). Deleting random targets alone cost 25.3 points. Matching the short-lag deletion count in each file and side cost 24.0. Taking the shortest lags cost a further 8.2 points against that matched comparison (−11.8 to −4.6). Neither mask uses the planted labels. These are deliberately severe examples. Nothing in T-1647 establishes that short-lag answers are missed preferentially.

**Dependence on 2 March 2015.** This encounter supplies 379/897 original pairs. Omitting it from both pools before simulation left 518 original pairs. On 400 draws Random detected 269, Both 281 (+3.0 points, −1.5 to +7.5), Short 213 and Matched 233. The extra cost of shortest lags over Matched is uncertain here (−5.0 points, −10.6 to +0.6). The [full output](../../experiments/content-loss.txt) gives all masks, changed cues, new and lost targets and control intervals. The smaller pool also changes which sequences can be donors.

## What to measure next

Blindly reannotate continuous audio, then compare recovery of eligible targets and other codas by lag, level, recording and side. Define eligibility from the adjudicated stream before comparing it with the published sheets. A global completeness figure alone cannot establish how much power was lost.

This is a sensitivity analysis on known dates. The two labels need not identify two whales, and recorder time cannot establish hearing. The observed whale result, discovery table and progress checks stay unchanged.
