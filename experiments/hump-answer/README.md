# T-NNNN · Do humpback whales answer each other?

[Result](../../theories/failed/hump-answer.md) · [Plan](plan.md) · [Saved output](results/)

Python 3.11 or newer with NumPy, SciPy and pandas. Input: the files `*_focal_classification_final.csv` and the archives `<tag>_data files.zip` of [SNNNNH](../../SOURCES.md#snnnnh-humpback-groups-with-a-tag-on-every-whale), checksums in [inputs.sha256](inputs.sha256). The archives have 3.5 GB. The vote needs the tables only.

```sh
E=experiments/hump-answer
python3 -I $E/score.py DIR --real                  # the vote, also --loose, --validation, --concurrent, --count, --planted, --clocks
python3 -I $E/peaks.py DIR ZIP_A ZIP_B LAGS/A_B.csv   # for every two tags of a group, A and B as in mn23_201a
python3 -I $E/audit.py DIR LAGS                    # after the vote: is the answer another whale?
python3 -I $E/groups.py DIR LAGS                   # by group, with the margin of loudness
python3 -I $E/loud.py DIR LAGS                     # callers louder by 6 dB or more
python3 -I $E/echo.py LAGS/mn23_204b_mn23_204c.csv # an echo as a second caller
python3 -I $E/check.py DIR ZIP_A ZIP_B             # second program
```

Expect 104 of 742 runs against 44.6 by chance in the vote, and in the audit a kept lag in 24 of 37 answers, 47 of 69 changes of the marked caller and 1,028 of 1,172 pairs with the same caller. `loud.py` gives 4 of 227 against 4.2.
