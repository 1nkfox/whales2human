# T-1000 · Implementation choices and audit trail

[Plan c9c0910](https://github.com/Waland2/whales2human/commit/c9c0910dbf4b47f2e83d27f7d48161deef0a1483)
· [PR #1000](https://github.com/DenisSergeevitch/whales2human/pull/1000)

## Before either score

The two named pairs' later marks still fall in the same second by direct
inspection. Four WAV headers agree with their proposed durations. Input
checks found missing intervals, including line 396. Use the later of
reported and reconstructed ends for blocking incomplete rows only.
Use original gap precision for the 2 ms match. Screen unsafe intersections
tag-wide. The ±15/30 ms checks also search tag-wide. For the recent
activity strata count earlier starts in the block, including only safe
rows. For the lead placebo use (t, t + 1 s]. Each date is one tag. Keep
even dates with no varying cue if there are scoreable returns. Re-seed
per panel and use one common shift per block for all voices.

For the stereo comparison use A's click nearest B1 as the anchor. Learn
A exemplars from the same offset on its other clicks and B exemplars
from B2 onward. Omit exemplars within 2 ms of a competing marked click.
Check shared samples around the crop-implied offset (±1 ms). Use B's
clip for B and A's for A. At each center take the largest summed absolute
amplitude within ±0.5 ms. Compare the two channels together by normalized
dot product (zero outside the window). Vote B only if its best score
exceeds A's. Compare a parabolically interpolated cross-channel delay
to the train medians, requiring ≤2 µs to the winner and >4 µs to the
other for a directional call, borrowing the scales from #914.

Hold out each A exemplar, then add each later B exemplar to that A
peak-to-peak without amplitude scaling. Hide both exemplars used for
the mixture from the template banks. Use the **correlation** vote for
these controls. Require ≥2 exemplars per bank and ≥80% correct both
for A alone and for A+B to interpret a directional template choice as
distinguishing a mixture. These are sensitivity checks on these clips,
not independent trials or a limit on fainter arrivals. An A-like pulse
alone never establishes a missing B. Keep both starts in the bounds.

## After development, before later dates or audio scoring

[First scorer e81852b](https://github.com/Waland2/whales2human/commit/e81852b1)
gave +0.002175 nats per return across seven dates against +0.005
required. Even the best 30 ms reassignment gave +0.003595.
Activity matching gave −0.006882. Retire doubling as planned.

Is the factor too large? As a diagnostic, maximize date-mean gain
on the unchanged development marks over constant multipliers ≥1.
Use concavity in log multiplier and bisection. Apply that **one** fitted
factor unchanged to the later panel. No reselection, no change of
verdict. Also bound the best possible development gain if the factor
and disputed starts could both be chosen in hindsight. On the same
assignments as before, compute maxima by group over starts at each
log multiplier on [0, 8] in steps of 0.002. Bound interpolation error
using absolute curvature ≤1/4 per return for each fixed assignment.
Check every assignment is declining in aggregate at 8 by summing
maximum slopes. Report the range of observed joins and excesses over
expected across assignments too. These are measurement sensitivities,
not new predictions. No new cues or cutoffs.

## Freeze before the later panel

The unaltered development marks gave a fitted multiplier of
**1.48267422** (+0.00544464 nats). Apply the unrounded value.
It is estimated on development data and cannot replace the planned
factor of two. On development, even choosing both the timing and
multiplier after scoring gives at most 0.005746 at 15 ms and
0.006294 at 30 ms.
