# Does a regular sonar train make room for a second one?

@vezmenov · [T02](../theories/current/shared-rhythm.md) · 2026-12-20

Two trains of regular sonar clicks can drift past one another.
If they make room, predicting the next B click slightly farther
from the next predicted A pulse should beat keeping B's pace.
Independent beats, shared prey and unequal detectability of close
arrivals are rivals. Unlike [#22](https://github.com/DenisSergeevitch/whales2human/pull/22)
use sustained sonar, separate paths before the forecast and check
near collisions against ordinary phase. Unlike [#29](https://github.com/DenisSergeevitch/whales2human/pull/29)
A supplies a projected **time**, not a change of pace.

## Before hearing the clips

Use the [S08](../SOURCES.md#s08-hawaiian-array) HICEAS 2017 DCLDE
release. Use all acoustic encounters with linked sperm whale sightings
outside [F01](../theories/failed/rapid-invitation.md) dates (exclude
both days of encounter 121 and all other F01 dates). Require the
species 46 in both detection and sighting tables. Select the FLAC
minute at the reported beam minute or just after detection begins,
or a central excerpt where beam time is NA. Prior access limited to
archive and survey metadata, group estimates, names, headers and
hashes, plus related prior results. No pulse or timing scores.

- Development only on July 16, 1706 detection 53 / sighting 23,
  start file 03:48 UTC. Group estimated at 32.3. Up to five minutes.
- Freeze on that date for two additional groups, September 18,
  1706 detection 291 / sighting 137, from 20:30, group estimate
  11.1, and December 1, 1705 detection 420 / sighting 160 from
  02:27, group estimate 3.2. Same duration, up to five minutes.
- Controls only, August 11, 1706 detection 140 / sighting 53
  from 20:18, and September 17, 1706 detection 271 / sighting 131
  from 05:06. One minute each. One whale estimated in each visual
  sighting. Measure apparent two-path opportunity rates per minute.
  Unobserved whales could be present. No identity assigned by sighting.
- Survey workbook SHA-256
  `ab8d868a0ba0c9f9485bf46f5d6c12d98cfba4ef405680c3b5ecbb4c6e43895c`.
  Preserve source files outside the checkout. Publish no locations.

## Forecast

1. Detect clicks using all six synchronized hydrophones. Require
   consistent waveforms and physically plausible relative delays
   in both triplets. Separate tracks by delay, independently of
   relative phase. Reject shared or echo-like histories. Set and
   commit detector details on July pulses before forecast scores.
2. On B's latest click with a 25 ms processing allowance, project
   its next click by the median of the last three regular gaps. Use
   a different regular A history already observed, projecting A's
   next click by its own median. Each history has ≥4 pulses at
   .35–1.5 s intervals within 15% of its median. Choose one A
   by the longest qualifying recent run, then most recent. Require
   A's last pulse before B and no more than one A period old.
   Count B once. When the two projected clicks fall 10–100 ms apart,
   move B's forecast 10 ms **away** from A’s projection. Compare B's
   median, the opposite move, and continuing B's most recent gap.
   Test the first B return through two seconds. Report missing and
   ambiguous returns separately. No credits for missing detections.
3. Score mean absolute error in milliseconds, grouped by date,
   equal date weights. Count individual wins, misses, signed shifts
   and support. Compare the same move at separations 200–400 ms.
   Rotate the signs of the near-case adjustments within each date,
   999 draws, seed 43, add-one tail. Report path deletion and the
   fraction of missed follow-ups in each condition. Check single
   sightings separately. Verify decisive cases independently.
4. Require ≥15 scored near cases on each of three group dates,
   lower errors than all three rivals on both reserved dates,
   ≥1 ms average saving over the median in transfer, more saving
   near than far, rotation tail ≤.05, improvement after deleting
   each largest path and lower opportunity rates on the two single
   sightings averaged than on group dates. A nonpositive average
   transfer gain with enough cases fails the rule. Other missed
   criteria or source uncertainty leave the test inconclusive.

A forecast concerns acoustic arrivals at the tow. Even a positive
result need not reflect relative arrival at a whale. A stronger
test needs synchronized tags to exclude propagation and masking.
Replay target with Python, NumPy, SciPy and SoundFile.

```sh
python3 -I experiments/pacific_arrival.py "$D" --details
```
