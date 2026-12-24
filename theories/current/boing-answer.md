# T-2687 · Minke whales seem to wait after hearing a distant neighbour call

**The planned test is undecided.** It asked whether a minke whale calls more or less in the seconds after a neighbour's call reaches it from 5 to 15 km. It found 4,366 calls where 4,527 were due: 0.96 times the usual (95% range 0.90 to 1.00). No answer and no clear holding back.

**A strong pattern appeared when we looked closer, after the score.** Whales that call slowly, about every 7 minutes, seem to wait. From 10 to 30 s after another slow caller's sound *arrives*, they make **0.65 times** the usual number of calls (0.62 to 0.68). This holds for callers 10 to 45 km away, on 211 of 221 days with enough calls, and in all five seasons.

**The silence moves with the travel time of the sound.** A call from 13 km needs 9 s to arrive, and the quiet time begins about 23 s after it was made. From 42 km it needs 28 s, and the quiet time begins at about 40 s. Weather, hour or season cannot do that. A reaction to the heard sound can.

**So far this is exploratory.** We chose the 10 to 30 s and the split into slow and fast callers after seeing the data. It needs a fresh season or another place.

This is about minke whales, not sperm whales. Nobody here has listened to the sounds.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2687](https://github.com/DenisSergeevitch/whales2human/pull/2687) · 24 December 2026 · [plan, public before the score](../../experiments/boing-answer/plan.md) (`b6d003367`) · [output](../../experiments/boing-answer/output.txt) · [replay](#replay)

## Why minke whales

We ask whether one sperm whale's sound changes what another does. Mostly we do not know who called, where the listener was, or when the sound got there.

Off Kauai the US Navy has recorders on the sea floor. [Martin et al. (2022)](https://doi.org/10.3389/fmars.2022.897298) used 47 of them to place 223,732 calls of minke whales, named *boings*, and joined them into 2,245 tracks, one whale each. So caller, listener and distance are known. They showed that a minke often switches from a call every 7 minutes to one every 40 seconds when another caller is near. They did not report what single calls do.

## The planned test

"Due" is the listener's own number of calls when the arrival is moved by 1 to 5 minutes. It keeps each whale's rhythm and the busy minutes. Ranges come from drawing whole days again.

| | Observed | Due | Ratio | 95% range |
| --- | ---: | ---: | ---: | --- |
| **5 to 15 km, 4 to 19 s after arrival** | 4,366 | 4,527 | **0.96** | 0.90 to 1.00 |
| Without the day that moves it most | | | 0.95 | 0.88 to 0.99 |
| 45 to 90 km, meant as "too far to hear" | 9,015 | 9,440 | 0.96 | 0.93 to 0.98 |
| 5 to 15 km, before either could hear the other | 3,420 | 4,350 | 0.79 | 0.73 to 0.83 |

By the rule, a range wholly between 0.90 and 1.10 would have meant "no reaction of a tenth". The lower end is 0.899. The verdict is **undecided**.

The planned rows showed why. Fast listeners: 1.06 (1.02 to 1.09). Slow ones: 0.80 (0.72 to 0.86). From 19 to 34 s after arrival: 0.90 (0.85 to 0.93). At 15 to 30 km: 0.87 (0.83 to 0.91).

**Three choices of our plan hid the pattern:**

- It mixed slow and fast callers. Fast ones make 64% of the calls due and show no waiting.
- It looked too early, 4 to 19 s. The quiet time is deepest at 15 to 30 s.
- It took whales over 45 km away as unable to hear. They show a weaker form of the same pattern, so they were a poor comparison.

## What we saw after the score

Calls 10 to 30 s after arrival, observed against due. "Slow" is at most 7 calls in the 640 s around the moment.

| Distance | Slow listener, slow neighbour | Slow listener, fast neighbour | Fast listener, slow neighbour |
| --- | ---: | ---: | ---: |
| 5 to 10 km | 0.70 (0.53 to 0.84) | 0.86 | 0.97 |
| **10 to 20 km** | **0.52 (0.47 to 0.57)** | 0.92 | 0.99 |
| **20 to 30 km** | **0.58 (0.54 to 0.62)** | 0.94 | 1.02 |
| **30 to 45 km** | **0.75 (0.72 to 0.77)** | 0.98 | 1.00 |
| 45 to 60 km | 0.86 (0.83 to 0.89) | 0.99 | 1.05 |
| 60 to 90 km | 0.89 (0.84 to 0.94) | 0.95 | 1.05 |

Two fast callers: 1.00 to 1.04 up to 60 km. The number of calls is usual just as the sound arrives, falls from about 5 s on and is back after 35 to 60 s ([second by second](../../experiments/boing-answer/profile.txt)).

The weaker effect of a fast neighbour is partly built in: it calls again after some 40 s, so there is hardly an undisturbed time to compare with.

## Attempts to break it

| Other explanation | Check | Result |
| --- | --- | --- |
| Both whales follow the same outside clock | Work out the arrival with a wrong speed of sound | The dip is deepest at the true 1.5 km/s: 0.70. At 1 km/s 0.78, at 3 km/s 0.81, with no travel time 0.88 |
| The finder loses a call that follows another | A lost call leaves a gap of two usual gaps | Such gaps are not more frequent: 7.3% against 7.3%. Slightly longer gaps are: 29.4% against 25.2%. Made-up losses give the first picture, made-up waiting the second |
| Same, by another route | Fast listeners pass through the same finder | They miss nothing (0.99 to 1.02 at 10 to 45 km) |
| A few whales or days | Leave out the heaviest day; count days and tracks | 0.65 still. 783 of 908 tracks with 5 or more calls due are below |
| Bad positions outside the field | Only whales inside it | 0.60 (0.55 to 0.65) |
| Chance of the method | Tracks moved in time, 40 runs | 0.98 to 1.02 |

**One thing we cannot explain.** Some calls are also missing *before* either whale could hear the other: 0.84 among two slow callers at 10 to 45 km, 1.00 among two fast ones. The finder may lose a few there, since double gaps are a little more frequent (7.6% against 7.4%). Two whales that waited for each other last time may also still be out of step. We did not separate these. The dip after arrival is deeper and has a different kind of gap.

## What follows for sperm whales

- **Can follow:** a reaction to a call can be a *silence*, tens of seconds long, in an animal more than ten kilometres away. A test that looks only for replies in the next seconds would miss it. A test that mixes animals in different states can come out empty, as ours did.
- **Can follow:** the travel time is a strong check. If a pause in one whale moves with its distance from the caller, shared surroundings are ruled out. It needs positions of both whales, which our coda tables do not have.
- **Does not follow:** that sperm whales wait, listen or answer. The short pause after another whale's coda ([T-1402](pause-summary.md)) lasts about two seconds, much of it is the whale's own pause after its own coda, and who makes the rest is open. This page does not change that.
- **Does not follow:** that a boing means something. Waiting may serve only to be heard, or to hear better.

## What would settle it

A fixed test on boings not in this table: slow with slow, 10 to 45 km, 10 to 30 s after arrival, at most 0.80 with the range below 1, and deepest at the true speed of sound. The recorders off Kauai have run in other years. We found no open table of those. The older open set from the same place, [DECAF](https://seamap.env.duke.edu/dataset/675/html) of 2006 and 2007, has by its description about three hours of calls joined across recorders, partly in ten-minute pieces. That is too little.

## Limits

- Every row of the open table was used in the first look. There is no untouched part.
- A "track" is not a named whale. One animal may return in many tracks.
- The open copy has no track number. We cut it where the time runs back or a gap exceeds 40 minutes. That gives 2,162 tracks instead of 2,245; about 83 pairs of tracks are joined.
- The direction of the reaction is not separate in two slow callers: each is listener and neighbour in turn.
- Whether a boing can be heard at 45 to 90 km was not checked.
- Only calling whales are in the table. Silent listeners are unknown.

## Checks

A second program with the standard library only gives the same counts: 4,366 and 4,526.8 near, 9,015 and 9,439.7 far, 11,643 and 17,883.6 for the later result ([output](../../experiments/boing-answer/check.txt)). The same agent wrote it. Nobody else has checked the result yet.

Before the score the rule gave no false yes in 100 runs on tracks with the link cut, one in 300 with artefacts added, and found a planted 15% effect in at least 92% of runs.

## Replay

Python 3.11 or newer. All but `check.py` need numpy. `BOINGS` is a file outside the repository, SHA-256 in [inputs.sha256](../../experiments/boing-answer/inputs.sha256).

```sh
cd experiments/boing-answer
python3 -I boing.py fetch BOINGS             # about 5 minutes
python3 -I boing.py counts BOINGS
python3 -I boing.py made-up BOINGS 100 20261224   # about 20 minutes
python3 -I boing.py score BOINGS             # output.txt
python3 -I after.py BOINGS                   # after-output.txt, 3 minutes
python3 -I lost_or_late.py BOINGS            # lost-or-late.txt
python3 -I profile.py BOINGS                 # profile.txt
python3 -I check.py BOINGS                   # check.txt
```

Data: Guazzo, R. (2022), *Minke whale localized acoustic detections off Kauai*, version 1.0.0, Naval Information Warfare Center Pacific, OBIS-SEAMAP, [doi:10.82144/505c7146](https://doi.org/10.82144/505c7146), CC BY-NC 4.0, read through [OBIS](https://obis.org/dataset/a980a1b5-c77e-43ee-8548-f9a5eb506e2a). First described by Martin, Guazzo, Helble, Alongi, Durbach, Martin, Matsuyama and Henderson (2022). The table is not copied here.
