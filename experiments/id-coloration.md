# Stable accuracy concealed changes in adult assignments

[Plan](id-coloration-plan.md) 9d85c3ec9 · [Decisions](id-coloration-decisions.csv) · [Results by date and label](id-coloration-results.txt)

**Both smooth filters changed three of 50 cepstral decisions (6%,
above the planned 5%).** Each corrected two errors and introduced
one. The corresponding autocorrelation models changed six and nine.
Half gain changed no answer. The failure concerns decision stability.
The mean accuracy of the cepstral model held up.

| Held audio | Cepstrum | Changes | Autocorrelation | Changes | Cepstrum without shared audio | Changes / 26 |
|---|---:|---:|---:|---:|---:|---:|
| Original |82.05%|0|63.62%|0|76.67%|0|
| Half gain |82.05%|0|63.62%|0|76.67%|0|
| Plus |84.60%|3|57.27%|6|80.00%|3|
| Minus |84.47%|3|72.86%|9|83.33%|2|
| Delayed copy |84.12%|7|55.77%|11|70.00%|2|

At clip end classify catalogue IDs 5560 and 5561 within 1+1+3 on
Jan 23, Feb 3 and Feb 17, 2005. Keep #1544's original anchors and
rhythm. Train on the two other dates, equal weight to each ID-date
cell. Standardize on the training rows only. Average held accuracy
equally over IDs and dates. For the two slopes, add or subtract
one third of the preceding sample at each sample in the held
window, using the original continuous audio for context. The
amplitude response at DC differs from Nyquist by a factor of two.
The separate stress test adds half the sample 44 places earlier.
Apply no clipping or requantization. Both models see exactly the
same perturbed waveform. Changes include both directions. Excluding
both ends of exact nonconstant block matches leaves 26 clips and
only one example for one ID on Feb 17. The simulated filters cannot
measure how often such changes occur in the field.

## Missing labels

[Follow-up plan](id-coloration-open-plan.md) 45216812c · [Decisions](id-coloration-open.csv) · [Counts](id-coloration-open.txt)

After seeing the adult result, repeat #1544 agreement on 15 splits
holding out a date and a name from each fit. Both #1538 verifiers
use their original .80 cutoff. Recompute both profiles and the
strongest lag on each held variant. Count a decision only on agreement.
The stability veto additionally requires agreement across original,
plus and minus. Each missing clip appears once. Known clips recur.

| Rule | Missing named / 190 | Known correct / 393 | Wrong known | Changed / 583 |
|---|---:|---:|---:|---:|
| Original or half gain |7|123|2|0|
| Plus |7|115|2|16|
| Minus |11|123|2|21|
| Delayed copy |12|105|2|64|
| Stability veto |4|106|1|21|

Both slopes meet the aggregate missing, precision and recovery goals.
The veto removes three false missing names and one known error at
the cost of 17 correct assignments. It recovers 1/133 for 5560,
8/105 for 5561, 74/91 for 5703 and 23/64 for 5727. Pooled scores
obscure severe differences in coverage.

## Chronological and later checks

[Transfer plan](id-coloration-transfer-plan.md) 2d52b2962 · [Results](id-coloration-transfer.txt)

After the masked comparison, train only on earlier dates with both
same and different cross-date training pairs. The original agreement
rule got 30 known calls right and one wrong. The stability veto
retained 28/132 and made no known error. Both rejected all twelve
first arrivals of 5130. **The veto missed the 25% recovery target
at 21.21%.** Training on all 231 library clips, the veto still named
802 as 5727 and rejected 808 on each channel in 2007. This meets
the at-most-one rule on 13 missing trials. The two channels share
the same recording and the 13 clips represent 12 audio components.
There was no known caller to recover in 2007. Catalogue assignment
can itself use acoustic features. No independent caller, recipient
or behavioral consequence is inferred.

## Replay

Credit Sharma et al. [S01](../SOURCES.md#s01-dominica-dialogues),
Paradise et al. and DSWP [S07](../SOURCES.md#s07-wham-clips).
Follow [#1535](id-outsiders.md#offline-replay) for data and software.
Use S07 clips 1–362 for the primary and masked analyses. The last
command also uses 777–816. The scripts regenerate the derived CSVs.
The open script runs the adult comparison and the transfer script
runs both. No recordings are distributed.

```sh
export OPENBLAS_NUM_THREADS=1
python3 -IB experiments/id_coloration.py ../inputs > ../adult.txt
python3 -IB experiments/id_coloration_open.py ../inputs > ../masked.txt
python3 -IB experiments/id_coloration_transfer.py ../inputs > ../later.txt
cmp ../adult.txt experiments/id-coloration-results.txt
cmp ../masked.txt experiments/id-coloration-open.txt
cmp ../later.txt experiments/id-coloration-transfer.txt
git diff --exit-code -- 'experiments/id-coloration*.csv'
```

[Separate calculation](id_coloration_check.py) from the raw clips
and [fixed anchors and rhythm](id-coloration-anchors.csv) reproduced
the adult scores and changes using Fourier autocorrelation and a
Newton solver. It also recomputes block overlaps. It does not check
anchor selection or the open catalogue fits. With Python 3.11,
NumPy 2.3.5 and SciPy 1.17.1 compare with [check output](id-coloration-check.txt).
Model 0 denotes autocorrelation and 1 cepstrum, with columns in
original, half gain, plus, minus and delayed order.

```sh
python3 -IB experiments/id_coloration_check.py ../inputs
```
