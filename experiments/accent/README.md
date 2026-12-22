# T-NNNN · The accent of a clan across numbers of clicks

[Result](../../theories/current/accent.md) · [Plan](plan.md) · [Saved output](results/)

Python 3.11 or newer with NumPy and pandas. Tested on 3.14.11, 2.5.5 and 3.1.2. `check.py` needs only the standard library. Inputs: [S02](../../SOURCES.md#s02-pacific-codas), SHA-256 `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf`, and `DominicaCodas.csv` of [S01](../../SOURCES.md#s01-dominica-dialogues), `53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45`, both checked by `score.py`.

```sh
curl -fLsS "https://osf.io/download/9hwmj/?version=2" -o "$D/S02.csv"
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/DominicaCodas.csv -o "$D/S01.csv"
python3 -I experiments/accent/score.py "$D/S02.csv" "$D/S01.csv" --real
python3 -I experiments/accent/check.py "$D/S02.csv" "$D/S01.csv"
python3 -I experiments/accent/place.py "$D/S02.csv" "$D/S01.csv"
```

Expect r +0.75, +0.64 and +0.59 with p 0.0024, 0.0036 and 0.0060 in the Pacific, 74% of clans guessed right against 14%, and r +0.63 for speed off Galápagos alone. Each takes less than a minute. `--planted` gives the sets that were run first. Their column *100%* is the real data, see the plan.
