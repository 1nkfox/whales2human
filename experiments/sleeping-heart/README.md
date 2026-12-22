# T-NNNN · The heart of a sleeping sperm whale

[Result](../../theories/current/sleeping-heart.md) · [Plan](plan.md) · [Saved output](results/)

Python 3.11 or newer with NumPy, SciPy and, for `after.py`, pandas. Input: a folder with the 2014 to 2016 tag files of [S06](../../SOURCES.md#s06-depth-and-posture), for `after.py` also the table of [S19A](../../SOURCES.md#s19a-retagged-deployment).

```sh
python3 -I experiments/sleeping-heart/score.py "$D/S06" --developed
python3 -I experiments/sleeping-heart/score.py "$D/S06" --real
python3 -I experiments/sleeping-heart/check.py "$D/S06"
python3 -I experiments/sleeping-heart/after.py "$D/S06" "$D/S19A.csv"
```

`--developed` runs on the one tag that shaped the method, `--real` on the seven held out. Expect a beat in 28 of 28 rests, a fixed shape in 24, p 0.0001 for rates by tag, and no climb through a rest (p 0.3438). The second program finds a beat in 19 of 28 and agrees within one a minute in 24. `after.py` was written after the score: awake against asleep, compass, size. The longest takes about a minute.

`results/heart.png` is drawn from our own derived numbers: strength of the filtered push in the calmest 40 s of one rest, and the rate of every rest.
