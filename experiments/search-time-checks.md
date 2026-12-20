# T-127 decision log

[Plan](https://github.com/ormeilu/whales2human/commit/bcfa59faea8b6af37b2891423b07f96bfb81aca4)
· [PR #127](https://github.com/DenisSergeevitch/whales2human/pull/127).

## Before scoring either 2017 group

Development on 2005 only. All 586 marks had usable times. The 251
scored rows gave H 1.06149371, C 1.02043887 and F 1.08584651 in sample.
Every recipient lost. Opposite sign 1.02096823, 25,391/43,776 rotations
as good as F. A separate SQL join and QR fit agreed. The implementation
takes natural log duration in seconds, applies updates before clipping,
uses positive waits only and evaluates shifted joins with the original
fits. For a reuse tie check each tied deletion separately.

A rival explanation for the loss is the subtraction of B's last gap.
It may undo a good history forecast even if A's pace helps. Split the
fixed update around the mean transformed A gap on training trials:
add only 0.1 × (A − mean), or only 0.1 × (mean − B). Also ask whether
**any** weight from 0 to 1 could meet 2% in hindsight for the original
difference. Minimize the clipped quadratic separately per day by
checking the endpoints and interior minima between clipping points.
These are diagnostics, never replacement forecasts. Delete one UTC
hour of B ends at a time, keeping training fixed. No change to plan
criteria or exclusions.
