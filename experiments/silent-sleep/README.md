# T-NNNN · Is anybody heard while a sperm whale rests?

[Result](../../theories/current/silent-sleep.md) · [Saved output](results/)

Python 3.11 or newer with NumPy, SciPy and pandas. Inputs: the retagged table of [S19A](../../SOURCES.md#s19a-retagged-deployment) and the files `sw*prh*.mat` of [S06](../../SOURCES.md#s06-depth-and-posture). No plan was written, since the zero had been seen first.

```sh
python3 -I experiments/silent-sleep/score.py S19A.csv S06
python3 -I experiments/silent-sleep/check.py S19A.csv S06      # second program
```

Expect no call in 517 minutes of rest and p = 1.7e-04 and 1.1e-05. Each takes a few seconds.
