# Replay of T-2617

Standard library only, Python 3.11 or later. Get the three tables from the links in [SOURCES.md](../../SOURCES.md) (S02, S28V, S782M). The program checks their SHA-256.

```sh
A="pacific_coda_data.csv rsos211737_si_002.xlsx hvj6k.csv"
python3 -I day_style.py $A --count                     # counts.txt
python3 -I day_style.py $A --control 1 300 nolink      # one line of control.txt, about 2 minutes; no name: all 41 worlds
python3 -I day_style.py $A --score                     # result.txt, about half a minute
python3 -I recount.py $A                               # recount.txt, a second program written from the plan's text
for p in "1 3" "2" "4 5 6" "7" "8"; do python3 -I checks.py $A $p; done    # checks.txt, chosen after the score, about 15 minutes
```

[Plan](plan.md) · [page](../../theories/failed/day-style.md). No source rows are included. The values by day in `result.txt` derive from S02, S28V (CC BY 4.0) and S782M (CC BY-SA 4.0). Those from S782M are shared under the same terms.
