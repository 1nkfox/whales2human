# Plan: does a known caller's coda predict a listener's next dive?

Owner: @weals-theater · T-2691 / #2691 · Prepared with OpenAI Codex · 24 December 2026

**Status: plan only. No candidate-source outcomes have been inspected or scored. Access, licenses, clocks, and identity links remain unconfirmed.** All existing Dominica tag dates named below are spent and will not be treated as a new test.

## Question and prediction

When a sperm whale near the surface receives a coda from an independently identified caller, does that coda help predict whether the recipient begins a sustained dive in the next two minutes, beyond its own recent movement and the shared recording conditions?

**Prediction:** adding a verified coda arrival improves held-out prediction of the recipient crossing 30 m depth within 120 seconds. A shifted-coda control should not give the same improvement.

The result would be a forecast association. Even a positive result would not show that the recipient heard the call or that the call caused the dive.

## Why this is a new test

- [T-2642 / #2642](https://github.com/DenisSergeevitch/whales2human/pull/2642) tested motion after another whale's coda on S19A/S06. It found 1 dive where about 6 were expected for the main comparison. The caller was not known; among silent listeners, the upper bound still allowed a strong effect. Those Dominica encounters are spent.
- [#2627](https://github.com/DenisSergeevitch/whales2human/pull/2627) found timing more consistent with whales calling together than taking turns, with doubled codas still a rival. [#2637](https://github.com/DenisSergeevitch/whales2human/pull/2637) found same-call repetition at 81% without another call and 80% with one. [#2655](https://github.com/DenisSergeevitch/whales2human/pull/2655) found no planned 30 ms next-click shift after close click pairs. These tests leave a recipient's next movement after a known caller unresolved.
- [#2688](https://github.com/DenisSergeevitch/whales2human/pull/2688) checks the next-click method on frogs that time calls strongly; its whale comparison reuses spent dates. [#2687](https://github.com/DenisSergeevitch/whales2human/pull/2687) concerns minke-whale call timing, not sperm-whale dive onset. [#2686](https://github.com/DenisSergeevitch/whales2human/pull/2686) plans a voice-based caller test; this plan requires an independently supported caller/recipient crosswalk and will not rely on voice similarity alone.
- [#2595](https://github.com/DenisSergeevitch/whales2human/pull/2595) shows that a role number can restart within a conversation. Local role numbers alone cannot establish persistent identity. [#2681](https://github.com/DenisSergeevitch/whales2human/pull/2681), [#2657](https://github.com/DenisSergeevitch/whales2human/pull/2657) and [#2578](https://github.com/DenisSergeevitch/whales2human/pull/2578) also warn against treating coda timing patterns as one uniform signal or as evidence of coupling without an appropriate control.
- The closest needed records are listed in [data request #1062](https://github.com/DenisSergeevitch/whales2human/issues/1062). The Alaska and Saya de Malha requests are pending. No access is assumed, no outreach is planned here, and no data batch is reserved.

**Shared encounters:** none will enter the evaluation set. The S19A/S06 records used by #2642 and related Dominica tests are excluded. The Alaska and Saya de Malha candidates in #1062 are only leads until a steward supplies a permitted inventory, confirms independent identities, and verifies overlap.

## Eligibility and event definition

A candidate event qualifies only when all of the following are available:

1. Continuous depth/movement for a recipient from 60 seconds before to 120 seconds after the cue.
2. A coda assigned to a different, independently identified caller. The identity crosswalk must be supported by deployment/visual records or independent localization. A role number or voice match alone is insufficient.
3. Synchronized clocks and evidence that the coda's direct arrival at the recipient's location precedes any scored movement change. The 95% timing uncertainty must be at most 1 second. A sound at a distant recorder alone does not establish arrival at the whale.
4. At cue time the recipient is shallower than 30 m, has not started a descent in the previous 30 seconds, and has no ambiguous or overlapping coda in the cue window.
5. The same encounter has a covered no-coda control window for that recipient. No uncaptured interval is counted as silence.

Use one non-overlapping event window per recipient per 120 seconds. Keep every view of an encounter, both tags, and all overlapping excerpts in one group.

## Outcome and comparison

**Outcome:** the recipient crosses 30 m within 120 seconds of the cue and has a continuous 30-second segment with at least 10 m net depth increase. A descent already underway at cue time is excluded.

Match each cue window to a no-coda window from the same recipient and encounter, within 5 m depth and 0.10 m/s vertical speed at the start, and within 60 seconds of time-since-last-ascent. If no eligible control exists, exclude the cue and report it. Record noise, own-call activity, missing depth, and all exclusions.

On held-out encounters, compare:

- a baseline forecast using only the recipient's prior movement, depth, time since ascent, own recent calling, and recorded shared conditions; and
- the same forecast plus the verified caller-coda arrival.

The primary score is the difference in Brier score, baseline minus cue model, so a positive value favors the coda. Fit every model quantity on training encounters only. Leave one whole encounter out at a time; all files, tags, and annotations from that encounter stay together.

As a control, shift each caller's coda times by 2–20 minutes within the same covered recording, using offsets fixed before evaluation. This preserves the local rate while breaking the exact cue moment. If the shifted cue predicts as well as the real one, shared activity or the receiver's own state remains a sufficient explanation.

## Decision rule and stop conditions

Before opening held-out outcomes, require at least 30 matched cue/control pairs, six independent encounters, and three distinct caller–recipient pairs. Use development encounters only for a power simulation; if the frozen test has under 80% power for an absolute Brier improvement of 0.02, do not score the held-out set.

- **Supports the forecast:** held-out improvement is at least 0.02, its encounter-clustered 95% interval is wholly above zero, and the shifted-coda control improves by less than 0.01.
- **Not supported at the planned size:** the upper end of the interval is below 0.02, or shifted codas meet the support rule too.
- **Otherwise:** inconclusive. If any identity, timing, or coverage condition fails, report the count and stop without interpreting absence as no response.

The strongest competing explanation is shared group state: both calls and a dive may follow the same change in activity, prey, noise, or the recipient's movement already in progress. The baseline, matched windows, arrival ordering, and shifted-coda control address parts of this rival; they cannot establish perception or causation.
