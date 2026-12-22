# T-1335 · Calls and the caller's own strokes

[Result](../../theories/failed/swim-rhythm.md) · [Plan](plan.md) · [Saved output](results/)

Python 3.11 or newer with NumPy, SciPy and pandas. Tested on 3.14.11, 2.5.5, 1.18.1 and 3.1.2. Place the [S19A](../../SOURCES.md#s19a-retagged-deployment) table and the 23 [S06](../../SOURCES.md#s06-depth-and-posture) tag files in a folder `D` outside the checkout. [Chorus before a dive](../README.md#chorus-before-a-dive) has the download commands. `score.py` checks the hash of the S19A table.

```sh
python3 -I experiments/swim-rhythm/score.py "$D/retagged/codas.csv" "$D/S06" --planted
python3 -I experiments/swim-rhythm/score.py "$D/retagged/codas.csv" "$D/S06" --real
python3 -I experiments/swim-rhythm/bouts.py "$D/retagged/codas.csv" "$D/S06"
python3 -I experiments/swim-rhythm/check.py "$D/retagged/codas.csv" "$D/S06"
```

Expect a planted share of 0.33 found in every set and 0.00 in 0.060. The real run prints mean `u` .7061, .5317 and .7172 for P1 to P3. The bout check prints .549 for own calls at 30 s. The second program prints .7356 on 10 dates and 414 codas. Each takes about a minute or less.
