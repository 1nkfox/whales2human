# T-1481 · Magnetic storms

[Result](../../theories/failed/magnetic.md) · [Plan](plan.md) · [Saved output](results/)

Python 3.11 or newer with NumPy, pandas and SciPy. Tested on 3.14.11, 2.5.5, 3.1.2 and 1.18.1. The programs read dates and values with [experiments/moon/score.py](../moon/score.py). Get S02, S782M and S01 as its [README](../moon/README.md) says, and the index from [S1481K](../../SOURCES.md#s1481k-magnetic-index):

```sh
curl -fLsS https://kp.gfz.de/app/files/Kp_ap_Ap_SN_F107_since_1932.txt -o "$D/kp.txt"
python3 -I experiments/magnetic/score.py "$D/S02.csv" "$D/S782M.csv" "$D/S01.csv" "$D/kp.txt" --planted
python3 -I experiments/magnetic/score.py "$D/S02.csv" "$D/S782M.csv" "$D/S01.csv" "$D/kp.txt" --real
python3 -I experiments/magnetic/check.py "$D/S02.csv" "$D/S782M.csv" "$D/S01.csv" "$D/kp.txt"
```

Expect r +0.002 (p 0.98) for length and +0.014 (p 0.86) for clicks in the Pacific. The index file grows every day, so its digest will differ from ours. Values to 2025 are the ones used.
