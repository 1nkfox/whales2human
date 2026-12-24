# Plan: does a known caller's coda predict a listener's next dive?

Owner: @weals-theater · T-2691 / #2691 · Prepared with OpenAI Codex · 24 December 2026

**Status: plan only. No candidate-source outcomes have been inspected or scored. Access, licenses, clocks, and identity links remain unconfirmed.** All existing Dominica tag dates named below are spent and will not be treated as a new test.

## Question and prediction

When a sperm whale near the surface receives a coda from an independently identified caller, does that coda help predict whether the recipient begins a sustained dive in the next two minutes, beyond its own recent movement and the shared recording conditions?

**Directional prediction:** after a verified arrival, the recipient is less likely to begin a sustained dive in the next 120 seconds than in a matched no-coda window. T-1577/#1577 reported that a coda forecast no deep-dive start in a small reused-recording test. The nine-tag repeat in T-1593/#1593 did not repeat that result but had about 1% power. T-1606/#1606 found 0 of 15 unique rests with another whale's coda in the last minute, versus 3.7 expected by chance, after correcting shared rests; codas were also scarce one to five minutes before departure, so that result does not isolate a last-minute holding effect. These prior results motivate a directional test, not an effect-size estimate for this different sustained-dive endpoint.

Define a one-third reduction in matched dive risk (risk ratio, RR = 0.67) as the smallest effect worth calling meaningful, and use a 50% reduction (RR = 0.50) as the power target. These are predeclared design thresholds, not estimates from the old records. The result would be a forecast association. Even a positive result would not show that the recipient heard the call or that the call caused the dive.

## How this follows earlier listener tests

- [T-2642 / #2642](https://github.com/DenisSergeevitch/whales2human/pull/2642) tested motion after another whale's coda on S19A/S06. It found 1 dive where about 6 were expected for the main comparison. The caller was not known; among silent listeners, the upper bound still allowed a strong effect. Those Dominica encounters are spent.
- [T-1667 / #1667](https://github.com/DenisSergeevitch/whales2human/pull/1667) is the closest earlier test: its listener map included another whale's coda in the previous minute and departure within 10 seconds on six reused Dominica dates. The reported sensitivity estimate for a doubled departure rate after that cue was 48 comparable dates. [#2693](https://github.com/DenisSergeevitch/whales2human/pull/2693) makes the study-specific detectability requirement explicit. This proposal is therefore a new-encounter transfer and caller-attribution follow-up, not the first test of whether any coda precedes a departure.
- [#2692](https://github.com/DenisSergeevitch/whales2human/pull/2692) is a separate survey-ship station-presence analysis. It does not provide a known caller, a received acoustic event, or continuous movement for a recipient, so those sightings do not qualify here.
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
4. At cue time the recipient is shallower than 30 m and has not started a descent in the previous 30 seconds.
5. The same encounter has a covered no-coda control window for that recipient. No uncaptured interval is counted as silence.

**Cue and coda bout:** a cue begins at the first direct coda arrival after at least 120 seconds of continuous coverage with no coda arrival from any caller at the recipient. For one caller, successive coda arrivals are in the same bout when each gap is at most 60 seconds; use only the first arrival as the cue time and count the bout once. Exclude an ambiguous or overlapping arrival within 1 second, or any later coda from another caller during the 120-second outcome window. A later coda from the same caller belongs to the cue bout only when it meets the 60-second rule.

**No-coda control window:** a matched 120-second, continuously covered recipient interval with no verified coda arrival from any caller during the 120 seconds before the pseudo-anchor or the 120-second outcome window. Match its pseudo-anchor to a cue window from the same recipient and encounter. The cue window and its control therefore have the same fully covered, coda-free run-up. No uncaptured interval is counted as silence.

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

Before opening any held-out outcomes, lock the eligible encounter list and partition it deterministically by ascending SHA-256 of `T2691|<source-id>|<encounter-id>`: the first third (rounded up) is the development set; the rest is the held-out set. Keep all files, tags, and annotations from an encounter together. Require at least four development encounters, six held-out encounters, 30 matched cue/control pairs overall, and three distinct caller–recipient pairs. If these floors fail, stop without outcome scoring.

Use development encounters only to freeze the model and estimate the baseline risk, encounter sizes, and clustering for a 10,000-replicate cluster simulation of the exact held-out decision rule. Simulate the smallest effect worth detecting, RR = 0.50, and require at least 80% probability of meeting the support rule below. The support floor RR <= 0.67 is deliberately weaker than the powered effect, avoiding a power gate that asks for significance exactly at its own support boundary. If power is below 80%, do not open or score held-out outcomes; report the detectable effect and assumptions. Do not transfer T-1667's 48-date estimate directly: its one-minute departure endpoint and this two-minute sustained-dive test differ.

- **Supports the directional forecast:** on held-out encounters, the Brier improvement (baseline minus cue model) is positive with its encounter-clustered 95% interval wholly above zero; the adjusted cue/no-cue risk ratio is at most 0.67 with its one-sided 95% upper bound below 1; and real-coda improvement exceeds the shifted-coda improvement with a 95% interval for that difference wholly above zero.
- **Fails in the opposite direction:** the held-out adjusted risk ratio is above 1 and its 95% interval is wholly above 1.
- **Not supported:** the upper 95% bound for the risk ratio is below 1 but the estimate does not reach 0.67, or the real-coda Brier improvement is no better than the shifted-coda control.
- **Otherwise:** inconclusive. If any identity, timing, or coverage condition fails, report the count and stop without interpreting absence as no response.

The strongest competing explanation is shared group state: both calls and a dive may follow the same change in activity, prey, noise, or the recipient's movement already in progress. The baseline, matched windows, arrival ordering, and shifted-coda control address parts of this rival; they cannot establish perception or causation.
