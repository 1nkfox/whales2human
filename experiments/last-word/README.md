# T-NNNN · The last call of an exchange

[Result](../../theories/failed/last-word.md) · [Plan](plan.md) · [Saved output](results/)

Python 3.11 or newer with NumPy and pandas. Tested on 3.14.11, 2.5.5 and 3.1.2. `check.py` needs only the standard library. Input: the retagged table of [S19A](../../SOURCES.md#s19a-retagged-deployment), outside the checkout. `score.py` checks its digest.

```sh
curl -fLsS https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$D/S19A.csv"
python3 -I experiments/last-word/score.py "$D/S19A.csv" --planted
python3 -I experiments/last-word/score.py "$D/S19A.csv" --real
python3 -I experiments/last-word/check.py "$D/S19A.csv"
```

Expect 94 exchanges on 14 dates and p 0.2432, 0.9722 and 0.9979 for opener, switch and slowness. Each takes a few seconds.
