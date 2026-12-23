# T-1985 · Do sperm whales open a conversation with a long call?

[Result](../../theories/current/long-hello.md) · [Plan](plan.md) · [Saved output](results/)

Python 3.11 or newer with NumPy, pandas, SciPy and xlrd. Inputs: `S782M_codas.csv` ([S782M](../../SOURCES.md#s782m-mediterranean-dialects)), `S02_pacific.csv` ([S02](../../SOURCES.md#s02-pacific-codas)), the worksheets of [S04](../../SOURCES.md#s04-may-recordings), the table of [S19A](../../SOURCES.md#s19a-retagged-deployment) and the files `sw*prh*.mat` of [S06](../../SOURCES.md#s06-depth-and-posture).

```sh
E=experiments/long-hello
python3 -I $E/score.py S782M_codas.csv S02_pacific.csv S04 --real      # the vote, also --planted (slow for the Pacific)
python3 -I $E/check.py S782M_codas.csv S02_pacific.csv                 # second program
python3 -I $E/look.py S19A.csv S06 S06_NEW                             # the look at Dominica, and attempts to break it
python3 -I $E/may.py S782M_codas.csv S02_pacific.csv S04               # 2018 without doubled worksheets
```

Expect −0.14 (p .96) in the vote and +1.27 (p .0002) off Dominica.
