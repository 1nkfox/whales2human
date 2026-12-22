# T-NNNN · Calls and wind

[Result](../../theories/failed/wind.md) · [Plan](plan.md) · [Saved output](results/)

Python 3.11 or newer with NumPy and pandas. Tested on 3.14.11, 2.5.5 and 3.1.2. `check.py` needs only the standard library. Get [S02](../../SOURCES.md#s02-pacific-codas), [S782M](../../SOURCES.md#s782m-mediterranean-dialects) and `DominicaCodas.csv` of [S01](../../SOURCES.md#s01-dominica-dialogues) as the [moon test](../moon/README.md) says. The digests are checked.

The wind is in [`wind.csv.gz`](wind.csv.gz): expedition, year moved by −6 to +5, local date and mean wind at 10 m in m/s. SHA-256 of the unpacked table: `056bd886f88584520b975a3ae489eaa174054d7c6028739ef381ec2ce4047148`. `fetch.py` made it from ERA5 through Open-Meteo. It asks 564 times and may have to wait for the limits of the service, so it needs up to 20 minutes. You do not have to run it.

```sh
W=experiments/wind/wind.csv.gz
python3 -I experiments/wind/score.py "$D/S02.csv" "$D/S782M.csv" "$D/S01.csv" $W --planted
python3 -I experiments/wind/score.py "$D/S02.csv" "$D/S782M.csv" "$D/S01.csv" $W --real
python3 -I experiments/wind/check.py "$D/S02.csv" "$D/S782M.csv" "$D/S01.csv" $W
```

Expect +2.2% with p 0.6724 for clicks, +3.1% with p 0.4933 for length and −2.7 points with p 0.2766 for repeats in the Pacific. Each takes a few seconds.
