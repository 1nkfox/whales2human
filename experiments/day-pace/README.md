# Pace of hunting whales, by day and from hunt to hunt

[Plan 1](plan.md), exploratory, scored · [Plan 2](plan-confirm.md), on unused pairs, not scored yet

Python 3.11 or newer with NumPy. Keep these files of [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) outside the repository. No licence is stated, so no click rows are published here. The programs check the first two by SHA-256.

- `clall.txt`, under "Related Files" in the authors' supplement
- `ListOfTagsUsed.txt` and `data/ACCURATE_spermwhale_sizefromIPIs.xlsx`, revision `f35af43` of the authors' repository

```sh
E=experiments/day-pace
python3 -I $E/day_pace.py clall.txt ListOfTagsUsed.txt --planted                 # planted.txt, a minute
python3 -I $E/day_pace.py clall.txt ListOfTagsUsed.txt --score sizes.xlsx        # output.txt
python3 -I $E/same_hunt.py clall.txt ListOfTagsUsed.txt --planted                # planted-hunts.txt
python3 -I $E/same_hunt.py clall.txt ListOfTagsUsed.txt --score                  # output-hunts.txt
python3 -I $E/after.py clall.txt ListOfTagsUsed.txt sizes.xlsx                   # after.txt, checks that were not planned
python3 -I $E/confirm.py clall.txt ListOfTagsUsed.txt --old                      # confirm-old.txt, opened pairs against strangers
python3 -I $E/confirm.py clall.txt ListOfTagsUsed.txt --planted                  # confirm-planted.txt
python3 -I $E/confirm.py clall.txt ListOfTagsUsed.txt --rehearse                 # strangers in place of the companions
```

`confirm.py --score` opens the new pairs.
