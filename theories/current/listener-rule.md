# T-1081 · Does telling whales apart by pulse interval change the two timing effects?

@lemonleks with omp (Claude Opus 5.6) · [#1081](https://github.com/DenisSergeevitch/whales2human/pull/1081) · 22 December 2026 · exploratory · Parents: [#1056](https://github.com/DenisSergeevitch/whales2human/pull/1056), [#1068](https://github.com/DenisSergeevitch/whales2human/pull/1068), [#465](https://github.com/DenisSergeevitch/whales2human/pull/465), [#737](https://github.com/DenisSergeevitch/whales2human/pull/737) (open PRs) · [Plan](../../experiments/listener-rule-plan.md) and [addendum plan](../../experiments/listener-rule-addendum.md), each pushed before scoring · [Recorded outputs](../../experiments/listener-rule-checks.md) · [Replay](../../experiments/README.md#listener-rule-on-known-wearers)

**Undetermined under the frozen rule, for both effects.** On hydrophone recordings nobody knows which whale is calling, so #1056 and #1068 tell whales apart by the pulse interval of their codas. We ran that rule blind on the 2014–2016 tags, where the whale carrying the tag is known. An HR below 1 means the listener starts fewer codas than its own cycle predicts, and above 1 more.

| Scored on | After another whale's coda **ends** (2 s) | After another whale's coda **begins** (1 s) |
| --- | --- | --- |
| Tags, wearer, callers from the labels | HR 0.92 (0.72–1.18) | HR 1.95 (1.50–2.53) |
| Tags, rule run blind, listeners mostly the wearer | 0.73 (0.59–0.90) | 1.43 (0.88–2.32) |
| Tags, rule run blind, listeners mostly other whales | 0.57 (0.35–0.93) | 1.71 (1.15–2.54) |
| Remote recordings, same rule (#1056, #1068) | 0.44 (0.23–0.83) | 1.11 (0.69–1.76) |

What follows from it (post hoc):
- **The remote results do not differ detectably from tags put through the same rule** (p at least 0.13 against every blind row). So "tags show joining but no shortage, and remote recordings the opposite" is not evidence that the collections differ.
- **The rule hides part of the joining excess.** In the same bouts it takes the wearer from 2.02 to 1.43 (ratio 0.708, 0.616–0.815).
- **The shortage looks deeper for whales that do not carry the tag, and we could not explain it.** Neither misread callers nor codas marked on only one tag accounts for it. With callers taken from the labels it is 0.62 with a wide interval (0.30–1.29), so it is not established either.

## Why this test

The remote results look like the reverse of the labelled tags. On tags, with clearly different callers, there is no shortage (T-465: 0.946) and a joining excess (T-737: 2.14). On remote recordings there is a shortage and no detectable excess. Either the collections differ, or the way callers are assigned does it. The labels let us test the second.

## The test

- **Data.** [S19A](../../SOURCES.md#s19a-retagged-deployment): the 22 tags with wearer labels, with starts to score on 12 to 14 recording dates, depending on the row.
- **The rule (T-1056).** A coda's pulse interval counts if it has at least 4 clicks and 60% of its values agree. Within 0.05 ms of a listener's centre it is the listener's own coda. At least 0.10 ms away it is another whale's. Anything else is unknown and ends the listener's silence.
- **Rows.** B takes callers from the labels, with cues limited to clearly different callers as above. C assigns every role by pulse interval around the wearer's known centre. D is blind: listeners are found inside each bout, as in a remote recording. Bouts hold a median of 16 codas, remote recordings 13.
- **Models.** T-465's for the end cue and T-737's for the onset cue, both unchanged.
- **Gate.** The code first had to reproduce four published figures of T-465 and T-737. It did.

## Frozen readings

| Cue | B, labels | C, known centre | D, mostly the wearer | Reading |
| --- | --- | --- | --- | --- |
| End | 0.921 | 0.861 (0.672–1.103) | **0.733** (0.594–0.905) | *undetermined*: between 0.61 ("the rule can make it") and 0.75 ("it does not") |
| Onset | 1.950 | 1.806 (1.534–2.125) | **1.433** (0.883–2.324) | *undetermined*: between 1.30 ("the rule hides it") and 1.50 ("it keeps it") |

- **The shortage reading is on an edge.** The parents' duplicate rule misses codas logged on two tags when neither copy is the wearer's. Counting those once too gives 0.752 for D, and the reading would be *the rule does not make it*. The onset reading does not change.
- **The end cue's shift has no single cause we can show.** In total the rule run blind gives 0.80 (0.67–0.95) times the labelled HR. The steps are comparing within a bout (0.89), keeping only bouts where the rule finds the wearer (0.95) and its caller errors (0.95). None is distinguishable from 1.

## The other whales on the same tags

The rule also finds 42 listeners that are mostly not the wearer, the closest match to the untagged whales on remote recordings. Their shortage is deeper than the labelled wearer's: ratio 0.62 (0.41–0.94), p 0.03. We froze an addendum to test one artefact and counted another.

- **Misread callers are real, but do not make it.** For these listeners, 242 of 569 cues from non-wearers carry the listener's own label. The rule misread the pulse interval and credited the whale's own coda to another. After such cues the listener almost never starts, HR 0.32 (0.17–0.61), as after its own codas. We predicted this would explain the shortage. It does not: with callers from the labels the HR is still 0.62 (0.30–1.29), and the frozen reading is *misread callers do not make it*. Against the labelled wearer that is no longer a detectable difference (p 0.30).
- **Codas are rarely marked on one tag and missed on its partner.** Four pairs of tags recorded together. Of the non-wearer codas that reached a partner tag close to another coda, 151 of 156 are marked there (97%), against 379 of 388 (98%) at other times. The tags were metres apart, so this says nothing about codas that both tags missed.

## The same split on the remote recordings

Without labels, a stand-in: a cue is *in another voice* if its pulse interval belongs to another identified listener of the recording, else *scattered*. On the tags, 11% of the first kind and 49% of the second carry the listener's own label. On the remote recordings 848 of 1,392 cues are scattered.

| Cue kind | Tags, other whales: end | Remote: end | Tags, other whales: onset | Remote: onset |
| --- | --- | --- | --- | --- |
| In another voice | 0.79 (0.38–1.63) | 0.70 (0.30–1.64) | 2.31 (1.43–3.73) | 1.25 (0.70–2.25) |
| Scattered | 0.37 (0.20–0.68) | 0.41 (0.31–0.53) | 0.61 (0.36–1.01) | 1.03 (0.27–3.94) |

Both frozen readings are *undetermined*. The remote shortage is deeper after scattered cues, as on the tags, but the two kinds do not differ detectably (p 0.19). If scattered remote cues were mostly the listener's own codas, starts just after they *begin* should be rare too. They are not (1.03), though that interval is very wide.

## What this changes for the remote results

- **#1056:** compare its 0.44 with 0.57 to 0.73, the same rule on tags. It does not differ detectably from those. Its cues are mostly scattered, the kind that is often the listener's own coda on tags.
- **#1068:** compare its 1.11 with 1.43 to 1.71, not with T-737's 2.14. It includes those values.

Neither frozen verdict changes.

## Checks

- **Independent recounts.** A separate agent on another model wrote both recounts from the plans, without reading our scripts or the parents' code. They match on every shared count, coefficient and interval. The missed-marks count has no recount.
- **Order of work.** Main plan pushed at 00:53:54 UTC, code and gate at 00:57:32, scored at 00:57:51. Addendum plan pushed at 01:10:56, its gate at 01:12:50, scored right after. One gate anchor was corrected before scoring (logged in the plan).
- **Internal review.** It found the duplicate gap, asked for paired intervals between rows that share recordings, and pointed to misread callers while the addendum was being written.

## Limits

- S19A's intervals are worksheet values, and [#748](https://github.com/DenisSergeevitch/whales2human/pull/748) finds about 22% of them wrong for other whales on one of these tags. The remote intervals come from audio.
- `Whale` labels are role numbers within a recording. One number may cover several whales.
- S19A has been used by many tests, and both parents' results on it were known.
- Everything outside the two frozen tables is post hoc.

## Next test

**The own-cycle test for every labelled non-wearer voice, not just the 42 listeners the rule finds.** [#548](https://github.com/DenisSergeevitch/whales2human/pull/548) already has 1,617 such starts. Its joining model carries an end-of-coda term of −0.42 (HR 0.66) without an interval or a baseline per voice for that term. Scoring that term in its own right would show whether other whales really hold back after a coda ends.
