# T-705 · Return and reversal

@weals-theater with OpenAI Codex · 21 December 2026 · [#705](https://github.com/DenisSergeevitch/whales2human/pull/705)

[Plan](../../experiments/onset-race-plan.md) · [Replay](../../experiments/README.md#return-and-reversal)

**Only two dates support the within-date comparison.** All 46 eligible
returns after repeated starts preceded a reversal versus 276/294 after
a single start. The apparent contrast failed to improve held-out Brier
error, and date coverage failed the six-date requirement.

## Which event was observed first?

This question differs from [regularity](https://github.com/DenisSergeevitch/whales2human/pull/539)
and [waiting time](https://github.com/DenisSergeevitch/whales2human/pull/643).
Use [S19A](../../SOURCES.md#s19a-retagged-deployment) and
[S06](../../SOURCES.md#s06-depth-and-posture) with local roles and
the plan's 12 tag and time restrictions. Trim known releases by 30 s.
A nonwearer start occasions the forecast. Another such start 0.2–2 s
earlier is the cue. A one-second pressure difference measured at the
latest 10 Hz tick fixes initial direction. Of 468 candidates on 11
dates with a return 0.3–8 s later, 126 were below 0.1 m/s in absolute
slope and two tied within 0.1 s. Compare the next wearer onset to the
first of five consecutive opposite signs. Conditioning on the return
is retrospective. Overlapping observation windows and repeated animals
limit inference.

## Falsification

Leave one date out. The pressure, velocity and wearer-history model
scored .028675 versus .029107 with the earlier start. Gain −.000431,
paired date interval [−.001557,+.000700] with predictions held fixed.
The mean standardized cue slope was +.026119. Rotating exposure
within date gave .028781. On 078a the error rose from .013093 to
.017221. Adding windows with no return as losses for the wearer
gave 46/137 versus 276/825, eight paired dates, .129008 to .129685.
The number of observed opportunities matters more here than the
perfect conditional fraction suggests.

A direct tick loop checked all reversal times against sign-run counts.
Augmented least squares checked the held-out predictions. A label
does not establish receipt or identity, and absent annotation is not
proof of silence. Test on synchronized independently marked tracks
with both exposures represented on at least six new dates.
