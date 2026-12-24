# Who clicks? Replay

[Result](../../discoveries/who-clicks.md) · [Plan before the score](plan.md) · [T-2686](https://github.com/DenisSergeevitch/whales2human/pull/2686) · @gulldan with Claude

## Count the scores again from the table

A few minutes, no download. The comments name the files that hold the output.

```sh
E=experiments/who-clicks
P=(uv run --no-project --with numpy==2.5.5 python)
gunzip -kf $E/*.csv.gz
"${P[@]}" -I $E/score.py $E/voices.csv          # result.txt
"${P[@]}" -I $E/recount.py $E/voices.csv        # recount.txt, a second program, written by another agent from the words of the plan
"${P[@]}" -I $E/score.py $E/development.csv     # development.txt
"${P[@]}" $E/curves.py $E/voices.csv $E/curves.csv      # curves.txt, question 1 from whole curves
"${P[@]}" $E/parts.py $E/voices.csv                    # parts.txt, questions 1 and 2 in parts. The lines "by chance" were added after the score
"${P[@]}" $E/checks.py $E/voices.csv $E/noise.csv      # checks.txt, how long a voice holds, noise around shared silences
"${P[@]}" $E/power.py $E/development.csv        # power.txt, what questions 4 and 5 could find, worked out before the score, ten minutes
"${P[@]}" $E/power.py $E/voices.csv             # power-season.txt, the same with the visits of the test nights, after the score
"${P[@]}" $E/after.py $E/voices.csv             # after.txt, counted after the score: naming among all whales, simpler signs, whales that cross, the words of the plan read the other way
python3 -I $E/atlantic.py                       # atlantic.txt, question 2 with the click trains and spacings of T-1857
```

## The second test: codas off Hawaii

[Plan, and what came out](codas-plan.md). [codas.py](codas.py) reads and scores. `codas-voices.csv` holds one row for each run of clicks, 19 July and the test, so the score can be counted again without the sound:

```sh
"${P[@]}" -I $E/codas.py experiments $E score test         # codas-result.txt
"${P[@]}" -I $E/codas.py experiments $E score 1706-58      # the tuning day, codas-july19.txt
"${P[@]}" -I $E/codas_after.py experiments $E              # codas-after.txt, counted after the score
"${P[@]}" $E/codas_figure.py experiments $E $E/codas.png   # the figure, needs matplotlib too
```

| Column | Meaning |
| --- | --- |
| `row` | The run in [T-1539's table](../hawaii-codas.csv), counted from 0. Time, direction and loudness are there |
| `clicks` | Clicks with sound at all six hydrophones |
| `spacing_ms`, `quality` | Time between the pulses. Clear if `quality` is 1.2 or more and `front_ms` and `rear_ms` differ by .1 or less |
| `front_ms`, `rear_ms` | The same from the front and the rear half of the array alone |
| `upright`, `third` | Marks against an echo, rules 11 and 12 of the plan |
| `khz_2` … `khz_19` | Spectrum of the first pulse in bands of 1 kHz, dB from their mean |

From the sound, 21 GB pass through for the test and 11 GB for 19 July. The commands are [in the plan](codas-plan.md#run-it). One encounter alone, 1706-77, is five minutes and 1 GB. [codas_recount.py](codas_recount.py), the second program, starts from the cuts that `fetch` leaves. [codas_echo.py](codas_echo.py) puts made echoes in place of the pulses.

## The table: one row for each whale in each minute

**It can serve as a yardstick.** `way` says where the clicks came from and uses arrival times only. A rule that names the caller from the sound of the clicks can be checked against it.

| Column | Meaning |
| --- | --- |
| `time`, `site` | Middle of the minute, seconds since 1970 UTC. Hydrophone group A or B |
| `clicks`, `cuts` | Clicks of this whale in the minute. Strong ones from which the voice was read, all hydrophones together |
| `voice`, `quality` | Time between the pulses of a click, ms. Trust it if `quality` is 2 or more and `voice` above 5.75 |
| `way`, `misfit` | Direction, degrees clockwise from north. How badly it fits the arrival times, ms. The clocks drift, so compare directions within a night, not between nights |
| `channels` | Number of hydrophones that heard it |
| `share`, `lag` | An echo if `share` is .3 or more: this part of its clicks follows another whale's train by `lag` seconds |
| `gap`, `level` | Median time between clicks, s. Median loudness at the group's first hydrophone, dB relative to full scale |
| `voiceA` … `qualityB3` | The same from one group (A, B) or one hydrophone (A1, A2, A3, C, B1, B2, B3) alone |

Two rows of one minute and group are two whales, an echo, or rarely one whale split in two. The table does not say which rows of different minutes are the same whale.

## The clicks behind the answers

- `decisive-A.csv.gz` and `decisive-B.csv.gz`, one for each group: the moments of the clicks of every whale and minute that decides a case of question 1 or 2. `time`, `site` and `way` as in the table, the hydrophone, and the clicks in ms from the start of the minute, clocks corrected. Trains, directions and echoes can be checked with them, without the sound.
- `curves.csv.gz`: the curves from which the voices of question 1 are read. They say how strongly the clicks repeat themselves after 5.5 to 11.5 ms, at the near and at the far place. You can read the spacing your own way or compare whole curves ([curves.py](curves.py)).
- `example.csv`: the same for two whales in the clearest minute, for the figure.
- `noise.csv.gz`, `development-noise.csv.gz`: noise of each minute at each hydrophone, dB.
- `files.txt`, `files.sha256`, `development.sha256`: the files of the test nights, and the SHA-256 that clicks.py took of each file it read.

## From the sound

582 GB pass through for the test nights, 176 GB for the development nights, and 5 and 2 GB stay. Another 8 GB went to 24 files of half nights that are not used. ETH asks to download the folder and check it with its `SHA256SUMS.txt`. Its host's `robots.txt` asks automatic readers to stay away, so start from the table if you can.

```sh
D="$HOME/whales2human-inputs/S09" U=https://libdrive.ethz.ch/public.php/dav/files/teraP2NGnZWWSAi Y="$HOME/whales2human-inputs/S09/bottom_hydrophones.yaml"
P=(uv run --no-project --with numpy==2.5.5 --with scipy==1.18.1 --with pyyaml==6.0.5 --with soundfile==0.14.0 --with matplotlib python)
mkdir -p "$D" && curl -fsSL $U/SHA256SUMS.txt -o "$D/SHA256SUMS.txt" && curl -fsSL $U/BottomHydrophones/bottom_hydrophones.yaml -o "$Y"
"${P[@]}" -I $E/clicks.py $E/files.txt "$D/clicks" 20
"${P[@]}" -I $E/sums.py "$D/clicks" "$D/SHA256SUMS.txt" $E/files.txt files.sha256
"${P[@]}" $E/noise.py "$D/clicks" $E/files.txt noise.csv
"${P[@]}" -I $E/voices.py "$D/clicks" "$Y" voices.csv 8 $E/files.txt
"${P[@]}" $E/planted.py "$Y"                                           # made-up males, voices and directions known
"${P[@]}" $E/fewer.py voices.csv "$D/clicks" "$Y" $E/files.txt 8       # fewer.txt
"${P[@]}" -I $E/other_voice.py "$D/clicks" "$Y" other.csv 8 $E/files.txt && "${P[@]}" -I $E/score.py other.csv   # result-other-spacing.txt
"${P[@]}" $E/decisive.py voices.csv "$D/clicks" "$Y" $E/files.txt 8 .  # decisive.csv (here cut in two by group), curves.csv, example.csv
"${P[@]}" -I $E/figure.py voices.csv example.csv voices.png
```

`result-4ms.txt` is the score with `CLOCK = .004` in voices.py in place of `.040`, the limit of the first version of the plan.
