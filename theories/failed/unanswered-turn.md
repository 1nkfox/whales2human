# [NEW] · A whale did not turn more when its own coda went unanswered

22 December 2026 · @aklto with Claude Code (Claude Opus 5.5) · PR number not yet assigned ·
[Plan](../../experiments/unanswered-turn/plan.md) (commit `e0a198377`, before any heading was computed) ·
[scorer](../../experiments/unanswered_turn.py) (commit `eb0c3e5ba`, before its first run) ·
[output](../../experiments/unanswered-turn/output.txt) · [separate recount and post hoc checks](../../experiments/unanswered-turn/check-output.txt) ·
[replay](../../experiments/README.md#unanswered-own-coda-and-the-listeners-turn)

**Not supported, and underpowered.** On the four tag pairs with a shared clock, 74 of the wearer's own
codas in an ongoing exchange qualified, in 9 separate episodes on 3 dates. After the 36 that no other
voice answered within 3 s, the wearer's heading changed over the next 30 s by +2.1° more than after the
38 answered ones, once its own movement, calling, the co-tagged whale and the time of day were taken into
account (95% interval −2.7 to +10.1°). None of the four planned criteria passed. **Stage 4 (Listener),
check "found", does not move.**

**Status: exploratory, failed.** All three dates had been used here for other listener questions.

## Question

When a whale's coda in a coda exchange gets no reply, does it turn more, as if searching for the others?
The same cue against a vocal outcome failed in [T-1317](unanswered.md). Here the outcome is movement.

- **Cue:** no non-wearer coda starts on the wearer's own tag between the start of its coda and 3 s
  after its end, though another voice had called in the 60 s before.
- **Prediction time:** 3 s after the end of the wearer's coda.
- **Outcome:** the wearer's absolute heading change over the next 30 s, from its own tag
  ([S06](../../SOURCES.md#s06-depth-and-posture)).
- **Rival:** the wearer's own turning in the last 30 s, depth, vertical speed, roll, pitch, body
  acceleration and calling; codas heard in the last minute; the co-tagged whale's depth, vertical speed,
  turning and calling and the depth gap; clock hour; date.
- **Placebo:** the same regression on the heading change in the 30 s before the coda began.

## Data

[S19A](../../SOURCES.md#s19a-retagged-deployment) (coda times and wearer credits, Dominica Sperm Whale
Project, retagged by Assayag, Gero, Paradise and Diamant) and [S06](../../SOURCES.md#s06-depth-and-posture)
(10 Hz DTAG prh, Jacobs et al.) for 119a/b (2014-04-29), 078a/c (2015-03-19), 090a/b (2015-03-31) and
091a/b (2015-04-01). The scorer re-estimated each pair's clock offset from codas with identical intervals
on both tags; all four equal the published values to 1 ms.

Of 497 wearer codas: 102 were credited to both wearers (37 of 59 on each 119 tag), 70 had no other
voice in the previous minute, 113 fell outside a tag or the other tag's annotated span, 63 had the
wearer shallower than 5 m (where tags miss most codas, #1487), and 75 had pitch steeper than 70° so
heading was undefined. 74 remained: 5 on 119a, 11 on 119b, 23 on 078a, 35 on 090a. **078c, 090b,
091a and 091b gave none** ([per-tag counts](../../experiments/unanswered-turn/check-output.txt)).

## Result

| | Effect (°) | 95% interval (episode bootstrap) |
| --- | ---: | ---: |
| Forward `F` | +2.12 | −2.72 to +10.13 |
| Placebo `P` (before the coda) | −2.82 | −23.81 to +4.08 |
| `D = F − P` | +4.93 | −4.62 to +29.34 |

- Within dates: +0.19° on 2015-03-19 and −0.51° on 2015-03-31; 2014-04-29 has too few moments for the
  rival model (16).
- Adding the cue raised the held-out error on every left-out date. On 2015-03-31 the error is huge for
  both models: that date holds the only moments deeper than 20 m (to 108 m), so the rival extrapolates.
  Criterion (c) is therefore uninformative, not evidence against the cue.
- Planned sensitivities put `F` between −8.0° and +5.4°; no interval excludes zero on the right side.

## Counterexamples and the one suggestive episode

Raw means, no rival (post hoc): in one 2014-04-29 episode the wearer turned 36.0° after 7 unanswered
codas and 4.4° after 7 answered ones. In the largest 2015-03-19 episode it was the opposite (5.4° vs
12.2°, 8 and 8), and on 2015-03-31 unanswered codas came with less turning (12.2° vs 16.8°). One
episode cannot carry a pattern.

## Checks

- **Separate recount** (pandas, no shared code) gives the same 497, 102, 70, 113, 63, 75 and 74, the
  same `F`, `P` and `D` and the same verdict; its bootstrap interval differs only by resampling noise
  (−2.70 to +9.84).
- **Replies credited to both wearers** (post hoc): if a reply credited to both wearers counted as an
  answer, no moment changes label.

## What this does not show

- That whales ignore an unanswered call. With 9 episodes the interval is about ±6°, against a typical
  30-s heading change of 15° (SD 13.5°). Only an average extra turn above about 10° lies outside the
  interval; smaller ones are not excluded.
- That no one answered. "Unanswered" means no coda listed on the wearer's tag; untagged or distant
  whales may have answered unheard.
- That the co-tagged whale was the partner in the exchange.

## What would settle it

Many more two-tag exchanges with the wearer under water: the depth, pitch and annotated-span rules left
74 of 497 codas. Freeze this rule and score it on new paired deployments.

Related: [T-1317 unanswered](unanswered.md) (same cue, vocal outcome), [T-688 incoming rotation](incoming-rotation.md),
open #1493, #79, #1272, #1474, #208.
