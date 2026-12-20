# Does one whale's faster clicking predict a short pause in another?

T-153 · @alex-karo · [#153](https://github.com/DenisSergeevitch/whales2human/pull/153) · 2026-12-20

**Inconclusive.** The forecast improved on two dates. On the second
date, 141 of 240 shifts of the same cues did at least as well. On both
dates we got lower error by raising the probability every time,
without checking which way the click rate changed.

A feeding buzz is a rapid series of clicks. A whale can resume ordinary
clicking before its next buzz. This separates the pause here from the
wait in [#127](https://github.com/DenisSergeevitch/whales2human/pull/127).
We use the same tag groups as [#101](https://github.com/DenisSergeevitch/whales2human/pull/101)
and [#121](https://github.com/DenisSergeevitch/whales2human/pull/121).
See [T02](shared-rhythm.md) and the [earlier timing failure](../failed/rapid-invitation.md).

## What could we predict at the start of B's buzz?

Predict a recorded pause under two seconds after that buzz. Take A's
latest buzz that ended 30 to 600 seconds before B started. Compare its
peak click rate in half-second bins with A's previous peak. Raise the
forecast by five percentage points for a rise, lower it by five for a
fall and keep it for a tie. Use only earlier measurements for prediction.
The forecast assumes the analyst knows which starts are buzz starts.
The original team could use later clicks to identify them.

Fit on three wearers from July 18, 2005. Keep each pair from 2017
together through midnight. History uses B's previous pause, click rate,
depth, movement, buzz duration and time since the end. Context adds A's
recent movement, timing, duration and depth information. The last column
reverses the update. Lower mean squared probability error is better.
Average within each B, then across wearers on a date.

| Group | Short / scored | History | Context | With rate change | Opposite |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2005 fit | 31/251 | .10795 | .10608 | .11021 | .10580 |
| July 1, 2017 | 45/60 | .51920 | .49743 | .48676 | .51009 |
| July 5, 2017 | 46/71 | .54921 | .56897 | .54754 | .56529 |

Both test dates cleared the .002 gain target and beat history. The
training loss prompted a [step size check](../../experiments/buzz-pause-plan.md#t-153-after-training-before-the-two-2017-groups).
Even with hindsight the best step was zero in training. In the test
groups the best steps were .567 and .592, saving .09490 and .16501
against context. These use the outcomes. We kept .05 for every test.

## Did the particular buzz matter?

| July | Short after fall / tie / rise | A buzzes | Lower / same / higher error | Rotations as good |
| --- | --- | ---: | --- | ---: |
| 1 | 14/20 · 7/8 · 24/32 | 28 | 29 / 9 / 22 | 9/196 |
| 5 | 11/18 · 3/5 · 32/48 | 31 | 38 / 7 / 26 | 141/240 |

Shift the ordered rate changes around each A tag. Keep all uses of
one buzz together. Try every pair of shifts, including the original.
The second date failed the planned 5% limit. These counts measure
sensitivity to alignment. They cannot provide independent encounters.

- July 1 gave 26/34 short for B tag a and 19/26 for b. Error fell by
  .01206 and .00928. July 5 gave 15/27 and 31/44. Error **rose**
  by .01656 for a and fell by .05943 for b. The most used A buzz
  supplied six forecasts on July 1 and nine on July 5.
- Drop any one A buzz. Gains ranged from .00370 to .01467 and
  .01686 to .02565. Drop any UTC hour. Ranges were .00370 to .01522
  and .01999 to .02639. Moving A's clock by −10 or +10 seconds gave
  .01418 or .01704 and .01888 or .01683.
- Require B's prior pause to finish before A's buzz starts. Gains were
  .00362 on 12 and .03659 on 11. B could still be hunting already.
- At a .50 decision threshold, errors fell from 45 to 44 on July 1
  and stayed at 46 on July 5. The only decision change was at
  `sw17_182a_31`. The rise at `sw17_182b_29` moved .497 to .547
  for a short pause. The same cue moved .275 to .325 at
  `sw17_182a_32`, where the pause was long. At `sw17_186a_67`
  a rise at `sw17_186b_99` moved .184 to .234 for another long pause.

## What went wrong with the baseline?

Short pauses were much more common in the test groups. A constant
probability of .50 costs .25 on either day and beats both fitted
models. We added the following checks **after scoring**.

| Group | Always raise context by .05 | Use B's last pause alone | Last pause plus rate change |
| --- | ---: | ---: | ---: |
| 2005 fit | .10817 | .18355 | .18885 |
| July 1 | .44367 | .26386 | .26515 |
| July 5 | .51532 | .24242 | .24333 |

The last-pause forecast gives .75 after a short pause and .25 otherwise.
Adding the cue made it slightly worse on both test dates. A general
increase can correct some of the fitted model's underprediction.

Of the short pauses, 30/31 in training and **91/91 in testing** were
recorded as zero. Set zeros aside and only 15 and 25 test cases remain,
all long. Gains are −.00503 and −.00377. This selects on the outcome.
We cannot tell if a zero records an immediate return to ordinary clicks
or reflects how the analyst marked the boundary. An empty annotation
cannot establish silence.

## What counts as evidence?

We use the audited series and movement summaries of
[Isojunno and Miller](../../SOURCES.md#s101b-buzz-tables), with
[2005](../../SOURCES.md#s95t-norway-deployment-clocks) and
[2017](../../SOURCES.md#s101t-paired-tag-times) deployment times.
We assign series to separate tag wearers before comparing rates.
The audit used sound and spectrograms. Peak rate uses automatic
detections. We cannot check each direct path, echo or competing pulse
from the table. No case failed the one-second start and end copy check.
Millisecond rounding does not establish clock accuracy. The 30 s
buffer cannot establish range, arrival or hearing. Prey, dive phase,
equipment and annotation practice could differ between groups.

| Group | Audits | Outside | B history | No A | A history | Boundary | Rate | Scored |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 199 | 586 | 0 | 56 | 200 | 79 | 0 | 0 | 251 |
| 182 | 230 | 80 | 36 | 32 | 21 | 1 | 0 | 60 |
| 186 | 466 | 170 | 20 | 152 | 35 | 4 | 14 | 71 |

These are first exclusions. Both histories need a previous end within
600 s. Boundary includes incomplete follow-up inside the time window.
No further cases lacked pause or movement values or had a pause beyond
the next marked start. We count marked buzzes, with no estimate of
individual click counts. Two reused test groups cannot establish
replication.

OpenAI Codex selected the test, wrote and ran the analysis for
@alex-karo. A separate calculation used calendar times, decimal
seconds, a search by ordered end times and augmented least squares.
It matched all 382 sets of four source keys and all three main
probabilities within 1e-10. It also reproduced both rotation counts.
This checks the calculation on the same recordings.

**Next test.** On new paired tags, verify A's clicks on B's recording.
Have an independent analyst mark B's first ordinary click after each
buzz without seeing A's rate. Check zeros against the audio. Compare
with B's own recent pause frequency before testing any rate update.

[Plan](../../experiments/buzz-pause-plan.md) · [Replay](../../experiments/README.md#buzz-pauses) · [Log](../../LOG.md#contributions)
