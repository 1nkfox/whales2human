# Fives and sixes elsewhere: replay

[Plan](plan.md) · [Trial on made-up worlds](control.txt)

Python 3.11 or newer, standard library only. Keep the two tables outside the checkout: `rsos211737_si_002.xlsx` from [figshare 19732274](https://doi.org/10.6084/m9.figshare.19732274.v1) and the analyzed codas `hvj6k.csv` from [OSF W39RM](https://osf.io/download/hvj6k/). The program stops if a checksum differs.

```sh
python3 -I experiments/five-six-elsewhere/five_six.py "$D/rsos211737_si_002.xlsx" "$D/hvj6k.csv" --count --control
python3 -I experiments/five-six-elsewhere/five_six.py "$D/rsos211737_si_002.xlsx" "$D/hvj6k.csv" --score
```

About one minute each.
