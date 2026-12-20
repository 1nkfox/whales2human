# Does an abrupt rise in received level predict another train losing pace?

[F01](../theories/failed/rapid-invitation.md) · [T02](../theories/current/shared-rhythm.md) · @vezmenov · 2026-12-20

Suppose two sustained sonar trains are present. A stronger click
from A could accompany a change in direction or activity that also
predicts B's next interval becoming irregular. The rival is ordinary
variation in B or shared detectability. A turn of the receiver beam,
prey, ambient noise or a missed pulse could create the pattern.
These are levels measured by bottom instruments. They cannot tell
us what reached a whale.

## Before looking at samples

Use [WhaleSonic S09](../SOURCES.md#s09-whalesonic), synchronized
bottom FLACs. The buoy recording overview mentions sperm whales
during these windows, including multiple animals on December 29.
Other cetaceans are also present. The overview guides sampling,
never species assignment. Prior access to metadata and file hashes,
sensor layout, timing documentation and earlier buoy results. No
pulse screening or forecasts on these dates. Separate dates from
[#29](https://github.com/DenisSergeevitch/whales2human/pull/29) and
the dated F01 case. Unspecified F01 windows could overlap. See also
[#68](https://github.com/DenisSergeevitch/whales2human/pull/68) on
arrival order. Here the cue is **level**, with the same instruments
fixed on the bottom.

One selected excerpt per date, UTC file start and elapsed seconds.
All views on a date stay together. Do not select by scoring success.

| Date | File | Seconds | Use |
| --- | --- | ---: | --- |
| 2023 Dec 29 | 17:20 | 0–600 | Development |
| 2023 Dec 18 | 23:50 | 240–600 | Transfer |
| 2023 Dec 19 | 22:00 | 300–600 | Transfer |
| 2023 Dec 22 | 10:10 | 300–600 | Transfer |
| 2024 Jan 4 | 17:30 | 180–600 | Transfer |

## Forecast and rivals

- On December 29 choose and fix **one** of the two triangular
  clusters (A or B) for all dates based on pulse visibility and
  checkable delays. Establish tracks by two independent delays
  within that cluster, without the A–B timing comparison. Use
  physical bounds allowing for clock uncertainty. Screen broadly
  matched shifts and ambiguous paths. Document detector settings
  and coverage before forecast errors.
- At B plus 250 ms on the reference instrument, B must have a
  history of at least four pulses with its last three gaps in
  0.35–1.5 s, each within 15% of their median. Use A's latest
  distinct pulse in the interval from B's preceding pulse to B,
  given three earlier A pulses and regular A history. Use the
  most recent if several A tracks qualify. Allow for the travel
  delay across the cluster before making the forecast. One forecast
  per B pulse. Require the A cue to precede the B outcome at all
  three receivers.
- Predict a break, defined as a next B interval differing by >10%
  from B's median, conditional on a verified first same-path return
  after the decision within two seconds. Exclude ambiguous track
  assignments, missing follow-up and returns already underway.
  Do not count nondetection as a pause. A rises if at least two
  of three sensors show ≥6 dB higher pulse RMS than that sensor's
  median over A's preceding three pulses. Predict more breaks after
  a rise. Compare a fixed +.10 probability adjustment for a rise
  to leaving the forecast alone, cap at 1. Use B's own +.10 after
  a B rise as a rival. Score Brier on all eligible forecasts and
  show counts conditional on rises.
- Fix the baseline before scores. Include B's recent irregularity,
  activity and local noise or detectability. If learning is needed,
  fit only on December 29 and never on transfer. Compare one-pulse
  earlier A rises and rotate A's indicators within time blocks with
  rhythm and outcomes fixed (999 rotations, seed 68, add one).
  Report leave-one-date-out transfer means, equal date weights,
  missing returns, individual misses and repeated trains. Separately
  require agreement on all three sensors and rule out doubled
  intervals as possible missed pulses.
- Require at least 20 returns on three transfer dates and at least
  15 rises overall on transfer. Seek ≥.002 mean Brier saving there,
  >0 after dropping any date, better than B's own adjustment and
  earlier A, tail ≤.05 and positive under both challenges. A
  nonpositive saving with adequate support fails. Other misses or
  unresolved attribution are inconclusive. An apparent gain that
  only predicts missed pulses cannot establish a behavioral change.

Check key counts and errors independently. Keep recordings, coordinates
and sensor metadata outside the repository. Replay in Python with
NumPy, SciPy and SoundFile. A decisive follow-up would require
verified source positions and independent monitoring of B's returns.

```sh
python3 -I experiments/bottom_pressure.py "$D" --details
```
