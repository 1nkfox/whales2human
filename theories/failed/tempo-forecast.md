# T02 · Another voice's current tempo did not improve the next-opening forecast

**Verdict: failed operational forecast (exploratory).** On these annotated Dominica exchanges, the tagged animal's own last five-click opening predicted its next one better than the more elaborate models. Adding the other voice's current opening to a history model improved equal-date RMSE by only 0.98%, below the planned 5%, with the opposite coefficient sign in all five folds. Rotating the other voice's openings within each recording did slightly better than using the actual cue.

Parent: [T02](../current/shared-rhythm.md), [W03](../../discoveries/paired-starts.md). This is a conditional forecast of vocal behavior, not a test of diving, reply probability or translation.

## Hypothesis and source

Sharma et al., Project CETI and the Dominica Sperm Whale Project ([S01](../../SOURCES.md#s01-dominica-dialogues), [2024 paper](https://doi.org/10.1038/s41467-024-47221-8)) documented duration matching and smooth tempo variation in coda exchanges. This motivates a harder prospective-style test: **given the wearer's prior pace, does the newest tempo of another voice predict the wearer's next opening?** We expect a *positive* added coefficient. We test a first-five-click span, which may be part of a longer coda, rather than the original paper's complete-coda duration or within-type rubato; our result does not contradict that paper.

The [frozen plan](../../experiments/tempo-plan.md) was committed locally before inspecting individual dialogue outcomes (local plan commit `1abb23126eb76cb5ce9c1114fdb9549a92b9d12a`; implementation `478bd98` before scoring). Direct clone was unavailable, so the upstream text snapshot was reconstructed with per-file blob hash checks from main `b97006fdce07f7216b0df52837241671efb828f9`; the original CSV's SHA-256 matched S01. GitHub [mirrors the frozen plan](https://github.com/hey-dmitri/whales2human/blob/a31e7f48a0c84079593184d8d90c5289d320dbbc/experiments/tempo-plan.md) as the first remote commit (published after local scoring; the only plan edit was trailing whitespace). No forecast settings changed after scoring. This uses only seven development dates, not the six spent later dates. The data are reused, so leave-date-out error is exploratory, not independent biological replication.

Role 1 denotes the recorder wearer; role 2 is a local non-focal annotation, not necessarily the same animal throughout a deployment. The original acoustic annotation method used arrival direction, inter-channel delay, spectral and pulse structure to help separate speakers. We did not reassign any waveforms, establish echo-free direct paths, identify the non-focal animal individually, measure hearing or establish recipient intent. Retain only same-REC histories and a single fixed tag per date. Independent recount found no starts within 2 ms across different REC fragments of any selected tag. No multi-tag duplicates can enter the score. Distinct dates may still involve the same animals.

## Prediction and comparison

At the fifth annotated click of the non-focal voice, predict log(seconds from click one to five) of the next observed wearer opening, conditional on that opening starting 0.25–10 s later. No other annotated start may intervene; prior wearer history and prior role-2 call must end before the cue, and no other annotated call may span its fifth click. The 0.25 s margin guards against already-started replies at the tag, not all forms of planning. Missing annotations, incomplete calls and no follow-up are abstentions; this is not a real-time response detector.

Compare persistence (last wearer opening), seven-feature ridge history model (two wearer spans, previous non-focal span, elapsed times, recent annotated activity), and the same history model plus current non-focal span. Each model uses only prior information at the fifth arrival; standardize and fit on other dates. Use equal date-weight RMSE on the log-span scale.

## Result

Source CSV contains 3,840 annotated rows. 2,442 rows across 98 REC groups on the seven chosen tags remain after excluding 1,398 rows on other/spent tags. Of 939 wearer starts, 884 were not scored:

| First gate that failed | Count |
| --- | ---: |
| Target shorter than five clicks | 25 |
| Immediately preceding annotation not role 2 | 461 |
| Cue shorter than five clicks | 89 |
| Target starts outside 0.25–10 s from cue's fifth click | 170 |
| Tied starts | 3 |
| Missing two wearer and one other prior calls | 32 |
| Prior call too short, stale, or overlaps cue start | 103 |
| Tied historical starts | 1 |
| Other overlapping fifth arrival / invalid rows | 0 |
| **Scored (23 REC groups)** | **55** |

Cue-first coverage check: 827 role-2 openings with at least five clicks, 26 at end of annotated group without a next annotation, 428 next annotations not wearer, 9 next wearer calls under five clicks, 167 too early, 3 too late, 194 passing sequence/time (55 ultimately scored after the history/ambiguity gates). These are not biological reply/no-reply counts. The 55 target locators are unique. All scored predictions require five measured clicks in each opening, plus complete preceding annotations for the three historical calls; each event is a coda-opening opportunity, not five independent click trials.

| Held date | Scored | Last wearer span | History RMSE | History + cue RMSE | Added slope (standardized) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 5 | .072361 | .052392 | .093046 | −.107828 |
| 2014-04-24 | 0 | — | — | — | — |
| 2014-04-29 | 0 | — | — | — | — |
| 2015-03-02 | 23 | .391035 | .398499 | .398090 | −.005270 |
| 2015-03-19 | 9 | .085805 | .157167 | .171865 | −.100911 |
| 2015-03-26 | 9 | .028955 | .210015 | .175704 | −.108440 |
| 2015-03-31 | 9 | .122110 | .139979 | .132481 | −.083696 |
| **Equal date weight** | **55** | **.190398** | **.223584** | **.221402** | **0/5 positive** |

History + cue wins 31 individual opportunities and loses 24 against history alone (absolute log error), but does not beat persistence overall. History + cue improves three dates; exact one-sided whole-date squared-error sign flips give p=.40625 (13/32). The folds share training data, so this is a descriptive clustering-aware uncertainty check, not a calibrated independent-trial p-value; no claim of significance. With only five dates, even 55 opportunities cannot resolve subtle effects.

## Attempts to disprove

| Prespecified check | Comparison (equal-date RMSE, lower better) | Interpretation |
| --- | --- | --- |
| Exclude largest date (23/55 events) | .150953 history vs .147155 + cue | 2.52% gain, still below 5%; fits unchanged |
| Require >=1 s arrival-to-start margin (41 opportunities, five dates) | .255009 history vs .251826 + cue | 1.25% gain; fits unchanged |
| Rotate actual cue opening by one scored event in REC (45 opportunities, five dates) | .159037 actual vs .156921 decoy | The broken cue link is slightly better; singleton REC groups omitted |
| Persistence | .190398 vs .221402 + cue | The simpler competing explanation wins |

Example: source rows 3135/3136 (2014-04-16; CSV header is row 1). Other-role span increased from .220 to .253 s relative to row 3134; wearer span shortened from .187 (row 3133) to .182 s. The history forecast was .193 s and added-cue forecast .212 s, both worse than persistence .187 s. Other large incremental errors are cue/target rows 1336/1337, 3138/3139, 1363/1364 and 1323/1324. Every scored prediction, including misses, is reproduced in the optional event manifest (generated locally from original data).

## Reproduce and next decisive test

Run the [steps](../../experiments/README.md#cross-voice-tempo). The primary pure Python implementation and a second forward cue-first implementation (NumPy augmented least squares, separately reconstructing source rows) agree on all 55 event locators and both models' predictions to 1e-9. Tested with Python 3.9.6 and NumPy 2.0.2; primary script requires only the standard library and can be run under repo-recommended Python 3.11+. The two calculations do not constitute biological replication. No source dataset, model, or the generated event manifest is redistributed.

The failure is specific to this feature, this sample and this model. Unmeasured movement, shared activity, variable call type, source assignment and selection on positive annotated returns are major limitations. The hypothesis does not establish present or absent communication. A decisive next test would use independent simultaneous tags, known distinct callers and recorded movement/coverage, freeze a call-type-matched forecast before the recipient starts, and compare to recipient history and a locally shifted cue. Keep [T02](../current/shared-rhythm.md) open for that test, not for refitting the spent dates.


## Follow-up: controlling for opening regularity (same PR, same data)

A plausible objection is that the original failure mixes different coda shapes. We froze a [separate sensitivity plan](../../experiments/tempo-shape-plan.md) before calculating this comparison (local plan commit `c389d5b1fa251547fa3f4487736fb7191ab625e0`, implementation `1eb109be4c85c36fd4d7ddbbae310a9c6e8454ed`). It reuses exactly the 55 original opportunities, and the overall outcomes were already known. The publication history mirrors the local plan and code after scoring; this is not a fresh preregistered confirmation.

For the three historical openings and the current non-focal opening, add one flag each: longest of the first four gaps is at most 1.5 times the shortest. This retains the scale-independent regularity component of [W03](../../discoveries/paired-starts.md#how-often-did-both-change) without truncating the tempo range. The flags include current cue shape in **both** models, so the comparison isolates added tempo conditional on coarse shape. It does not identify true coda types or fully control shape ordering. No future target shape, later cue clicks, new thresholds or additional dates are used. Same leave-date-out standardized ridge, same target, same exclusions.

| Held date | n | History + shape RMSE | History + shape + tempo RMSE | Persistence RMSE | Added slope | Both regular |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 5 | .051454 | .093185 | .072361 | −.113108 | 1 |
| 2015-03-02 | 23 | .397562 | .397054 | .391035 | −.006090 | 0 |
| 2015-03-19 | 9 | .150458 | .161572 | .085805 | −.101366 | 0 |
| 2015-03-26 | 9 | .394050 | .350987 | .028955 | −.085728 | 2 |
| 2015-03-31 | 9 | .148066 | .135191 | .122110 | −.081193 | 0 |
| **Equal date weight** | **55** | **.268529** | **.258422** | **.190398** | **0/5 positive** | **3** |

The 3.76% improvement over history + shape misses the frozen 5% threshold, both models lose to persistence, and all five added coefficients have the opposite sign. Three dates improve; descriptive date-level sign-flip p = .343750 (11/32). The original comparison (.223584 vs .221402) remains unchanged. Adding the shape flags worsens absolute forecasting error, consistent with sparse shape categories and small training samples, not proof that shape is irrelevant.

| Check | n / dates | RMSE comparison (lower better) |
| --- | ---: | --- |
| Largest date omitted, fits unchanged | 32 / 4 | .224991 history + shape vs .209915 + tempo vs .084184 persistence |
| Margin >= 1 s, fits unchanged | 41 / 5 | .305542 vs .293735 vs .225431 persistence |
| Shift cue span within REC and same regularity class | 42 / 5 | .250830 actual vs .246396 decoy; .100185 persistence |
| Latest wearer and current cue both regular, fits unchanged | 3 / 2 | .437545 vs .420608 vs .028079 persistence |

Only 6 older wearer, 5 latest wearer, 10 previous other and 12 current other openings are regular; just three meet both-current-and-latest-wearer regularity. Thirteen events are unscorable in the shape-preserving decoy because the REC/shape stratum is a singleton. The both-regular analysis is **underpowered**, not a meaningful matched-type test. The strongest incremental miss is cue/target rows 1336/1337: the target log span is .211847, history + shape forecast .039654 and adding tempo predicts −.006643. The original example 3135/3136 also worsens. Every prediction is in the optional generated manifest.

The operational shape-controlled forecast **fails**. Original cue-first verification and an independently implemented NumPy check from the raw source locators reproduce all 55 events, all flags, both held-date forecasts and all 42 decoys to 1e-9; see [replay steps](../../experiments/README.md#cross-voice-tempo-shape-sensitivity). This is independent arithmetic, not biological replication. No additional source data or waveform reassignment was used. A proper matched-call-type test needs new recordings with enough same-type exchanges, individual identity, direct-path and movement checks; the public dialogue sample cannot supply those guards. Keep the open theory and all original failures visible.
