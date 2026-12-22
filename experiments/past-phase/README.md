# Replaying the second-half forecast

[T02 · #1350](https://github.com/DenisSergeevitch/whales2human/pull/1350)
· [Result](../../theories/current/past-phase.md)
· [Frozen plan](plan.md) · [Later calibration](calibration.md)
· [Displaced pairs after review](moved-plan.md)

Use an external directory D and Python with NumPy (tested with
CPython 3.11.1 and NumPy 2.2.6). From the repository root in Bash,
using an environment with that dependency installed, run

```bash
set -eu
D=$(mktemp -d)
mkdir "$D/S08K"
R=https://raw.githubusercontent.com/lemonleks/whales2human/bbb15e18a30b6ff0f12c9bf8a09591b56aaf7f24/S08K
for date in 2017-07-16 2017-09-18 2017-10-28; do
  curl -fsSL --retry 2 "$R/$date.npy" -o "$D/S08K/$date.npy"
done
python3 -I experiments/past-phase/score.py "$D" --cases > "$D/cases.csv"
python3 -I experiments/past-phase/check.py "$D"
python3 -I experiments/past-phase/moved.py "$D"
```

The first program prints diagnostics to stderr with `--cases`,
otherwise it prints just the summary to stdout. All three programs verify
[SHA-256](../beat-pace.sha256) before loading arrays without pickle.
Use the original manifest and tables together. No hand labelling.
These are @lemonleks' time and direction estimates from NOAA PIFSC's
[HICEAS recordings](../../SOURCES.md#s08-hawaiian-array) for
[#1171](https://github.com/DenisSergeevitch/whales2human/pull/1171).
See [the upstream replay](../README.md#side-by-side) for the audio
and detector. All calculations here start from the detections.

## What to expect

In date order, MSE of history → phase is 572.54752730 → 575.10645010,
969.69209309 → 973.35178000 and 1763.98057469 → 1782.84473548 ms².
Equal-date gain −8.36092350, clock −9.75372767, 10 ms plant
+2.38533604. Verdict `inconclusive`. In `check.py`, `small_gain` is
−7.73849656 ms² when the 2.2 ms beat is added to the observed response.
For [the same beat alone](calibration.md#signal-alone), the last three
columns give `signal_base` and `signal_phase` MSEs of 3.09578585 and
2.47335891 ms², and `signal_gain` of +0.62242694 ms². The checker also
verifies the gain identity for each forecast.

The third program prints coverage for every signed shift in minutes
(A file start minus B file start). Of 18 shifts per date, 1, 5 and 10
respectively have enough forecasts and minutes. That permits 50 of
5,832 shift combinations. All 1,000 draws yielded scores, 10 had enough
support. Expect 25, 38, 56, 69 and 397 draws satisfying both gain
conditions for 0, 2, 3, 4 and 10 ms respectively, before other guards.
The [full table](../../theories/current/past-phase.md#could-a-genuine-beat-fail-the-test)
gives the score distribution. The draw order is date, shift then offset
for each contributing pair in B file and first-mark order.

| Stage | July 16 | September 18 | October 28 |
| --- | ---: | ---: | ---: |
| Files read / listed | 117 / 117 | 270 / 270 | 271 / 277 |
| Marks used / listed | 64605 / 64605 | 87228 / 87228 | 161468 / 165133 |
| Marks on tracks of ≥18 raw marks | 42649 | 47894 | 109943 |
| After suppressing repeats | 42528 | 47730 | 109635 |
| Tracks with ≥18 retained before second 30 / all linked tracks | 568 / 1042 | 664 / 1256 | 1528 / 2783 |
| Directed pairs too close / possible echo | 536 / 0 | 388 / 2 | 1798 / 2 |
| Remaining pairs with <12 fit rows / with ≥12 | 2841 / 31 | 3366 / 32 | 12435 / 39 |
| Nominated pairs / pairs with test rows | 27 / 8 | 30 / 17 | 37 / 10 |
| Training rows for contributing pairs | 156 | 291 | 168 |
| B marks in test interval after nomination / eligible | 594 / 97 | 838 / 143 | 824 / 32 |
| Below / above the scoring band | 6 / 14 | 8 / 32 | 6 / 12 |
| Of those above, no next mark within 1.5 s | 4 | 8 | 0 |
| In band but another A mark within 15 ms | 1 | 7 | 0 |
| Distinct file minutes with forecasts | 6 | 8 | 7 |

The [file list](../beat-clicks.md5) and [split](plan.md#previously-seen)
identify all views. Use the detector's whole-second filename clock.
On October 28 three steps last 56, 102 and 59 seconds. Skip both files
at each. Keep the rest in the same encounter. July 31 and its continuation
after midnight are outside the analysis. An eligible row needs regular
recent intervals on both tracks, current separation and A age within
the planned range. All 272 eligible rows are scored, including missing
next marks. The source gives no assurance of complete detection.

## Inspect a miss

The CSV identifies the table by day, file start by UTC HHMMSS and
the latest A and current B by **one-based** table rows. `t_s` is seconds
from the file start. `age` is time since A and `sep` the lesser of
historical and current absolute direction differences, in ms.
`pace` is B's rolling median. `next_ms` is the observed gap up to
1500 ms (NaN thereafter). `clean` flags the retrospective subset only.
Add `pace` to `y` for the bounded target and to `baseline` for the
history forecast. Then add `move` or `clock` to that forecast.
`plant_err` is the 10 ms plant's baseline residual. Subtract
`plant_move` for its updated residual. All are in ms. Keep cases local.

## Verification

Codex froze the plan at 4922c704, scored and recounted at 77d60ac8,
then recorded the separate calibration at 6aafa7df. The first summary
hit a NumPy field-name collision and the extended checker briefly
shadowed a function name. Both were corrected without changing the
design. At 4df29058 deleting all later marks and tracking again at
**every** issue time preserved all choices and predictions within
10⁻⁹ ms. The original and final case tables matched byte for byte.

A separate Codex agent implemented [check.py](check.py) from the plan.
Both scripts use [the same direction tracker](../beat_pace.py).
The checker independently reconstructs histories with binary searches,
tests all 12-gap alignments and fits by augmented least squares.
Counts and MSEs agree to eight decimals. We also checked the four
small plants against the linear response to unit sine and cosine
(the excess gain is 2.2²/2 times the sum of their gains).

After the review, [moved.py](moved.py) used linearity to refit all
planted amplitudes at once. A separate calculation sharing the
track and eligibility helpers refitted the planted outcomes directly
by augmented least squares. All five pass counts, mean gains and
percentiles matched to six decimals. Splitting nomination out of
the checker for this diagnostic left its original output unchanged.
These checks reuse the same recordings. None verifies the underlying
detector or provides biological replication.
