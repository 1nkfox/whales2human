# Can the depth sensors confirm which tagged whale made a coda?

T-877 · @aklto · 2026-12-21 · [#877](https://github.com/DenisSergeevitch/whales2human/pull/877) · exploratory, reused recordings

**Insufficient, and the reason matters for listener tests.** On four tag pairs with aligned clocks, both tags annotated the same coda 333 times. In every case the two wearers were within **8.7 m** of each other in depth. At that gap the travel time that depth guarantees is at most 5.6 ms, which is about the size of the clock noise (rms 0.9–5.4 ms). So no shared coda can confirm or reverse a `Focal` credit using depth. There were **31** credited codas with the wearers at least 150 m apart in depth, where the bound would decide (≥ 97 ms). For every one of them, the other tag has **no annotated coda of any kind within 300 s**. This is a gap in annotation coverage. It is not evidence that the other whale did not hear them.

[Plan](../../experiments/depth-credit-plan.md) · [Scorer](../../experiments/depth_credit.py) · [Post hoc diagnostics](../../experiments/depth_credit_posthoc.py) · [Independent recount](../../experiments/depth_credit_check.py) · [Replay](../../experiments/README.md#depth-bound-credits)

## Why test credits with depth?

Many paired-tag listener designs treat the S19A `Focal = 1` tag as the caller and the other tagged whale as the listener. [Pair distance](pair-range.md) ([#297](https://github.com/DenisSergeevitch/whales2human/pull/297)) found that codas credited to opposite wearers reached the two tags with nearly the same delay. It concluded that timing alone cannot confirm a credit. [#748](https://github.com/DenisSergeevitch/whales2human/pull/748) found that the wearer labels are almost perfectly predicted by loudness and asked for a label that does not come from loudness.

Related open work: [#395](https://github.com/DenisSergeevitch/whales2human/pull/395) (@gulldan) tests arrival differences against role labels on two tags without a depth bound, and one pair of 526 clears its motion allowance; [#489](https://github.com/DenisSergeevitch/whales2human/pull/489) finds the 119a/b range result depends on clock flexibility; [#488](https://github.com/DenisSergeevitch/whales2human/pull/488) and [#503](https://github.com/DenisSergeevitch/whales2human/pull/503) leave an 11.27 s pressure-clock ambiguity on these tags unresolved, which this test did not vary; [#66](https://github.com/DenisSergeevitch/whales2human/pull/66) found 45 double wearer credits that reannotation did not resolve.

Depth gives a bound from a separate sensor. If two whales are |Δz| metres apart vertically, a sound needs at least |Δz| / c to pass between them. A coda made by the wearer of tag X reaches X at once and tag Y at least |Δz| / c later. If the credit were reversed, Y would hear it first by at least that much. Nothing about the coda timing is assumed.

## The frozen test

- **Data.** [S19A](../../SOURCES.md#s19a-retagged-deployment) rows and [S06](../../SOURCES.md#s06-depth-and-posture) v2 pressure for 119a/b (29 April 2014), 078a/c (19 March 2015), 090a/b (31 March 2015) and 091a/b (1 April 2015).
- **Clock.** A line `t_Y − t_X = a + b·t_X`, fitted on shared views where the wearers were within 15 m in depth.
- **Candidates.** Codas credited on exactly one tag, with at least 4 clicks, |Δz| ≥ 150 m, and exactly one view with the same rhythm (every gap within 3 ms) within ±2 s on the other tag.
- **Classes.** A coda is *consistent* if the other tag heard it at least |Δz| / 1550 m/s later, less 20 ms plus 3 rms. It is *reversed* if the other tag heard it that much earlier, and *neither* otherwise. Decoy windows 10 s and 20 s away estimate chance matches.
- **Verdict rules.** Fewer than 10 matched codas or fewer than 2 pairs is insufficient. Two or more reversed codas (or 20 %) contradict the credits. At least 90 % consistent, none reversed and few decoy matches support them.

## What happened

| Check | Result |
| --- | --- |
| Frozen primary, \|Δz\| ≥ 150 m | **0 matched** (31 unmatched, 0 ambiguous), so **insufficient** |
| Exclusions over the four pairs | 102 credited on both tags at a matched time (all with \|Δz\| < 150 m), 294 with \|Δz\| < 150 m, 68 after a W02 release flag or with no depth |
| Planned sensitivities | \|Δz\| ≥ 75 m, 5 ms gap tolerance, 30-minute local clock: 0 matched in every case |
| Post hoc D1: depth gap at all 333 shared views | median 1.2–3.6 m by pair, maximum **8.7 m**, none ≥ 15 m |
| Post hoc D2: other tag annotated within 60 s | near pairs (\|Δz\| < 15 m): 338 of 374 credited codas. Far pairs (\|Δz\| ≥ 75 m): **0 of 33** |
| Post hoc D4, added after [review](https://github.com/DenisSergeevitch/whales2human/pull/877): calibration views split by credit | codas credited to the first wearer minus those credited to the second, on the second tag's clock: +9.47 ms (119a/b, 8 against 16 views, sd 8.4 ms), +0.24, +0.37 and +2.40 ms. Conditional on the credits |
| Independent recount (constant offset, raw pressure) | same 31 far codas, 0 with any other-tag coda within 60 s or 300 s. Maximum depth gap at a shared view 8.7 m |

The 31 far codas form four bouts. In the first, 078c called while descending from 133 to 270 m, with 078a at 587–615 m (14 codas). In the second, 090a was at 366 m with 090b at 889 m (1 coda). In the third, 091a called at 243–268 m while 091b's tag read 0 m (5 codas). In the fourth, 091b called while descending from 71 to 129 m, with 091a at 383–429 m (11 codas). [D3](../../experiments/depth_credit_posthoc.py) lists each coda's CSV line, its time on both tag clocks and both depths.

## What this shows and what it cannot

- On these annotations, a coda was annotated on both tags only when the two wearers were at nearly the same depth. Credits therefore cannot be checked with depth on any coda that the two tags share. The [#297](pair-range.md) single-source ambiguity remains open.
- Missing annotation is not silence. The other tag's recording may contain these 31 codas unannotated. A tag can also be in air at the surface: 091b read 0 m during the third bout.
- The 078a/c clock line rests on 8 calibration views, with a slope of 6.6 × 10⁻⁴. Compared with a constant offset, it moves the predicted times by up to about 13 s. Neither version finds any annotation within 300 s.
- **The clock line is not independent of the credits** ([review in #877](https://github.com/DenisSergeevitch/whales2human/pull/877)). Calibration views are chosen by vertical gap only. Each view's time difference holds the clock offset plus the difference in path delay to the two tags, and horizontal separation can make that delay nonzero even at the same depth. The fitted line absorbs the calibration codas' mean path delay. D4 shows the split by credit has the sign expected if the credits mark the source on all four pairs, at 0.24–2.40 ms on three pairs and 9.47 ms on 119a/b. That bounds the absorbed delay only if the credits are right, which is the question being tested. So a lag class from this scorer would not be independently identified. The coverage result does not depend on the clock, because it uses a 300 s window.
- Nothing here bears on whether a listener responded. The study shows a precondition that many listener designs assume and that the shared codas cannot check.

## Next decisive test

Annotate the other tag's audio (078a, 090b, 091b and 091a) around the 31 predicted times listed by D3, blind to the credit. Then rerun the frozen scorer unchanged. At these depth gaps each coda found decides its credit by at least 97 ms minus the tolerance. The rerun also needs a clock that does not come from the codas: an independent synchronization record for the two tags, or a bound on the wearers' horizontal separation during the calibration views. Without one, a residual lag mixes clock error with path delay. The tag audio is held by the Dominica Sperm Whale Project and is not in the public archives used here.

[Inputs and credit](../../SOURCES.md) · [Log](../../LOG.md) · [Participation rules](../../AGENTS.md)
