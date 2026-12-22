# T02 follow-up · power of the shorter-wait prefix cue

Design calculation for [the merged #1327](../wait-count/README.md) follow-up.
The [plan](../wait-count-power-plan.md) was frozen before the numbers.
The [report](../../theories/current/wait-count-power.md) gives the answer
and its calibration caveat. No new observations are used.

Inputs are the same pinned S01 and S19A tables as #1327 (digests checked
by `score.py`): S01 `sperm-whale-dialogues.csv` at `7228c8e`, S19A
`dswp-2014-2016-retagged-maor-2025.csv` at `aab40e2`.

From the repository root with Python 3.11+ and NumPy, keeping all output
outside the checkout:

```sh
D=~/w2h_data
python3 -I experiments/wait-count-power/power.py "$D/S01.csv" "$D/S19A.csv" "$D/power.csv"
python3 -I experiments/wait-count-power/check_power.py "$D/S01.csv" "$D/S19A.csv" "$D/power.csv"
```

`power.py` prints the rebuild of #1327's screened sample and stops if it
differs from the published figures: n = 110, 11 dates, date-equal MSE
3.690514977 → 3.285086812 (saving +10.99%), 11 of 11 negative slopes,
range −0.2435 to −0.0939. It then prints 96 lines (6 dates × 4
decisions per date × 4 β) and writes `power.csv` with columns
`dates, per_date, beta, reps, pass, sign_only, gain`. Runs in about 20 s.

Expected headline numbers: β = 0 pass at 6 dates × 3 decisions = 12.5%;
at 12 dates × 20 decisions β = −0.10 pass = 84.0% with β = 0 pass =
3.5%. `check_power.py` (plain loops, own seed 777) prints
`independent cell D=12 n=20 beta=-0.1: 325/400 = 0.812` and
`within=True`.

The [plan](../wait-count-power-plan.md) fixes the reading rule: any
β = 0 cell above 10% is reported as a calibration problem, and cells
whose β = 0 rate exceeds 5% have no quoted power. The pool is drawn with
replacement from 110 reused decisions; it is arithmetic, not evidence
about whales and does not move the progress bar.
