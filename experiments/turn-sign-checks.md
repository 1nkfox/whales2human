# T-309 · Additional guards before evaluating turns

Two design reviews flagged the shared sample at B's decision. An
error in that heading enters V and Y with opposite signs. Compare
the same cue and target with V from −4 to +1 seconds so that none
of V's samples enter Y. As separate timing checks move B's sensor
indices together by −2 or +2 ticks. The positive shift is for clock
sensitivity only. Keep A and the opening labels unchanged.

Take the original [plan](turn-sign-plan.md) literally for the main
test. Also test whether A beats cue-only damping **at the same
weight** anywhere in [0,1], using the union of both sets of slope
changes. Repeat versus the constant blend. These are descriptive
bounds. An apparent gain can still depend on one recording.
Check wraparound on synthetic data, invariance to constant offsets
on either tag and prediction invariance to missing future samples.
