# Plan: is the wearer's start tied to an onset it has heard, or to one it has not heard yet?

Frozen in the first commit of this branch, before any count, hazard or lag profile with
an other-voice onset *after* the prediction time was computed. Owner @YevgeniyMovsesov.
Agent: Claude Opus 5.5 (Claude Code), following the bundled `$autoresearch` skill.

**Exploratory.** The recordings (S19A, 2014–2016 DSWP tags) are the same ones used by
[#737](https://github.com/DenisSergeevitch/whales2human/pull/737) and many earlier tests.
Already seen before this plan: the #737 PR text (O 262, E_own 135.90, HR 2.54, its post hoc
onset-age table for onsets **before** the start) and the claim in its plan that in #548
other voices start into the wearer's codas about twice as often as their own cycle
predicts. Not yet computed by anyone, as far as the PR list and log show: the wearer's
start hazard against an onset that arrives **after** the prediction time, on the wearer's
own-cycle clock and the same risk sets as #737.

## Question and the two explanations

#737 reports that, at equal time since the tag wearer's own last coda ended, the wearer
starts a coda in the second after another voice's first click about 2.5× as often as at
other moments. It reads this as "consistent with" the wearer starting into other codas and
leaves open whether it is a reaction or shared anticipation.

The tag is on the wearer, so the first click's arrival on the tag is, to within a few
milliseconds, its arrival at the wearer. An onset that reaches the tag **after** time t
cannot have been heard by the wearer at t.

- **H_cue (the heard onset carries the information):** the excess belongs to onsets the
  wearer has already heard. **Prediction:** the hazard ratio for an onset in (t − 1, t]
  (lag cue, as in #737) is clearly larger than for an onset in (t, t + 1] (lead placebo).
- **H_sym (shared timing):** wearer starts and other onsets cluster together whichever
  comes first: shared bursts, chorusing, both following a third voice, or denser
  annotation of other voices around wearer codas. **Prediction:** the lead placebo is about
  as strong as the lag cue.

Strongest competing explanation for a directional result: annotators can miss other-voice
onsets while the wearer itself is calling, which would lower the lead count. That bias
favors H_cue, so a symmetric result is robust to it and a directional one is not settled by
it.

## Caller, recipient, behavior, unit

- Recipient: the identified tag wearer (`Focal` = 1). Behavior: its next coda start.
- Callers: annotated non-wearer codas on the wearer's tag (`Focal` = 0). Not identified.
- Prediction time t: any moment in a wearer silence interval, measured as elapsed time e
  since the wearer's own last end. Horizon: the instant start (Cox hazard); windows 1 s.
- Unit: a wearer silence interval on one tag (a case, not an animal). Dates group folds.

## Data, intervals and covariates

Identical to the frozen #737 plan ([wearer-join-plan.md at PR #737 head `705154db`](https://github.com/Takexito/whales2human/blob/705154db9ab70bcccf4651ff1d4fbe2554b2c78f/experiments/wearer-join-plan.md)): S19A `dswp-2014-2016-retagged-maor-2025.csv` and S01 `DominicaCodas.csv`
(`Date` only, by `codaNUM2018`), same hashes, exact click times, duplicate flags, 30 s
clusters, intervals, censoring, eligibility, base covariates (z_end, a, b, w), tag strata,
Breslow Cox with ridge λ = 1 and Newton fit.

This is a **new implementation** written from that plan text (`experiments/lead_placebo.py`,
standard library only). It does not import or run the #737 scorer.

**Reproduction gate (before any lead number is printed):** the script must reproduce the
#737 counts: 1,002 retained intervals, 959 events, O 262, E_own 135.90 (±0.01) and
β_on 0.9314 (±0.001). If it does not, the implementation is fixed against the #737 plan
text only, and every attempt is logged here. Lead numbers are not used to fix it.

New covariate:

- **Lead placebo** `z_lead = 1` if some other-voice row has its first click in (t, t + 1].
  It uses information from after t on purpose. It is a control, not a forecast.

## Primary comparison

One full model x = (z_on, z_lead, z_end, a, b, w), all dates. Statistic
δ = β_on − β_lead, the log of HR_lag / HR_lead. Date jackknife (leave one date out,
refit, SE as in #737) gives a 95% interval for δ.

Per date: O and E_own for both cues (E_own as in #737: Σ over events of the risk-set mean
of the indicator). A date with ≥ 10 events is **scored**. A date favours H_cue if
O_on/E_on,own > O_lead/E_lead,own.

## Verdict (checked in this order)

1. **Evidence gap** if fewer than 100 events, or E_own < 15 for either cue.
2. **Directional (supports H_cue)** only if δ > 0, the jackknife lower bound of δ > 0, and at
   least half of scored dates favour H_cue.
3. **Symmetric (refutes H_cue on these tags)** if the jackknife interval for exp(δ) includes 1
   and its upper bound is below 1.5, or if δ ≤ 0 with an upper bound below 1.5.
4. Otherwise **inconclusive**.

Either way the page reports HR_lag, HR_lead and both O/E_own side by side.

## Lag profile (descriptive, reported for every verdict)

O/E_own for an onset in each window relative to t, using the same events and risk sets:
(t − 1, t − 0.5], (t − 0.5, t − 0.2], (t − 0.2, t], (t, t + 0.2], (t + 0.2, t + 0.5],
(t + 0.5, t + 1]. A reaction with a latency of at least 0.2 s predicts an excess only in
the first two windows. Near-coincident annotation or overlap artifacts predict a peak on
both sides of zero.

## Sensitivity (reported, not used for the verdict)

- Both windows 0.2–1 s from t: (t − 1, t − 0.2] and (t + 0.2, t + 1].
- Shared-click screen (#737): cue rows with any click within 1 ms of any wearer click on the
  same tag are dropped from both cues.
- Without tag sw061b (the dominant tag in #737).

## What would change our minds

If the lead placebo is as strong as the lag cue, the #737 association does not show that a
heard onset predicts the wearer's start; it shows that wearer and other starts are bunched
in time. The #737 forecast gain would still be real as a forecast, but not evidence that
the sound itself is the predictor. If the lag cue clearly beats the placebo on most dates,
the directional reading survives this check, with the masking caveat above, and needs
independent recordings with audio-checked non-wearer annotation.

## Commands (filled in after the scorer exists)

```sh
D="$HOME/whales2human-inputs"
python3 -I experiments/lead_placebo.py --test
python3 -I experiments/lead_placebo.py "$D"
```
