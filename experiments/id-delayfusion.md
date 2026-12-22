# Does an extra receiver help at equal workload?

[Plan](id-delayfusion-plan.md) · [Daily counts and omissions](id-delayfusion-counts.txt) · [Timing checks](id-delayfusion-rotate.txt)

On the 46 automatic-only BLE pairs, 16 files had competing seeds.
Adding receiver delay evidence yielded **375 versus 349 correct out
of 408 suggestions** (+6.37 percentage points). Gains stayed positive
after omitting each date (+8 to +26 hits). Both methods reviewed
the same number per file, potentially different marks. The full rule
failed its joint target. It recovered 375/1,267 represented marks
(29.6%), issued on 9/118 outsiders (7.6%) and issued on 138/1,267
masked trials (10.9%). No independent species confirmation.

| November 2019 | Calls | Full hits | Local hits | Shifted hits | Masked full / represented |
|---|---:|---:|---:|---:|---:|
| 1 | 257 | 229 | 211 | 214 | 51/787 |
| 4 | 7 | 7 | 7 | 7 | 0/27 |
| 6 | 122 | 117 | 111 | 115 | 85/385 |
| 11 | 22 | 22 | 20 | 20 | 2/68 |

## Method and controls

Reuse #1638 early groups at the first receiver only. Within each
20-second block require multiple tracks with five or more marks
at 2–7 s. Score each 12.02–16 s mark separately. The #1641 SAV
fit supplies one logit per seed relative to the outside choice.
Recalibrate on the original five BLE transfer dates with an
intercept and standardized slopes, adding a flag for whether a
sparse delay passed the earlier test and another for a peak within
10 ms of that prediction. The local model only recalibrates the
logit. The shifted control fits and scores with predictions moved
0.5 s later. All fits include an additional masked trial for each
represented mark. No training on the four extra dates.

Keep floor(30% of real marks) per file. Apply its last retained
score to masked trials, with no quota on those trials. The raw SAV
ranking got 350/408, the shifted fit 356/408. Local had 26/118
outside and 299/1,267 masked calls. A separate Newton solve
reproduced full, local and shifted counts from the feature cache.

In a post-score check (ac031f67d), early delay availability alone
added to the local logit gave 353/408. Rotating the joint hit
vector within blocks with the full fit fixed gave 261–307 hits
(median 285, 999 draws). Only 52/77 blocks, containing 950/1,385
marks, varied. The rotation disrupts temporal structure and can
create misleading evidence. It is not a significance test.

## Fixed training cutoff and original dates

With a 70th percentile cutoff from real training scores the full
model got 376/402, compared with local 276/304 and shifted 278/306.
Only 5/118 outsiders passed the full rule but 122/1,267 masked
marks still passed. On the original five dates with calibration
trained on the other four dates, full and local gave 384 and 380
hits at 409 slots. The smaller gain cautions against generalizing
the size of the improvement. The fixed rule there gave 401/420
with 2/146 outside and 56/1,236 masked calls. These dates and
the extra dates were studied previously. Offline tracking, clock
correction and whole-file ranking limit deployment. A local
directional track does not establish an individual identity.

## Replay

Credit UNH and JASCO via [NOAA ADEON](https://doi.org/10.25921/0ysj-0c90)
and #1060 and #1152. Follow [#1641](https://github.com/alitsvin/whales2human/blob/0e562d9e0497079472b800c2ab56566eb4ea5003/experiments/id-longgap.md#replay)
through generation of longgap.npz. Follow [#1638](https://github.com/alitsvin/whales2human/blob/ce8ef07353acfead3f0bf14973369c247ec79ba6/experiments/id-oneanchor.md#automatic-only-replication)
for both sets including its pinned #1631 extension. Keep #1600
and #1615 at the revisions specified by #1638. Run in the same
Python 3.11, NumPy 2.3.5, SciPy 1.17.1 and SoundFile environment

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
src=../research-id-longgap/experiments
data=../inputs/fusion.npz
python3 -IB experiments/id_delayfusion.py ../research-id-oneanchor/experiments "$src" ../research-id-twoarrays/experiments ../research-id-lagtag/experiments ../research-id-crossmono/experiments ../inputs "$data"
python3 -IB experiments/id_delayfusion_score.py "$src" "$data" > ../inputs/fusion.txt
python3 -IB experiments/id_delayfusion_rotate.py "$src" ../inputs "$data" > ../inputs/rotate.txt
cmp ../inputs/fusion.txt experiments/id-delayfusion-counts.txt
cmp ../inputs/rotate.txt experiments/id-delayfusion-rotate.txt
```
