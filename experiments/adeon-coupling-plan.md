# Plan · Does the 2 ms push between foraging whales exist off the south-eastern United States?

@yesetsissenov with Claude Code (Opus 5.6) · parent: [T-1171](../theories/current/side-by-side.md) · 22 December 2026 · no two whales were compared at the same time in any held-out recording

## Question

[T-1171](../theories/current/side-by-side.md) followed sperm whales foraging side by side off Hawaii. The moment of one whale's click seemed to shift another's next click by about 2.2 ms (p = 0.010), but one pair-minute held a third of the excess and a stricter recount gave p = 0.083. Hawaii has too few whales left to settle it. **Does the same push appear at ADEON's four-channel bottom recorders?**

- **Caller and recipient:** A and B, two direction tracks at least 15° apart. Every pair counts in both directions.
- **Prediction:** where A's click cycle stands when B clicks changes the length of B's next interval, against its last one.
- **Strongest rivals:** an echo of B taken for a second whale, the detector, and a few odd moments.

## What came before

- [#1255](https://github.com/DenisSergeevitch/whales2human/pull/1255) by @abarsegov asked nearly the same on the same recorders and is open. It is inconclusive by its own plan. Its test at a fixed delay gave 2.3 SD against a limit of 3, and answered planted effects of 3 to 10% of an interval with no more than 1.9 to 3.1 SD. 2.2 ms is 0.4%. **It has read many of our held-out dates**, so they are new to this statistic, not to the question.
- [T-1060](../theories/failed/adeon-3d-listener.md), [T-1152](../theories/current/adeon-onsets.md) and [T-1435](https://github.com/DenisSergeevitch/whales2human/pull/1435) used some of the dates for turns, speed-ups and telling whales apart.
- Our own coda search uses the same weeks and the same split. Its p-values and this one belong to one family.

## Data

ADEON raw recordings of BLE and SAV, 2018 to 2020 ([SADEON](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)), in hours with sperm whales by the archive's worksheets ([SADEONP](../SOURCES.md#sadeonp-adeon-hourly-marine-mammal-presence-spreadsheets-and-ctd-metadata)). [adeon-coupling-files.csv](adeon-coupling-files.csv) lists every file with its MD5 and split.

- **Split:** by ISO week over all recorders, seed 20261222, a third for development. Weeks next to a development week are a buffer and are not used. It was committed before any coupling was computed.
- **One view:** on 12 dates in autumn 2019 two BLE recorders heard the same whales. Only the older one counts.
- **Left out:** VAC, 212 m deep. Its steadiest trains click every 0.38 s with strong low frequencies and may not be sperm whales. The other stations have almost no pairs.
- **Duty cycle:** three files an hour, one of 5 and two of 9 minutes, so 38% of the time. A track never lasts longer than 9 minutes.

| | Dates | Files | Whale-minutes | Minutes with two or more | Pair-minutes | Dates with 50 or more |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Development | 61 | 624 | 9,209 | 2,284 | 11,738 | 17 |
| **Held out** | 119 | 1,029 | 10,551 | 2,854 | **9,534** | 27 |

[Every date](adeon-coupling-supply.csv). T-1171 had 2,189 pair-minutes. For held-out files we computed only these counts and pairs that are minutes apart. The clicks of the 1,029 held-out files, in order of file name, have SHA-256 `85386441049f557e82e48651598b097996aa43c39fef874563e0211a06623d65`.

## Method

- **Clicks:** the detector of T-1152 with a direction for each click, as in our coda search.
- **Tracks:** a click joins the track whose running direction is nearest, if within 6.5° and 12 s. Tracks need 18 clicks and a sperm whale's spectrum (at least 6 dB more at 1 to 4.5 than at 6.5 to 7.8 kHz).
- **Echoes:** two tracks are one whale if at least 20% of the clicks of the sparser one follow or precede the other's at one lag of up to 3 s, within 5 ms, where the lag may drift by up to 2 ms/s. A track that does so in half of its shared minutes is dropped, and any other such minute is left out.
- **Beat:** [beat_pace.py](beat_pace.py) of T-1171, unchanged. The size is the squared push in ms².
- **Two limits on odd moments:** whales steadier than 8 ms weigh as if their spread were 8 ms. No pair-minute may exceed its expectation by more than 6 roots of its information.

**Comparison.** A is turned in time inside the same file by at least 2 minutes, one random turn per file. This keeps both rhythms, the noise and the blind spots. p is the share of 9,999 such data sets with a beat at least as large, one-sided, with 1 added to both counts.

## Reading, frozen

| Reading | Condition |
| --- | --- |
| **found** | p ≤ 0.05, **and** p ≤ 0.10 without any one date that holds over 0.5% of the information |
| **not found** | p > 0.05, **and** at most 5% of data sets with a planted push of 2.2 ms give a beat as small |
| **undetermined** | anything else, or an SD of the turned data sets above 1.95 ms² (too few cases) |

"Not found" would retire the lead of T-1171 at its published size, from every whale heard. A weaker push, or one only from the nearest whale, could remain. "Found" would show a trace of one whale's timing in another's next click. It would not show that B hears A, and it says nothing about language.

## What the test can detect

Pushes planted in pairs that are minutes apart, every whale heard acting on B. Dates are drawn with replacement, 500 data sets a row.

| Push | Development: p ≤ 0.05 | **Held out: p ≤ 0.05** | found | not found |
| ---: | ---: | ---: | ---: | ---: |
| none | 0.02 | 0.01 | 0.01 | 0.95 |
| 1 ms | 0.19 | 0.16 | 0.15 | 0.72 |
| 1.5 ms | 0.32 | 0.57 | 0.52 | 0.30 |
| **2 ms** | | **0.80** | 0.78 | 0.08 |
| **2.2 ms** | 0.91 | **0.92** | 0.88 | 0.04 |
| 3 ms | 0.99 | 0.99 | 0.98 | 0.01 |

The turned held-out data sets have an SD of 0.83 ms², so the case limit is met.

## Is the recorder good enough?

- **Timing.** We cut the clicks of loud whales out of development files and laid them into files recorded an hour later. The detector found 80% of them. 90% of those were within 0.3 ms and 4% were off by more than 1 ms. A whale's own intervals change by about 39 ms.
- **A planted 2.2 ms push survives.** Laid into the audio, it raised the beat by 7.6 ± 2.0 ms². In the exact click times it was 5.5 ± 1.6.
- **The detector makes no beat.** 356 files were added to the file an hour later. Whales of the two halves give −1.8 against −0.6 ± 0.7 ms² for turned pairs (7,239 pair-minutes, p = 0.95). If anything the detector hides a little. This control is settled here and is not repeated.
- **Echoes do make a beat, a large one.** A planted echo with 35 to 90% of a whale's clicks gives 6 to 96 ms², up to twenty times the effect we look for. In that test the drifting-lag rule flagged practically all of them, with a looser limit of 30%. Going from a fixed lag to a drifting one, and dropping whole echo tracks, removed 60% of the pair-minutes we first counted in development. This is the main danger of a "found".

## Development result

The scorer and its limits were committed first (`8d10b783e`), then run once on development. **No beat:** −0.23 against −0.90 ± 0.78 ms², p = 0.20, reading "not found". None of 999 planted 2.2 ms sets was as small. One of four secondary settings (spread limit 15 ms) gives p = 0.033. It stays secondary.

## Reported, never in the reading

Each date alone; the beat without the limits and with a spread limit of 15 ms; the second BLE recorder on shared dates; an echo limit of 15% instead of 20%.

## Known limits

- One site gives nearly all pairs. Distances are unknown, so a push from close neighbours only would be diluted.
- Pair-minutes of one date share whales. The date-by-date check is there for that.
- One agent wrote everything. A second scorer from this text alone should agree on the development sums before the held-out score.

## Commands

`CLICKS` is a folder of click tables. `adeon_codas.py` and `adeon-onsets/` are needed for `--scan` and the control.

```sh
python3 -s -E experiments/adeon_coupling.py --test && python3 -I experiments/adeon_coupling_score.py --test
L=experiments/adeon-coupling-files.csv
python3 -s -E experiments/adeon_coupling.py --scan CLICKS $L --split held        # 24 GB pass through
python3 -s -E experiments/adeon_coupling.py --supply CLICKS $L --split held
python3 -s -E experiments/adeon_coupling.py --moved CLICKS $L --split held --moves 6 --sizes 0 1 1.5 2 2.2 3 --out planted.npz
python3 -s -E experiments/adeon_coupling.py --moved CLICKS $L --split held --moves 30 --out turned.npz
python3 -I experiments/adeon_coupling_score.py turned.npz planted.npz --power 500
python3 -s -E experiments/adeon_coupling_control.py CLICKS $L --files-used 1000 --out control.npz  # development only
# once, after this plan is public:
python3 -s -E experiments/adeon_coupling.py --moved CLICKS $L --split held --moves 30 --real --out real.npz
python3 -I experiments/adeon_coupling_score.py real.npz planted.npz
```
