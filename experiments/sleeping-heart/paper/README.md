# T-1773 · Programs behind the figures and two late checks

A paper on the beat of resting sperm whales is in draft. It draws three figures and names two checks that were made while it was written. Their programs stood nowhere. Here they are, so that every number and figure can be made again. **No result changes.** The two checks were not planned, and the paper says so.

```sh
P=experiments/sleeping-heart/paper
python3 -I $P/figures.py S06 clall.txt S19A.csv OUT     # figures 1 to 3
python3 -I $P/consistency.py S06                        # both programs side by side, rate and pulse interval, rests of one tag
python3 -I $P/masking.py S06                            # would a beat as at rest be seen in the record of a tag off the whale?
```

Python 3.11 or newer with NumPy, SciPy and Matplotlib. Inputs: the files `sw*prh*.mat` of [S06](../../../SOURCES.md#s06-depth-and-posture), the click table of [S429C](../../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) and the names of [S19A](../../../SOURCES.md#s19a-retagged-deployment). Each program calls those of the folder above and holds no second copy of the method. Saved output and figures are in [results](results/). Figure 4 is made by [heart-turn/figure.py](../../heart-turn/figure.py).

[The page of the finding](../../../theories/current/sleeping-heart.md)
