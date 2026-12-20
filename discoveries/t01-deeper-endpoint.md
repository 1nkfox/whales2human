# T01 deeper endpoint · The proposed sustained-dive test has no outcomes on these dates

**Track T-239** · parent [T01](../theories/current/dive-intention.md) · builds on
[F05](../theories/failed/fast-listener.md) · owner @Serouce · [PR #239](https://github.com/DenisSergeevitch/whales2human/pull/239).
Sources: [S01](../SOURCES.md#s01-dominica-dialogues) dialogues and
[S06](../SOURCES.md#s06-depth-and-posture) v2 pressure/pitch (12 tag files, SHA-256
verified against inputs.sha256).

## One sentence

The T01-proposed deeper endpoint — a sustained descent crossing 30 m within 60 s of a
non-focal coda — has **zero qualifying outcomes** among the 37 shallow-listener
windows on the development dates: within 60 s the listener reaches at most 27.2 m,
and dives to ≥30 m occur only at 120–300 s, too late for the proposed window.

## Why this matters

[F05](../theories/failed/fast-listener.md) tested a short movement (≥3 m deeper in
20 s) and found the fast-opening cue added nothing. The open
[T01](../theories/current/dive-intention.md) question proposes a more meaningful
endpoint: "the onset of a sustained descent within 60 seconds that ultimately crosses
30 m." This page tests whether that endpoint is even measurable on the available
recordings, using the real sensor data.

## What was done

Download the 12 S06 v2 tag files (577 MB), verify SHA-256, and reuse F05's published
processing (listener.py) unchanged: one view per date, the shallow-clear eligibility
gate (listener ≤10 m from 5 s before onset through click five, clear of underway
descent, coverage, no competing marks, 20 s refractory). Reproduce F05's primary
sample as a guard. Then re-score the same windows with the deeper endpoint (depth
crosses ≥30 m within 60 s of click five and stays ≥30 m for 60 s after crossing;
coverage to click five + 120 s). Diagnose how deep the windows actually go at 60,
120 and 300 s. The listener is the tag wearer; the caller a non-focal role;
retrospective local roles, no proof of hearing or identity. Reused development dates
→ exploratory reanalysis, not replication.

## Results

### F05 reproduction (guard)

**37 windows, 2 deeper ≥3 m in 20 s** — reproduces F05's primary sample exactly.

### Deeper endpoint

**37 windows with coverage, 0 excluded, 0 dive outcomes.** Per date: 2015-03-02 0/13,
2015-03-19 0/5, 2015-03-26 0/7, 2015-03-31 0/12.

### Depth diagnostic (why zero)

| Window after click five | n | Median max depth | Max | Reach ≥30 m | Reach ≥100 m |
| --- | ---: | ---: | ---: | ---: | ---: |
| 60 s | 37 | 7.4 m | 27.2 m | **0** | 0 |
| 120 s | 37 | 8.1 m | 58.6 m | 3 | 0 |
| 300 s | 37 | 8.7 m | 113.1 m | 4 | 4 |

The shallow-listener windows do not reach 30 m within 60 s at all (max 27.2 m). The
listeners do dive eventually — 4 reach ≥100 m within 300 s — but the departures happen
at 120–300 s, outside the proposed 60 s window. The zero is genuine, not an artifact
of the sustain criterion.

## Verdict: evidence gap, not a testable forecast

With zero outcomes the deeper endpoint cannot be fit or scored on these dates. This
is a precise documentation of **why T01's proposed test fails on the available
data**: the shallow-listener windows selected by F05's gate rarely contain a fast
sustained departure. T01 needs new paired tags with verified shallow departures on
multiple dates (as F05 and T01 already conclude), or a longer horizon — but a longer
horizon weakens the link to the specific coda.

## What this changes, and what it does not

- **Confirms F05's infrastructure** on the real downloaded sensor data (37 windows,
  2 movements reproduced).
- **Documents the T01 evidence gap quantitatively** (0 outcomes; dives at 120–300 s).
  Does not establish or refit a listener forecast.
- **No recipient/signaling claim.** Zero outcomes means no evidence either way about
  whether a coda announces a dive; it means the proposed test is not measurable here.

## Strongest remaining rivals

The eligibility gate selects listeners already shallow and not descending, which
biases against fast departures; retrospective roles may pool callers; the 60 s
horizon is arbitrary. A different gate or horizon changes the sample, not the
conclusion that these dates lack fast sustained departures near non-focal codas.

## Reproduce

Requires the external S06 files (download from Mendeley DOI 10.17632/msvscjgtfp.2
with a browser User-Agent; SHA-256 in inputs.sha256) and S01; NumPy + SciPy. See
[experiments/README.md](../experiments/README.md#t01-deeper-endpoint).

```sh
python3 -I experiments/listener_dive.py "$D"
python3 -I experiments/listener_dive_check.py "$D"
```

The first prints `F05 primary guard: 37 windows, 2 deeper`, `0 dive outcomes`, the
depth diagnostic (60 s max 27.2 m, 0 reach ≥30 m) and `VERDICT: underpowered`. The
second (independent endpoint/diagnostic logic) prints `OK: independent recount agrees
on every decisive count.`
