# T-NNNN · Do resting humpback whales lie along the magnetic field?

[Result](../../theories/failed/rest-compass.md) · [Plan](plan.md) · [Saved output](results/)

Python 3.11 or newer with NumPy, SciPy and pandas. Input: a folder with the files `mn*prh.mat` and `DiveInfo-mn*.csv` of [SNNNNH](../../SOURCES.md#snnnnh-humpback-tags-of-the-antarctic-peninsula), nine whales.

```sh
python3 -I experiments/rest-compass/score.py DIR --real      # also --count and --planted
```

Expect +0.28 and p = .14 for rest.
