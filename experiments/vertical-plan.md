# How much of another train could arrive before the next start?

@vezmenov · exploratory acoustic test · 2026-12-20 ·
[W03](../discoveries/paired-starts.md) · [F01](../theories/failed/rapid-invitation.md)

A simple following rule predicts that a second source waits for the
first two clicks of the leading source before starting its own series.
At click two, there should still be time to forecast the second start
if the rule applies. A rival is shared timing or an earlier cue. One
well-assigned counterexample could exclude waiting for the gap in that
example. This is a feasibility test, not a trained behavioral forecast.

## Data before acoustic inspection

[Jacobs et al. S06](../SOURCES.md#s06-depth-and-posture), Mendeley
v2, deployment 1, all 30 five-channel WAV files from 13 April 2018,
18:57:42 through 19:26:42 file starts. One event, independent of the
dates in W03 and of [#29](https://github.com/DenisSergeevitch/whales2human/pull/29).
The earlier work used the S06 movement tags, not these array channels.
Known before this plan: archive metadata, checksums, WAV headers,
published methods and summaries, prior examples including [#36](https://github.com/DenisSergeevitch/whales2human/pull/36).
No outcomes or pulses inspected. Keep the date together. No claim
of a second sample from dividing the recording.

## Unit and failure rule

- Detect short coda-like series of ≥3 pulses with consecutive gaps
  50–350 ms. Use stable time differences across hydrophones for path
  assignment, independent of whether two series start together. Keep
  opportunities ≥1 s from the start and ≥2 s from the end of each
  file. Require clear leading edges, coherent arrivals at four or
  more sensors and evidence against duplicate pulse assignments and
  reflected copies. Check nearby rival clicks and earlier possible
  continuations. Do not equate path labels with identified animals.
- Use channel 3 (one-based) as reference. Take adjacent starts on
  distinct paths with 0 < B1−A1 ≤250 ms. Calculate B1−A2 and B1−A1
  separately on each synchronized channel. If B1 is earlier than A2
  at any receiver on direct paths, the indirect route via B cannot
  explain B1 as a response to that gap. Require ≥4 agreeing margins
  below −10 ms for a strong timing contradiction and check sensitivity
  at −20 ms. Separately test for reversed first-click order, allowing
  10 ms uncertainty. Compare to 250–1500 ms starts and the number
  expected when rotating whole series in time, retaining gaps. Near
  starts mechanically favor a negative margin. No p-value on whales.
- Develop a detector and explicit exclusion rules using individual
  waveform and path diagnostics before scoring pairs. Freeze them in
  a commit. Count all exclusions, candidates, ambiguous cases and
  failures. Independently remeasure each decisive margin directly on
  the raw channels. A clean positive margin merely permits waiting.
  No reliable pair leaves a coverage gap. No claim of hearing,
  causation or replication of the shared pattern change.
- Supply file hashes, a repeatable script and source locators, no audio
  or sensitive locations. Test with Python 3, NumPy and SciPy, using
  the original files outside the checkout.

```sh
python3 -I experiments/vertical.py "$D" --details
```
