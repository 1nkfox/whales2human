# T-PRNUM · Does the ending rule need a listener?

[Result](../../theories/current/ending-without-listener.md) · [Plan](plan.md) · [Saved output](results/)

Python 3.11 or newer with NumPy. No other package. Put the inputs in one folder `$D` outside the checkout.

```sh
Z=https://raw.githubusercontent.com/nplresearch/sperm-whale-foraging-tactics/8ae26d84773c1748a65d23e0a3a6799161f6f79e/data/dswp
F=https://public-pages-files-2025.frontiersin.org/articles/417124/file
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01.csv"
curl -fLsS "https://osf.io/download/9hwmj/?version=2" -o "$D/S02.csv"
curl -fLsS "$Z/buzz_clicks.csv" -o "$D/buzz_clicks.csv"
curl -fLsS "$Z/buzz_events.csv" -o "$D/buzz_events.csv"
curl -fLsS "$F/Data_Sheet_1.ZIP/417124_supplementary-materials_datasheets_1_zip/1" -o "$D/ds1.zip"
curl -fLsS "$F/data_sheet_2.zip/417124_supplementary-materials_datasheets_2_zip/1" -o "$D/ds2.zip"
curl -fLsS "$F/data_sheet_3.zip/417124_supplementary-materials_datasheets_3_zip/1" -o "$D/ds3.zip"
curl -fLsS "https://zenodo.org/records/3981161/files/sw17_196a_data.mat?download=1" -o "$D/sw17_196a_data.mat"
(cd "$D" && shasum -a 256 -c -) < experiments/ending-without-listener/inputs.sha256

X=experiments/ending-without-listener
for what in calls planted dominica norway azores; do python3 -I $X/score.py "$D" $what; done
python3 -I $X/check.py "$D"
python3 -I $X/after.py "$D"
```

Each step takes seconds.

- `calls` repeats the counts on the W01 page: 71/74 and 52/54 against 32.67, in the Pacific 268/285 and 123/129 against 105.17.
- `planted` shows what the test can tell on made-up buzzes.
- `dominica` ends with *in between: it works without a listener in milliseconds, not in clicks*, `norway` with *in between*.
- [check.py](check.py) was written by a second agent from the text of the plan alone. It reaches step 4 of the plan, in between, too. Its section 6 shows why the row with W01's own opening is no evidence.
- [after.py](after.py) was written after the score and holds everything the page marks as such.

[score.py](score.py), [rule.py](rule.py) and [buzzes.py](buzzes.py) were frozen with the plan and have not changed. For the single Azores whale the frozen program prints a verdict that means nothing. Its numbers are in section 1 of `after.py`.
