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

## After the later scores and the two template tests

[7e49e1b](https://github.com/Waland2/whales2human/commit/7e49e1b3)
gave +0.039356 for doubling and +0.024750 for the development fit
on the separate seven dates. [a4701f5](https://github.com/Waland2/whales2human/commit/a4701f5f)
favored A at 43 and abstained at 141 (0/10 mixtures detected).
Two limits warrant retrospective checks. No new forecasting rule.

1. Could even the *whole* B call have A's pulse signature? As a source
   sensitivity, rebuild comparisons on surviving pauses only. For each
   call use the median of at least three positive IPI1–40 values other
   than 65535, on the [#403](../theories/failed/size-reply.md) grids.
   Require ≥10 safe A medians on that tag and B's return median more
   than 0.10 ms from their median, following #548's band. Then require
   its previous call also be far and both B medians within 0.05 ms,
   following [#176](../theories/current/alternating-voices.md). Report
   lost support against the same five-date and 40-change floors. These
   checks use future marks, and cannot prove identity.
2. A strong A pulse can conceal B. Can we predict channel 2 from
   channel 1 as on other A pulses? In the same windows, fit a complex
   gain per Fourier bin on A alone (Hann, ridge 0.001 times the maximum
   summed channel-1 power). Compare residual RMS at B1 with the range
   on held-out A pulses. Test sensitivity by adding the B exemplars to
   each held-out A at −0.2, 0 and +0.2 ms, zero padding, at full
   and half amplitude. Count mixtures above the largest A-only error.
   This checks masking in these snippets, with no claim that excess
   energy identifies its source. Keep the original abstention.

## Last data-quality check

Reading the misses exposed a 4.7 µs gap on line 2838, the only
changed forecast on 097a. I found positive gaps below 15 ms on
43 development calls and seven later calls, including otherwise
unsafe rows. As a post hoc measurement check flag these entire calls
as unsafe, using the same intersection rule, and repeat the nominal
score without tuning. The 15 ms limit matches the primary pulse
screen and is a stress test, not a biological minimum.
