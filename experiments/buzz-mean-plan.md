# T-300 · A turn inside a minute

21 December 2026 UTC · @lazarevtill with OpenAI Codex

The [earlier timing check](../theories/failed/buzz-blocks.md#why-no-clock-choice-can-pass)
rules out a schedule rescue. Leave those clocks and scores alone.
Keep looking for two tag audio streams with a verified feeding
arrival. Recheck the Delaware and Azores sources, new PRs after
#431 and other releases. Apply the [existing test](buzz-slowing-plan.md)
only to untouched dates meeting its acoustic and pressure criteria.

## Can a new source be identified?

Fais et al. (2016) Table 1 includes 206a and two Norwegian whales
tagged on day 199 of 2005. I have seen the table and Figure 1,
a raster plot with a very deep northern dive. Panel A identifies
a photographed animal. Do not assume that identifies panel B.

Compare panel B to the S148M minute depths for the three northern
whales in Table 1 (196a, 199a, 199b) and 199c as a decoy. Read the
colored curve at each available horizontal pixel, masking the photo,
key and grey symbols. Match by minimizing mean absolute depth error
over 54 minutes, testing every whole-second start with full support
in the file. Use the first 27 minutes for selection, the rest for
validation. Interpolate the chart only for matching, never for the
turn test. Require at least 20 checks on each half, both errors
below 20 m and no other dive (different tag or >5 min away) within
20 m of the winning early error. Report runner-up and missing trace.
Compare with the release's buzz count in that interval as a diagnostic.
This is a source cross-check. Pixels do not resolve the 2–3 m guards.

## A different test if the audio is missing

**Exploratory, on spent dates.** I know endpoint scores and movement
on these tags. I have checked the field definitions but have not
computed the following outcome. Can a companion buzz distinguish
turns that a small net change or a net reversal can miss? In oriented
depth (positive along B's prior direction), let s, m and e be the
first, mean and next first depth in one minute. Count m−s ≥3 m and
m−e ≥10 m. Some sample must reach at least m. Thus the whale went
at least 3 m farther and came back at least 10 m by the end. This
does not establish motion in the last 15 s or rule out earlier turns.
Missing this sufficient condition does not rule out a turn.

- Verify the distinction first on all scored three-second decisions
  from the [blocks](buzz-blocks-plan.md), each time once. Use the
  mean of all available samples from t inclusive to t+60 exclusive.
  Tabulate against the original full and stricter outcomes by date.
  Check the advance and retreat directly in each positive trace.
  Do not change the proxy in response to these counts.
- In Norway use the original 621 development decisions, both directions
  of 199a/b, 182a/b and 186a/b. Keep the [level rules](buzz-level-plan.md),
  time boundaries, exposure masks, measured zero starts and completed
  cue bin on A. Its end is 60 to <120 s before t. This is an emission
  proxy. The 2019 release has no minute mean. Abstain on missing means.
- Use the original recipient and shared history logistic models
  and penalty. Add the signed difference between the preceding
  minute mean and the midpoint of its endpoints, divided by 10 m,
  to both. Positive means B made more progress early in the minute
  than a constant pace predicts. Also include the ratio of absolute
  last to previous net movement. Use the following mean for the
  outcome only. Train on the other two dates, never the test date.
  If a training set has one class, abstain for that fit.
- Reuse the fixed odds multiplier 1.5 raised to the observed buzz
  flag minus its expected probability from both histories. Lower
  log loss should favor adding the mark. Weight recipients equally
  within each date and dates equally. Require at least ten witnessed
  turns, two dates with a marked turn and both labels for training.
  With support, a nonpositive saving defeats the update. Require a
  saving ≥.01, better than B alone, positive after each date omission
  and better than 95% of the original 1,999 within-hour timing controls
  for a candidate. Otherwise inconclusive. Show changes by recipient,
  counts and errors including a miss, and challenge the score on the
  first decision in each uninterrupted travel run. Recount outcomes
  directly and verify predictions independently.

Record all limits. This cannot establish reception, hearing or a
listener response. Stop with the original field test unscored if no
new recording qualifies.
