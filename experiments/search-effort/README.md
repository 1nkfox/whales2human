# T-687 · A change in search-click pace and the other tag's movement

[Result](../../theories/failed/search-effort.md) · [Plan](plan.md) · [S687C](../../SOURCES.md#s687c-search-clicks) · [S06](../../SOURCES.md#s06-depth-and-posture)

## Reproduce

From the checkout root, use a fresh directory outside it. The commands
below use a POSIX shell, Python 3.11+ (tested with 3.13.14) and curl
with `--retry-all-errors`. Allow about 1 GB for inputs. The optional
[downloader](fetch.py) reads the published link from the authors'
supplement as text, downloads only the original table and ten sensor
files and checks their [SHA-256 values](inputs.sha256). It skips
existing verified files on retry. For manual download use the same
names and paths as the manifest, preserving the original bytes. Keep
the inputs and per-window CSVs private. No manual annotation is needed.

```sh
D=$(mktemp -d)
X=experiments/search-effort
python3 -m venv "$D/env"
PY="$D/env/bin/python"
"$PY" -m pip install numpy==2.4.6 scipy==1.17.1
"$PY" -I "$X/fetch.py" "$D"
"$PY" -I "$X/test.py"
"$PY" -I "$X/score.py" "$D" --rows "$D/dev.csv"
"$PY" -I "$X/score.py" "$D" --april --rows "$D/april.csv"
"$PY" -I "$X/check.py" "$D" "$D/dev.csv" "$D/april.csv"
"$PY" -I "$X/summary.py" "$D/dev.csv" "$D/april.csv"
```

Expect four synthetic tests, then 5,726 forecasts (.18017968 → .18024424,
737/999 rotations at least as good), 1,308 on April 1 (.18587613 →
.18586284) and `Matched 7034 rows within 1e-8`. [check.py](check.py)
reconstructs the primary rows using a separate gap scan, integer timing,
augmented least squares and an explicit intercept. It checks row keys,
A's cue, target and all five forecasts. It does not check the rotations
or sensitivities. [summary.py](summary.py) reports timing contrasts,
examples, block deletions and the best hindsight multiplier. For that
last check, regress the context residual on the fitted adjustment with
equal date weights and no intercept, truncating a negative slope at zero.

Each local row identifies B, day of year, issue second on the first tag
and the lines ending the last **regular** interval on each tag (header
= 1). A later irregular mark is allowed. The two rows for the example
ending on line 2275042 include a later mark, line 2275043. `cue` and
`self_cue` are log gap ratios on A and B. `before` is the prior change
between two consecutive 10 s blocks ending 10 s before the cue cutoff.
`target` and all forecasts are in log activity units. `repeat` carries
B's activity forward. `own` uses B alone. `no_self` uses both histories
without either pace change. `context` adds B's change and `plus` adds
A's as well. Negative `gain` means higher squared error with A's change.

## Coverage and alignment

Each ten-second grid instant contributes up to two directed forecasts.
Apply exclusions from left to right. Possible copies take priority
over gaps ≤5 ms, then inadequate or stale regular clicks. After those
screens all retained candidates were deep enough, had valid histories
and had complete, finite, variable follow-up. No ties in error.

| Date code | Grid × directions | Possible copy | ≤5 ms | Inadequate | Scored | Distinct times |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 119ab | 6,300 | 198 | 0 | 4,942 | 1,160 | 580 |
| 061bc | 4,580 | 152 | 0 | 3,116 | 1,312 | 656 |
| 078ac | 6,608 | 160 | 0 | 4,816 | 1,632 | 816 |
| 090ab | 6,480 | 136 | 4 | 4,718 | 1,622 | 811 |
| Development | 23,968 | 646 | 4 | 17,592 | 5,726 | 2,863 |
| 091ab separately | 7,118 | 152 | 0 | 5,658 | 1,308 | 654 |

There were 221,688 unique within-tag marks in development and 50,241
on April 1. The selected A histories use 210,848 and 44,246 regular
intervals counting reuse across overlapping histories. Adjacent forecasts
for B use distinct future samples. Neither multiple clicks, both directions
nor the repeated forecasts are independent encounters.

Use the [published offsets](plan.md#make-the-decision) without fitting
to movement. The check of click depth against the preceding or simultaneous
pressure sample gave median absolute differences of 0.04–0.83 m per tag.
It checks the clock **within** a tag only. At the nominal alignment each
pair had a depth difference of at least 372 m at some retained cutoff,
supporting separate animals. Clocks based on shared marks may absorb
travel time, especially with moving animals. The copy veto uses the later
end of the two matching runs, including only matches completed by cutoff.
The marks alone cannot rule out echoes, clicks assigned to the wrong
tag or missed clicks. A coverage gap never counts as silence.
