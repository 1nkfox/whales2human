# T-NNNN · Wear in common calls

[Result](../../theories/failed/worn-words.md) · [Plan](plan.md) · [Saved output](results/)

Python 3.11 or newer with NumPy and pandas. Tested on 3.14.11, 2.5.5 and 3.1.2. `check.py` needs only the standard library. Download [S02](../../SOURCES.md#s02-pacific-codas) and `DominicaCodas.csv` of [S01](../../SOURCES.md#s01-dominica-dialogues) into a folder `D` outside the checkout. `score.py` checks their digests.

```sh
curl -fLsS "https://osf.io/download/9hwmj/?version=2" -o "$D/S02.csv"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/DominicaCodas.csv -o "$D/S01.csv"
python3 -I experiments/worn-words/score.py "$D/S02.csv" "$D/S01.csv" --planted
python3 -I experiments/worn-words/score.py "$D/S02.csv" "$D/S01.csv" --real
python3 -I experiments/worn-words/check.py "$D/S02.csv" "$D/S01.csv"
```

Expect +6.1% with p shorter 0.8988 in the Pacific and −4.3% with p shorter 0.1643 off Dominica. All three take less than a minute together.
