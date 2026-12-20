# T01 listener test — pre-registered plan

Written **before** any outcome was scored. This revision is preserved; later edits
must keep it and add a labelled sensitivity/sensitivity analysis.

## Question (T01, dive-intention)

When one whale makes a fast five-click opening, does that predict **another**
whale's departure beyond what the recipient was already doing? W02 showed the
caller's fast opening predicts the *caller's own* departure (19/20 fast vs 2/25
slower). T01 asks whether the same acoustic feature predicts a *recipient's*
next move.

## Acoustic distinction

- **Fast opening:** sum of ICI1..ICI4 (first-to-fifth click span) < 0.5 s.
- **Slower opening:** span ≥ 0.5 s.
- Same threshold W02 used (`experiments/dive.py`, `span < .5`).

## Caller, recipient, behaviour, horizon, unit

- **Caller:** a non-wearer voice recorded on a tag. In the dialogue CSV the
  `Whale` field marks the role; `Whale == "1"` is the tagged whale itself, other
  values are a different animal. We use calls with `Whale != "1"`.
- **Recipient:** the tagged whale (wearer) of that recording. Its movement comes
  from the matching `prh10.mat` pressure trace (10 Hz), derived exactly as W02:
  `raw[0]=raw[1]`, `depth = roll(median_filter(raw,5),2)`, first four samples NaN.
- **Prediction time:** at the caller's fifth click. `fifth = floor(10*(TsTo+span))`.
- **Behaviour (endpoint, fixed before scoring):** the recipient **departs** if,
  within **60 s** of the fifth click, its depth exceeds **30 m**. This is the T01
  proposed endpoint ("onset of a sustained descent within 60 seconds that
  ultimately crosses 30 m"). We also record the W02-style 20-minute "away"
  endpoint as a labelled sensitivity check.
- **Unit of comparison:** one non-wearer call (one encounter). Counts are reported
  per call; correlated clicks are not treated as independent trials.

## Expected direction

Fast openings predict the recipient's departure **more often** than slower
openings do.

## Strongest competing explanation

1. **Recipient's own prior motion.** The recipient may already be turning before
   the cue (F02). Rival = the recipient's descent speed over the 5 s before the
   cue, `speed = (depth[(t-1)*10] - depth[(t-6)*10]) / 5`, and its depth/pitch at
   the cue. If the recipient's prior motion explains the departure as well as the
   cue does, we keep the simpler explanation.
2. **Common cause.** A fast opening may predict the *caller's* own departure
   (W02), and caller and recipient depart together, so the cue is a proxy. We
   cannot fully exclude this with a single recipient track; we state it as the
   strongest remaining common cause.

## Who qualifies, when to abstain

- Qualify: non-wearer calls with `nClicks >= 5` on a tag that has a `prh10.mat`
  file, with documented pressure coverage past the fifth click.
- **Recipient must be near the surface** at the cue: `depth[fifth] <= 10 m`
  (W02 required the opposite, `> 10`, because its caller was already submerged;
  T01 asks for a listener near the surface).
- **Abstain** when: coverage is insufficient (no 600 samples after the fifth
  click for the 60 s horizon, or none for the 20-minute check), the recipient is
  already deeper than 30 m at the cue (departure already underway), or the cue
  overlaps another call.

## Score and comparison

- Primary score: number of correct **away/departure** predictions among eligible
  non-wearer calls, split by fast vs slower opening.
- Null: within-tag hypergeometric expectation (shuffle fast labels against the
  recipient-departure labels, preserving each tag's counts), exactly as W02's
  `report()` does. Report the whole-date sign-flip check too.
- Rival comparison: the recipient's own prior descent speed (`speed >= 0.9 m/s`)
  and depth at the cue, on the same events.

## Split

- Development dates only: the seven dates W02 used (2014-04-16, 2014-04-24,
  2014-04-29, 2015-03-02, 2015-03-19, 2015-03-26, 2015-03-31). The six later
  dates (from 2015-04-01) were spent by F04 as a one-time holdout, so they are
  **not** an unseen test for this rule; we label any use of them exploratory.
- All simultaneous recordings of one encounter stay in the same split.

## What would make the prediction fail

- Fast openings do **not** predict the recipient's departure more often than
  slower openings (the fast/slower difference is within the null).
- The recipient's own prior motion explains the departure as well as the cue
  does (the acoustic model does not improve on movement).
- The recipient had already started turning before the cue on most events.

## Data already examined

- S01 `sperm-whale-dialogues.csv` (SHA-256 `1856c8bf...`, 3840 rows).
- S06 `prh10.mat` for 12 tags (all hash-match `inputs.sha256`).
- W02 replay (`experiments/dive.py`) and its 45-event manifest.
- Cross-tag clock/depth cross-correlation for four tag pairs (found non-zero
  lags, r = 0.45–0.86), which is why we use the **within-tag** design here
  instead of a two-tag design that would need clock alignment.

## Why within-tag rather than two-tag

T01 asks for "independently identifiable callers and listeners with
synchronized clocks." Cross-correlation of the shared dates shows the tag pairs
are **not** clock-aligned (offsets up to ~1.8 h) and the correlation peak
confounds clock offset with behavioural lead-lag. The within-tag design keeps one
clock: the wearer's tag records the wearer's movement *and* nearby non-wearer
calls, so no cross-tag alignment is needed. We document the role/propagation
uncertainty this introduces.

## Post-review refinements (added after the first scoring)

The maintainer and an independent auditor asked us to operationalise the
abstention rule, anchor the rival at the cue, separate the coverage counts, use
source row locators and group shared encounters. None of these changed the
pre-registered prediction, endpoint or split; they refine the measurement. The
original score is kept visible below and in `discoveries/t01-listener.md`.

- **Overlap convention.** "The cue overlaps another call" is implemented as: the
  cue's fifth-click time (`TsTo + span`) falls within `[TsTo, TsTo + Duration]`
  (inclusive) of another row sharing the same `REC`, excluding the event's own
  row. This screens **144 of 475** cues (32 fast, 1 departure). Checking against
  every row on the same tag gives the same 144, so the screen does not depend on
  the REC-versus-tag choice.
- **Rival anchor.** The prior-motion rival is the recipient's descent speed over
  the 5 s ending at the fifth click, as pre-registered above. The onset anchor
  used by W02 (`TsTo`) is reported as a labelled sensitivity; on this sample the
  two anchors give the same descending decision on every event, because prior
  descent is rare.
- **Coverage.** The 60 s and 20-minute horizons have different coverage and are
  counted separately: on the screened set, 60 s coverage is 331/331 and 20-minute
  coverage is 322/331.
- **Row locators.** Events are located by CSV line number (`dialogue_row`,
  header = line 1), as in `dive.py`, replacing the repeated `REC` names.
- **Shared encounters.** Cues with the same tag, same `nClicks` and first clicks
  within 2 ms are grouped, keeping the first view (the W01 rule). **None** were
  found among the eligible cues, so the per-call unit stands.

**Screened result (primary).** On the 331 cues that survive the overlap screen:
fast **0/60** depart, slower **5/271**; sound **266** correct against a
within-tag expectation of **267.07**; prior motion **327** correct and wins all
**61** disagreements. The 20-minute "away" sensitivity gives **0/59** fast versus
**1/263** slower. The negative direction is unchanged.

**Original score (kept visible, no overlap screen).** Fast **0/92** versus slower
**6/383**; sound **377**, prior motion **470**, within-tag expectation **378.05**;
prior motion wins all **93** disagreements.