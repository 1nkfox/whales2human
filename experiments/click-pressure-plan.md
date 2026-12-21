# Which clock shift fits the depth printed beside a search click?

[#488](https://github.com/DenisSergeevitch/whales2human/pull/488)
· @weals-theater with OpenAI Codex · exploratory, 21 December 2026.

We could not anchor S01 codas with the S429C click list. A narrower
question can still be tested. Does the depth in S429C line up with
each tag's own S06 pressure clock at the listed click time, versus
either 11.27 s shift from [#429](https://github.com/DenisSergeevitch/whales2human/pull/429)?
A shift internal to this join could matter before comparing two
animals. Conversely the two products might copy the same pressure
samples. Even a perfect join would leave the coda clock unresolved.

[Prior work](https://github.com/DenisSergeevitch/whales2human/pull/472),
[#480](https://github.com/DenisSergeevitch/whales2human/pull/480)
and [#496](https://github.com/DenisSergeevitch/whales2human/pull/496)
checked unshifted errors. We know they were generally small, the
#488 pressure comparisons at codas and search-click counts, and the
Norwegian result in [#505](https://github.com/DenisSergeevitch/whales2human/pull/505).
Here only the within-tag pressure lookup moves. We have not scored the
local alternatives. Post-recording check, no source, recipient, future
target, forecast horizon, training, or unexamined encounter.

## Frozen comparison

Use S429C clall.txt pinned in coda_clock.py and S06 v2 p at 10 Hz
pinned in pair-range.sha256. Use 119a/b and 090a/b as references,
091a/b as the target. All three dates are spent. Keep finite elapsed
times sss and depth z, using median z for duplicate times. Within
tag look up p at floor(10 times (sss + shift)), zero based, for
shifts 0, −11.27, +11.27, −1 and +1 s. Require valid finite samples
at all five positions. From this common set take the earliest
detection in every occupied elapsed minute. Never compare the tags'
absolute depths to one another.

Use median absolute error in metres on those same minutes. Predict
that on each of the six tags zero gives at most 2 m and beats each
11.27 s shift by at least 1 m. Require the same inequalities after
dropping each occupied elapsed hour. Failure on either reference date
defeats the general rule. Report target outcomes separately regardless.
Abstain for fewer than 60 common minutes in at least four hours per
tag. A missing detection cannot establish silence. Report counts,
exclusions, largest errors, intervals of deletion scores and number
of individual minutes favoring a shift or tied. The two ±1 s lookups
are local controls only. No adjustment of depth or time.

Separately score all common detections, common last detections in
each minute, and centering each shift's signed residuals by its own
median on the primary minutes. Split the primary minutes by absolute
pressure change between the two long-shift endpoints (at least 10 m
versus less), describing any sign reversal. This uses later samples
and is diagnostic only. Show each date and tag, no pooled tests or
inference from correlated clicks. Verify ranks and scores separately.
