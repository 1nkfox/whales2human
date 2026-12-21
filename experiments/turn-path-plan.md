# Does a coda predict a shorter turn path or just closer endpoints?

T-429 · @weals-theater with OpenAI Codex · 21 December 2026 UTC · exploratory

In [#429](https://github.com/DenisSergeevitch/whales2human/pull/429)
the rotation measure uses two postures 2 s apart. The wearer can turn
and return between them. A real reduction in movement should shorten
the path sampled inside that window too. The [paired swing check](https://github.com/DenisSergeevitch/whales2human/pull/436)
used endpoints over 8 s. Here we forecast a different quantity. We have
seen those reports, including the earlier dip, and other analyses of
these recordings. No new dates, no fitted model or tuning.

## Forecast and competing explanations

At the first marked click of a nonwearer series, cut a forecast from
the wearer's recent movement by 10%. Predict its sampled angular path
per second in seconds 2 to 4. The size is motivated by #429's 3.3 vs
3.7 degrees/s. A turn back, an ongoing lull or a shared activity cycle
could imitate a response. Repeat with endpoint distance, report excess
path (path minus endpoint distance), and move the entire forecast origin
6 s earlier to target seconds −4 to −2. That negative control uses the
future event only to select the moment.

- Use [Assayag et al. S19A](../SOURCES.md#s19a-retagged-deployment)
  retag.csv and [Jacobs et al. S06 v2](../SOURCES.md#s06-depth-and-posture)
  posture and pressure with the [#207 pins](translator/sensors.sha256).
  Use one receiver per date, first alphabetic tag among the 22 there.
  Exclude 133 (clock question in #207) and 134 (compass warning in #429).
  This leaves 106a 114a 119a 061b 078a 085a 090a 091a 097a 100a 103a 115b.
  Use file seconds and stop 30 s before the suspected release in dive.py.
- Count all Focal 0 starts on these tags, header line 1. Skip simultaneous
  starts on this tag and any nonwearer start in the preceding 4 s inclusive.
  Do not condition on later answers. For a conservative retrospective
  source check, remove a candidate if on any other tag that day a series
  has the same count and every gap within 2 ms inclusive (even with a
  different credit). Also remove this match to a wearer on the same tag
  within 100 ms of onset. Require 2–41 clicks with positive intervals for
  the candidate. These annotation screens can use later clicks. The cue
  is an analyst's label, not an online detector or a known individual.
- Use k=floor(10 TsTo) at 10 Hz, sample zero at file start. Net D is
  the shortest orientation change from yaw (head), pitch and roll in
  ZYX order. L sums four such changes at 0.5 s steps. Both in degrees
  divided by two for each 2 s window. Repeat L at 0.1 s and 1 s and at
  0.5 s with heading fixed at zero. Noise may inflate fine sums.
- At each origin u (k or k−60) consider 19 earlier anchors on the same
  tag at lags 12,18,…,120 s. Use only anchors with finite movement and
  pressure throughout [−4,+4] s within recording and release bounds.
  Same coverage for u. Rank anchors by sum of absolute differences from
  u in depth at origin divided by 10 m, 4 s depth change divided by 2 m,
  and log(1+L) and log(1+D) in each of [−4,−2] and [−2,0] s. Use natural
  logs and primary geometry. Add one each for differing presence of
  wearer and nonwearer onsets in the preceding 4 s (left inclusive,
  right exclusive on the grid). Round total distance to 8 decimals,
  prefer shorter lag on ties. Take five closest or abstain. Require both
  origins. Anchors can contain calls. Missing marks do not show silence.
- Forecast each measure from the median of its five anchor outcomes in
  [2,4] s, then multiply that forecast by 0.9. Compare squared errors
  after log(1+rate). Gain is unadjusted minus adjusted error. Report
  raw target minus median for L, D and L−D (median of excesses).
  No comparison uses a later anchor. No between-date training.
  Repeat against simple persistence of the preceding two seconds.

## Decision

Average cases within date and dates equally. Require at least 100
cases on six dates, else inconclusive. The forecast needs positive
primary L gain, positive gain minus the earlier control, both still
positive after each date omission, and an exact one-sided date sign
flip tail at most .05 for the latter difference (include ties within
1e−12). Otherwise retire this forecast. Check repeated wearers and
show equal-date effects on the seven development dates and remaining
dates separately. Related dates and serial dependence limit the sign
test. Other measures are diagnostics, never replacements. A miss alone
cannot prove a turn back. Report case locators, exclusions and examples,
check the triangle inequality and a constructed return, and ask a
second analyst to reconstruct cases and scores from the inputs.
