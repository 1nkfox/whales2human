# T-2002 · The step from click to click, tested on males off Norway

[Result](../../theories/current/step-norway.md) · [Plan](plan.md) · [Saved output](results/)

Python 3.11 or newer with NumPy and pandas. Input: `Supplement_data.csv` of [S299R](../../SOURCES.md#s299r-regular-search-trains), SHA-256 `6727f0d724cfdc52c54b620380b85d944ce3f41bfdc4be2b305550523005587d`.

```sh
E=experiments/step-norway
python3 -I $E/score.py Supplement_data.csv --real      # the vote, a minute, also --planted
python3 -I $E/check.py Supplement_data.csv             # second program
python3 -I $E/attack.py Supplement_data.csv            # attempts to break it, two minutes
```

Expect −0.59 (p .0005) in the vote and 52.9% (p .22) in the second program.
