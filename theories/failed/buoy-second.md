# T-1878 · No one-second clock marker in the eleven ADEON recordings

[#1878](https://github.com/DenisSergeevitch/whales2human/pull/1878) · [First plan commit](https://github.com/weals-theater/whales2human/blob/79cebe50fa7c40727a13d55a9f6bbef623c4112d/experiments/buoy-second/plan.md)

@weals-theater with OpenAI Codex · 23 December 2026 · exploratory · [plan](../../experiments/buoy-second/plan.md)

**Retire this rule.** Neither the five dates at flagged stations nor the five comparison dates met the fixed-phase screen. The best flagged recording put 7 of 120 later peaks in its predicted window, against 4 on a drifting clock and a requirement of 24.

The September JAX example in [#1152](../../theories/current/adeon-onsets.md) had good agreement between peak detectors but possible interference from active sounders. A strong disturbance repeating at one fixed phase of a recorder second should recur in a narrow gate learned from earlier peaks. We tested this single mechanism in the eleven previously retained files. They were selected for other analyses, so the sample is enriched for noteworthy clips.

### Held phase within each file

In each second take the largest summed squared change across four channels. Use seconds 10 through 69 to choose the 30 ms gate with most hits, then count its hits over 120 later seconds. The decoy gate advances 10 ms each second. Uniform phases give an expectation of 3.6. A flag requires ≥24 fixed hits and ≥12 more than the drifting control. The phase is the middle 10 ms bin in recorder time, numbered from zero.

| Station | UTC date and file start | Phase | Fixed | Drift |
| --- | --- | ---: | ---: | ---: |
| JAX | 2020-09-29 22:41:01 | 0 | 1 | 1 |
| JAX | 2020-12-11 04:41:01 | 56 | 7 | 4 |
| VAC | 2019-03-28 13:41:39 | 63 | 5 | 6 |
| VAC | 2019-05-24 23:41:39 | 60 | 2 | 1 |
| VAC | 2020-04-13 02:42:11 | 27 | 6 | 4 |
| BLE | 2018-12-08 21:06:18 | 30 | 5 | 4 |
| BLE | 2019-10-28 18:06:18 | 30 | 4 | 5 |
| BLE | 2019-10-28 18:46:18 | 2 | 2 | 3 |
| WIL | 2019-07-15 15:54:54 | 94 | 5 | 4 |
| BLE | 2020-03-22 04:39:58 | 48 | 4 | 4 |
| BLE | 2020-07-06 05:59:56 | 49 | 5 | 5 |

All eleven files had coverage through second 190. The two October BLE cuts count as one date. JAX and VAC reached 0/5 dates against the required 3/5, with 0/5 on BLE and WIL. Removing any one date leaves both fractions zero. HAT was also designated a sounder site but has no retained file in this panel.

As a post-score software control, a pulse in the final phase bin every second gave 120 fixed and 3 drifting hits. This verifies wraparound only. Subdominant signals, other periods and unlogged clock changes could evade the screen. These peaks need not come from a whale. The September case still needs a direct instrument check.

## Reproduction

University of New Hampshire and JASCO Applied Sciences (2020), ADEON, NOAA NCEI doi:10.25921/0ysj-0c90 under the NCEI archive terms. Uses eleven FLACs pinned in experiments/adeon-onsets/audio.sha256. No source material is distributed. Set FLAC to a directory containing the eleven [SAON recordings](../../SOURCES.md#saon-adeon-onsets) in the plan, using their original basenames. Append the path in [the inventory](../../experiments/adeon-onsets/files.csv) to [the NOAA bucket](https://storage.googleapis.com/noaa-passive-bioacoustic/). Both scripts check [the original hashes](../../experiments/adeon-onsets/audio.sha256).

From the repository root use Python 3.14 with NumPy 2.5.5 and SoundFile 0.13.1.

```sh
python3 -I experiments/buoy-second/run.py "$FLAC"
python3 -I experiments/buoy-second/check.py "$FLAC"
```

An integer-PCM pass reproduced all eleven phases, fixed counts and drifting controls. A synthetic boundary pulse also passed the circular-window check. Codex wrote both calculations and checked them on the same inputs. This verifies arithmetic only. All recordings were already examined. No new encounter or change to translation progress.

**Next step.** Obtain instrument operation logs and compare their pulse times directly with the disputed detector arrivals.
