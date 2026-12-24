# T-2675 · Replay

Page: [A bat's call does differ by the bat it is meant for, but we cannot call that a name](../../theories/current/bat-listener-names.md). Plan: [plan.md](plan.md).

Data: Prat, Taub, Pratt and Yovel 2017, [figshare collection 3666502](https://doi.org/10.6084/m9.figshare.c.3666502), CC0. Put `Annotations.csv` and `FileInfo.csv` in `$DATA`; SHA-256 in the plan. Python 3.12, NumPy 2.5.5. No downloaded code is run.

```sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -I list_archives.py zipdir.json                      # what is in the archives, 27 MB
python3 -I select_calls.py $DATA zipdir.json young.csv       # counts.txt
python3 -I select_adult.py $DATA zipdir.json adult.csv
python3 -I read_sound.py young.csv zipdir.json young.npz     # about 330 MB pass, 34 MB are kept, 20 minutes
python3 -I read_sound.py adult.csv zipdir.json adult.npz     # about 40 MB pass
python3 -I bat_names.py toy                                  # toy.txt
python3 -I bat_names.py calibrate young.csv young.npz        # calibration.txt, 10 to 15 minutes
python3 -I bat_names.py score young.csv young.npz            # score.txt, 15 seconds
python3 -I published_style.py adult.csv adult.npz all        # published_style.txt, first line
python3 -I published_style.py young.csv young.npz            # the rest
python3 -I checks.py young.csv young.npz $DATA               # checks.txt, chosen after the score
python3 -I recount.py $DATA young.csv young.npz              # recount.txt, 3 minutes
```

`read_sound.py` names recordings the server refused; read those again before scoring. In our run 12 were read in a second pass. `calibrate` was run part by part (`size`, `power:0.05,0.06`, `false`, `travel`, `echo`), each with its own random start, so one run of all parts gives slightly other counts.
