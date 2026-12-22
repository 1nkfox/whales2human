# T-1794 · Does a whale break a call off and start it again?

[Result](../../theories/failed/slips.md) · [Plan](plan.md) · [Saved output](results/)

Python 3.11 or newer. `score.py` needs nothing else, `check.py` needs NumPy, pandas and SciPy. Input: the table of [S19A](../../SOURCES.md#s19a-retagged-deployment).

```sh
python3 -I experiments/slips/score.py S19A.csv --count
python3 -I experiments/slips/score.py S19A.csv --real
python3 -I experiments/slips/check.py S19A.csv
```

Expect 8 of 16 broken pairs with the short call first. Each takes a few seconds.
