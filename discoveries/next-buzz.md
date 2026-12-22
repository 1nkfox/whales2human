# A faster feeding buzz, a sooner next buzz

@aklto with Claude Code (Opus 5.5) · 22 December 2026 · PR pending ·
[Plan](../experiments/next-buzz-plan.md) · [Development choice](../experiments/next-buzz-dev.md)
· [Held-out output and checks](../experiments/next-buzz-results.md)
· [Replay](../experiments/README.md#a-buzz-and-the-callers-next-buzz)

**Held on later tags.** A feeding buzz is a rapid click series made while
a sperm whale closes on possible prey. When a buzz's median click rate was
higher, the same whale's next buzz in that dive came sooner. A rule frozen
on Dominica 2014–18 tags lowered forecast error on all **9 of the 9**
Project CETI 2024 tags with movement data (12 tags have a scored next
buzz), beyond depth, vertical speed, elapsed time, buzzes so far and the
whale's own previous wait. This is about the caller's own foraging pace.
It says nothing about another whale, prey capture or meaning. On the
development tags the same effect was weak and uneven (12 of 20 whales).

## The test

Data: [Zaffina et al. derived buzz tables](../SOURCES.md#s590z-dominica-feeding-buzzes)
(DSWP 2014–18 and Project CETI 2024, release `8ae26d8`). At a buzz's last
click, forecast `log` seconds to the start of the same tag wearer's next
listed buzz in the same dive. Score only when such a buzz is listed.

- **Rival R:** log order in dive, mean depth, vertical velocity before and
  vertical speed during the buzz, log time since the dive's first buzz, the
  previous wait (with a first-buzz flag). Ridge regression, each whale
  weighted equally.
- **Cue:** chosen on DSWP alone by a rule fixed in the plan. Of five sound
  features, only median click rate gained on at least 60% of whales
  leave-one-whale-out (+0.0102, 12/20). The literature favourite, ramp-up
  duration, lost. The DSWP fit (−0.10 log s per SD) was frozen.
- **Pass rule:** tag-mean gain > 0, tag-bootstrap lower bound > 0, ≥ 60%
  of tags positive and within-tag permutation p < 0.05.

| CETI 2024 held out | Value |
| --- | --- |
| Buzz ends scored (tags, dives) | 212 (9, 18) |
| Mean squared log error, R → R + rate | 0.6005 → 0.5619 |
| Gain (95% tag bootstrap) | +0.0385 (+0.0209 to +0.0634) |
| Tags improved | 9 / 9 |
| Within-tag permutation | p = 0.001 |
| Mean absolute error | 70.0 → 68.2 s |
| Drop any one tag | +0.0277 to +0.0417 |

Exclusions: 24 final buzzes with no listed successor, and 100 buzzes from
three tags with no movement data (the rival needs depth).

## What could explain it instead

- **Dive phase or patch.** Shuffling the rate among buzzes of the same dive
  never matched the gain (p = 0.001), so the dive's average rate does not
  carry it.
- **The pause after the buzz.** [T-590](../theories/current/tempo-pause.md)
  found that faster clicks precede a slightly shorter pause before the next
  echolocation train. That pause is a median of 3.3% of the wait, too
  short to produce this gain. Removing it left +0.038 (9/9), and adding it
  to the rival left +0.030. (Corrected post hoc after review: this shows
  the pause is too small to matter, not that its mechanism was tested.)
- **Missed buzzes.** A next buzz missed by the annotators would lengthen
  the wait. Keeping only waits up to 120, 180 or 300 s left +0.052, +0.040
  and +0.042, all with intervals above zero (post hoc after review). Only an
  audit of the audio could rule this out completely.
- **Outcome definition.** With the release's own start-to-start column as
  the target and duration in a CETI-fitted rival, the gain is +0.051, 8/9.
- **Tactic.** Adding 3-D speed, duration and ramp-up left +0.037, 9/9.
- **Collection shift.** Refitting both models on CETI alone, leaving out one
  tag at a time, kept the gain (+0.055, 8/9).

These checks were added after the verdict.

## Limits

- **Counterexample.** On the three CETI tags without movement data, with a
  rival of order, elapsed time and previous wait only, the cue lost
  (−0.024, 1 of 3 tags). Including them, that acoustic-only gain is
  +0.022 with an interval that includes zero. Those three tags have
  slower clicks (median 49.6 Hz) and later buzzes in the dive.
- **Weak development effect.** On DSWP the gain was +0.010, positive on
  12 of 20 whales (exactly the selection threshold), with an interval that
  includes zero. The held-out gain is about four times larger, and we
  cannot explain why.
- **Same population, earlier use.** Both collections are off Dominica, and
  repeat animals cannot be excluded across years. The CETI rows were used
  before for other endpoints, including T-590's pause, which shares this
  cue and direction. That earlier result is public. The rule was still
  chosen on DSWP only.
- **Units.** Nine tags in 2024 with unknown dates and groups. Buzzes within
  a dive are serially dependent. The bootstrap resamples tags, not buzzes.
- **Is a buzz a call?** A buzz is echolocation, not a coda. Whether it
  counts for the Caller stage is the maintainer's call.
- **A listed buzz is not a catch.** A missing listing is not silence, and
  click rate is not a measure of prey.

**Next:** test the frozen DSWP rule on a buzz collection from another
population with depth and buzz timing (for example Norway or the Gulf of
Mexico) to try the *transferred* check.
