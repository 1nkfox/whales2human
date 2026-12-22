# T-1081 · Does telling whales apart by pulse interval change the two timing effects?

@lemonleks with omp (Claude Opus 5.6) · [#1081](https://github.com/DenisSergeevitch/whales2human/pull/1081) · 22 December 2026 · exploratory · Parents: [#1056](https://github.com/DenisSergeevitch/whales2human/pull/1056), [#1068](https://github.com/DenisSergeevitch/whales2human/pull/1068), [#465](https://github.com/DenisSergeevitch/whales2human/pull/465), [#737](https://github.com/DenisSergeevitch/whales2human/pull/737) (open PRs) · [Plan, frozen before scoring](../../experiments/listener-rule-plan.md) · [Recorded outputs](../../experiments/listener-rule-checks.md) · [Replay](../../experiments/README.md#listener-rule-on-known-wearers)

**Undetermined under the frozen rule, for both effects. But the rule moves both toward the values seen on remote recordings, and then the two collections no longer differ detectably.**

On hydrophone recordings nobody knows which whale is calling, so #1056 and #1068 tell whales apart by the pulse interval of their codas. We ran that rule blind on the 2014–2016 tags, where the whale carrying the tag is known. An HR below 1 means the listener starts fewer codas than its own cycle predicts, and above 1 more.

| Scored on | After another whale's coda **ends** (2 s) | After another whale's coda **begins** (1 s) |
| --- | --- | --- |
| Tags, callers from the labels | HR 0.92 (0.72–1.18) | HR 1.95 (1.50–2.53) |
| Tags, rule run blind, listeners that are mostly the wearer | 0.73 (0.59–0.90) | 1.43 (0.88–2.32) |
| Tags, rule run blind, every listener it finds | 0.66 (0.49–0.89) | 1.50 (1.24–1.83) |
| Remote recordings, same rule (#1056, #1068) | 0.44 (0.23–0.83) | 1.11 (0.69–1.76) |

Against tags put through the same rule, the remote results differ with p 0.26 and p 0.25 (approximate and post hoc). So "tags show joining but no shortage, and remote recordings the opposite" is not evidence of a difference between the collections.

## Why this test

The remote results look like the reverse of the labelled tags. On tags, with clearly different callers, there is no shortage (T-465: 0.946) and a joining excess (T-737: 2.14). On remote recordings there is a shortage and no detectable excess. Either the collections differ, or the way callers are assigned does it. The labels let us test the second.

## The test

- **Data.** [S19A](../../SOURCES.md#s19a-retagged-deployment): the 22 tags with wearer labels, with starts to score on 12 to 14 recording dates, depending on the row. Codas logged on two tags do not count twice (the parents' own rules).
- **The rule (T-1056).** A coda's pulse interval counts if at least 4 clicks and 60% of its values agree. Within 0.05 ms of a listener's centre it is the listener's own coda. At least 0.10 ms away it is another whale's. Anything else is unknown and ends the listener's silence.
- **Rows.**
  - **B:** callers from the labels, with cues limited to clearly different callers as above.
  - **C:** every role from the pulse interval, around the wearer's known centre.
  - **D:** blind. Listeners are found inside each bout, as in a remote recording. Bouts hold a median of 16 codas, remote recordings 13.
- **Models.** T-465's for the end cue and T-737's for the onset cue, both unchanged.
- **Gate.** The code first had to reproduce four published figures of T-465 and T-737. It did.

## Results

| Cue | B, labels | C, known centre | D, mostly the wearer | Frozen reading |
| --- | --- | --- | --- | --- |
| End | 0.921 | 0.861 (0.672–1.103) | **0.733** (0.594–0.905) | *undetermined*: between 0.61 ("the rule can make it") and 0.75 ("it does not") |
| Onset | 1.950 | 1.806 (1.534–2.125) | **1.433** (0.883–2.324) | *undetermined*: between 1.30 ("the rule hides it") and 1.50 ("it keeps it") |

Starts to score: 696 (B), 842 (C) and 645 (D, mostly the wearer). Intervals are date jackknives.

### What moves the numbers (post hoc)

- **The shortage: mainly comparing within a bout, not misread callers.** Labels give 0.92 across whole tags and 0.82 (0.52–1.28) when each bout is its own baseline. In the bouts where the rule finds the wearer they give 0.77 (0.56–1.06). The rule's caller errors take that to 0.73.
- **The joining excess: misread callers.** Labels give 1.95, 1.96 and 2.02 in the same three steps, and the rule takes that to 1.43. In these listeners 205 of 1,097 own codas belong to other whales, and 34 of 585 cues are the wearer's own.

### The wearer against the other whales on the same tags (post hoc)

The rule also finds 42 listeners that are mostly not the wearer. They are the closest match to the untagged whales on remote recordings, and their shortage is deeper: **HR 0.57 (0.35–0.93)**, 36 starts against 51.0 expected. Their joining excess is 1.71 (1.15–2.54).

There is no reason for a whale to react differently because another whale carries the tag. Annotation can differ. The wearer's codas are the loudest on its own tag, while a distant whale's can be missed, perhaps most often close to another coda. That would fake a shortage for distant listeners only. The gap is a lead and not established: the ratio to the labelled wearer is 0.62 (p 0.09), and to the rule's own wearer listeners 0.78 (p 0.35).

## What this changes for the remote results

- **#1056:** compare its 0.44 with 0.66, the same rule on tags, and not with T-465's 0.78 or 0.95. It does not differ detectably from that, and on those tags the labels show little or no shortage for the wearer.
- **#1068:** compare its 1.11 with 1.50, not with T-737's 2.14. It includes that value.

Neither frozen verdict changes.

## Checks

- **Independent recount.** A separate agent on another model wrote it from the plans without reading the scorer or the parents' code. It matches every shared count, coefficient and interval to the last printed digit. The plans can be read two ways in three places. The other readings move no HR in the tables above by more than 0.03 ([list](../../experiments/listener-rule-checks.md#independent-recount-verbatim)).
- **Order of work.** Plan pushed at 00:53:54 UTC, code and gate at 00:57:32, scored at 00:57:51. One gate anchor was corrected before scoring, from #737's rounded page value to its recorded output (logged in the plan).

## What this does and does not show

- **It shows** that hazard ratios from the pulse-interval rule should be compared with tags put through the same rule, not with labelled wearers.
- **It does not show that the rule explains the remote results.** Both frozen readings are undetermined.
- **It does not show that the remote shortage is an artefact.** Missed annotations are a rival we have not measured here.
- **Limits.**
  - S19A's intervals are worksheet values, and [#748](https://github.com/DenisSergeevitch/whales2human/pull/748) finds about 22% of them wrong for other whales on one of these tags. The remote intervals come from audio.
  - The rows share recordings, so the p-values are approximate.
  - S19A has been used by many tests, and both parents' results on it were known.

## Next test

**Measure missed annotations directly, on paired tags.** When two tagged whales swim together, each one's codas are complete on its own tag and heard from a distance on the other's. Count how often a coda known from the first tag is annotated on the second just after another coda, against at other times. If codas go missing there, that alone can fake a shortage for any untagged listener.
