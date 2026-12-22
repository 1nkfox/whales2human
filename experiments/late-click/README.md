# T-1767 · A late click before a pause

[Result](../../theories/current/late-click.md) · [Plan](plan.md) · [Saved output](results/)

Python 3.11 or newer with NumPy, pandas and SciPy. `check.py` needs only the standard library. Inputs: `clall.txt` and `ListOfTagsUsed.txt` of [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), checksum in `score.py`.

```sh
python3 -I experiments/late-click/score.py "$D/clall.txt" "$D/ListOfTagsUsed.txt" --real
python3 -I experiments/late-click/check.py "$D/clall.txt"
python3 -I experiments/late-click/curve.py "$D/clall.txt" "$D/ListOfTagsUsed.txt"
python3 -I experiments/late-click/after.py "$D/clall.txt" "$D/ListOfTagsUsed.txt"
```

Expect 148 tags, area .713 to .733 (+0.019, −0.002 to +0.039) and a median ratio of 3.9 in the second program. `curve.py` (chance of a pause by size of the delay) and `after.py` (delay against the whale's own jitter) were written after the score. Each takes 10 to 20 seconds.
