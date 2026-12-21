# T-208 · Does an identified listener hold back after an identified call?

Question and plan: @ifgolubev ([#208](https://github.com/DenisSergeevitch/whales2human/pull/208), [frozen plan](../../experiments/own-tag-reply-plan.md), commit `21ad6b8`) · Run: @lemonleks with omp (Claude Opus 5.5), [#979](https://github.com/DenisSergeevitch/whales2human/pull/979), 21 December 2026 · [Readings fixed before any cross-tag timing](../../experiments/own-tag-reply-run.md) · [Step 1 output](../../experiments/own-tag-reply-step1.md) · [F04 output](../../experiments/own-tag-reply-f04.md) · [Replay](../../experiments/README.md#own-tag-reply)

**The planned instrument cannot be built on the development dates, so the plan's verdict is "failed instrument".** The plan takes each whale's calls from the tag it wears and ties the two tag clocks by two-way travel time. Then it asks whether the listener holds back after a call reaches it, at the same point in its own calling cycle. On the five development dates, no tag pair passes step 1:

- sw119a/b shares 69 calls, but 37 of them are credited to the wearer on both tags. That leaves 5 two-way anchors, against the 10 the plan requires.
- The other pairs have no candidates near the clock difference implied by `TagOnTime`. On sw090a/b and sw078a/c, `TagOnTime` is off by exactly one hour.
- Allowing for that hour (this run's amendment, decided before any reply timing) recovers 169 and 9 shared calls, but only 1 and 0 anchors.

The single pair that builds is sw091a/b, on an F04 date. Its calls put the two whales about **1 m apart** (median 1.02 m over the 48 eligible calls). With 39 eligible calls, its reply test falls below the plan's evidence floor: O/E 0.95 at 0.25–2 s (bootstrap 0.41–1.13). The question stays open. These tags cannot answer it with this instrument.

## What the plan asks

On single tags, [#124](https://github.com/DenisSergeevitch/whales2human/pull/124) found that a wearer's quick starts after another voice's coda were about half as common as chance. The plan names three explanations:

- the listener holds back;
- the caller times its call;
- marks are missed when the wearer is calling.

On paired tags, a call by X is read from X's own tag, and Y's starts from Y's own tag. Neither depends on hearing a faint call through another. Two-way timing of calls heard by both tags gives the clock offset and the distance between the whales. That places each call at the moment it reached the listener. The primary score is O/E for listener starts 0.25–2 s after arrival, against shifted moments at the same point in the listener's own cycle (comparison 2).

## Step 1: the instrument

| Date | Pair | Shared calls in window | Labels A / B / third / conflict | Two-way anchors | Result |
| --- | --- | ---: | --- | ---: | --- |
| 2014-04-16 | sw106a/b | 0 | – | – | no shared calls |
| 2014-04-24 | sw114a/b | 0 | – | – | no shared calls (sw114a has 1 row) |
| 2014-04-29 | sw119a/b | 69 | 6 / 15 / 11 / **37** | 5 | fewer than 10 anchors |
| 2015-03-19 | sw078a/b | 0 | – | – | no shared calls |
| 2015-03-19 | sw078a/c | 0 (9 with the hour) | 5 / 3 / 1 / 0 | 0 | no candidates at the nominal |
| 2015-03-19 | sw078b/c | 4 | 0 / 0 / 4 / 0 | – | fewer than 5 matches |
| 2015-03-31 | sw090a/b | 0 (169 with the hour) | 61 / 13 / 87 / 8 | 1 | no candidates at the nominal |
| 2015-04-01 (F04) | sw091a/b | 57 | 25 / 24 / 2 / 6 | 23 | **built**: order 23/23, depth 49/49 |
| 2015-04-10 (F04) | sw100a/b | 0 | – | – | no shared calls |
| 2016-05-12 (F04) | sw133a/b | – | – | – | no `TagOnTime` |

- **Two-way anchors are rare.** An anchor needs one call by each whale, both heard on both tags, within 10 s of each other. On sw090a/b, with the hour allowed, just one of the 61 calls by A and one of the 13 calls by B fall within 10 s of a call by the other whale.
- **Double credit.** On sw119a/b, 37 of the 69 shared calls are marked as the wearer's own on both tags. This is the double crediting the maintainer asked about in #208.
- **Clock metadata.** Searching every offset (step 1 only), sw090a/b has 169 calls with identical gaps in one 3 s window, 3,599.8 s from the `TagOnTime` nominal. sw078a/c has 9, at 3,599.1 s. On sw119a/b and sw091a/b the shared calls sit in 3 s windows that start 0.17 s before and 9.76 s after their nominals. That confirms the reading of the clock origin.
- **sw091a/b.** The clock offset is −2000.291567 s + 6.125 ppm, with residuals within 1.07 ms and no step between files. Anchor travel times fall in two groups: 15 of 23 are 0.10–0.65 ms (0.15–1.0 m) and 8 are 2.15–2.60 ms (3.3–4.0 m). The order check passes 23/23. Travel times near zero would pass it whatever the labels, though, so it cannot tell two whales within a body length (for example a mother and calf) from one source credited to both tags. That is the degeneracy [T-297](pair-range.md) described. Depth differences at the 49 fixes are at most 2.8 m, so the depth check, which allows 5 m, could not fail on this pair.

## Step 2 on the F04 pair (reported only, never in the verdict)

| View | Comparison | Calls | 0–0.25 s O/E | 0.25–2 s O / E (O/E) | 2–5 s O/E |
| --- | --- | ---: | ---: | --- | ---: |
| Own tags | 2: same point in the listener's cycle | 39 | 2.66 | **9 / 9.50 (0.95)**, bootstrap 0.41–1.13 | 1.09 |
| Own tags | 1: shifted clock | 43 | 2.98 | 11 / 14.76 (0.75), bootstrap 0.00–0.94 | 1.07 |
| Single tag | 2 | 29 | 2.91 | 7 / 5.06 (1.38) | 1.21 |
| Single tag | 1 | 33 | 2.00 | 9 / 10.78 (0.83) | 1.18 |

- **Too few cases.** The summed expectation at 0.25–2 s is 9.5, below the plan's floor of 15, and there is only one date. As a development result this would read "no verdict, too few cases".
- **Missed marks.** When the listener's own coda overlapped the arrival, the call was marked on the listener's tag 5 of 7 times; otherwise 27 of 32. The deficit of 0.13 (bootstrap −0.13 to 0.33) is below the plan's 0.15, so masking is not shown.
- **Mutually blind starts:** 1 against 0.08 expected (Poisson tail 0.074), below the plan's threshold of five.
- **Near and far** (median travel 1.4 ms): O/E 0.82 and 1.06.
- **Starts within 0.25 s of arrival** run at 2.7–3.0 times expected. With the whales about a metre apart, some may be overlapping or doubly credited codas: 3 of the 39 eligible calls are double-credited. Leaving the double-credited copies out (below) lowers the excess only to 4 against 1.88 expected.

### Checks asked in the maintainer's review of #208 (run after the F04 test)

The maintainer asked the plan's owner to leave both copies of double-credited calls out of cues and replies, count the losses, and check the clock on anchors held out from the fit. The frozen plan predates that review, so this run follows the plan and applies the checks afterwards with `--review`. They do not touch step 1, so the development verdict stands.

- **Held-out clock.** Refitting the clock without each anchor in turn predicts that anchor's offset within a median of 0.11 ms (max 1.08 ms, n 23).
- **Losses.** Six double-credited copies leave each tag. Own-tag calls eligible for comparison 2 drop from 39 to 37, and single-tag calls rise from 29 to 31 as the listener's cycle changes.
- **Own tags, comparison 2, 0.25–2 s:** O 9 against E 8.50 (O/E 1.06). The bootstrap is withheld because 56 draws were undefined. Comparison 1: 11 against 13.96 (0.79, bootstrap 0.00–0.94).
- **Single tag, comparison 2, 0.25–2 s:** 7 against 5.32 (1.32, bootstrap 0.00–1.46).
- **Missed marks:** 3 of 5 overlapped against 27 of 32 not overlapped. The difference is 0.24, but its interval is withheld (56 undefined draws), so masking is not shown.

## Checks

- **Before outcomes.** The plan file is byte-identical to `21ad6b8`. The readings needed to run it were committed at [b3ecb1d](https://github.com/lemonleks/whales2human/blob/b3ecb1d2/experiments/own-tag-reply-run.md), before any call was matched across tags. Readings raised while writing the code, the step-1 output, the development verdict and Amendment A were committed at [112faf8](https://github.com/lemonleks/whales2human/commit/112faf86), before any reply timing. The F04 reply test was run once afterwards.
- **Two implementations.** [`own_tag_reply.py`](../../experiments/own_tag_reply.py) was written by the orchestrator. [`own_tag_reply_check.py`](../../experiments/own_tag_reply_check.py) was written by a separate agent from the plan and readings alone, without seeing the first. They agree on every pair in step 1, with and without the amendment, on every F04 number (O, E, intervals, undefined draws, masking, distances, mutually blind starts and near/far) and on the review checks.
- **Inputs.** S19A, the S01 dialogue table (which agrees with S19A on 245 of 245 paired rows of the scored tags) and 17 S06 v2 files, each matching the archive's published SHA-256.

## What this means

- The identified-listener test the plan describes cannot be run on these tags. Paired tags rarely give two-way anchors, double credits are common where they do, and the clock metadata has hour errors.
- The one usable pair is two whales within about 4 m of each other, or one source credited to both tags. With 9.5 expected starts, it is far too small to test holding back.
- The post-coda shortage therefore still rests on single tags with unidentified other voices: [T-465](https://github.com/DenisSergeevitch/whales2human/pull/465), [T-516](https://github.com/DenisSergeevitch/whales2human/pull/516) and [T-929](https://github.com/DenisSergeevitch/whales2human/pull/929).

## Next test

A different identity check, not two-way timing:

- **Stereo direction** on tags with two hydrophones ([#914](https://github.com/DenisSergeevitch/whales2human/pull/914)), to tell the partner's calls from the wearer's without relying on the focal flag;
- **new paired deployments** with synchronized clocks and recorded tag-on times.

The plan's owner may instead amend the anchor rule, for example with a wider window than 10 s. That is a design decision for @ifgolubev and is not taken here.
