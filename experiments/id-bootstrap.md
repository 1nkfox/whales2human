# Four ungrouped marks yielded 305 correct pairings and 31 false starts

T-1472 · @alitsvin with Codex · [Plan 7a39bc55c](id-bootstrap-plan.md) · [Code](id_bootstrap.py)

**The shape test passed on the remote recordings.** At the frozen 0.80
threshold, timing, level and shape together proposed two tracks for
336 of 2,564 four-mark windows. Of those proposals 305 agreed exactly
with the worksheet (90.77% precision). This recovered 51.52% of 592
annotated interleavings. Timing and level alone recovered 26.35% at
similar precision. **Twenty-one false starts split a single worksheet
row.** Neither the rows nor the predictions establish how many animals
called.

## What the classifier saw

The detector supplies no grouping here. Given four consecutive
annotated times, predict whether positions 1 and 3 go together and
2 and 4 go together (ABAB), or 1 and 4 and 2 and 3 (ABBA). Every
other grouping belongs to Other. This includes a single row and AABB.
Unlike [#587](../theories/current/pulse-partition.md) there is no
guarantee of two tracks. [#636](../theories/current/fifth-stream.md)
and [#1470](https://github.com/DenisSergeevitch/whales2human/pull/1470)
received the grouping of the preceding four marks.

Use a 600 ms span, gaps over 6 ms and channel one through 3 ms after
mark four. Fit three-class regularized logistic regression on 27
[S04](../SOURCES.md#s04-may-recordings) files from 20 and 23 May 2018.
Their 758 rows gave 4,421 marks and 2,064 candidate windows. Two windows
had zero-valued features that prevented normalization. Both were Other.
Training comprised 1,723 Other, 234 ABAB and 105 ABBA.

Test on all 33 [S62R](../SOURCES.md#s62r-remote-codas) Remote files
from 2022–23. Both collections come from Project CETI and DSWP with
annotations from the University of Haifa team, shared by Gubnitsky
et al. Earlier work used these recordings. No Remote window entered
fitting or scaling. Removing 78 duplicate worksheet rows left 1,106
rows and 5,820 marks. All 2,564 candidate windows were measurable.
No full channel or set of four cuts repeated exactly. Deduplication
uses complete annotations retrospectively. Real-time operation without
marked click times remains untested.

## Exact assignments

T uses three log gaps. L adds six pairwise log level differences.
S adds six normalized pulse similarities. E substitutes similarities
measured 30 ms earlier. Emit only a pairing with probability ≥0.80.
An incorrect partition costs both a false proposal and a missed pair.
F1 is twice the number correct divided by proposals plus true pairs.
Distinct rows are counted once per file across all emitted or all
correctly assigned windows.

| Model | Proposed | Correct | Wrong split | Other | Abstain | Rows proposed / correct | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| T |6|0|4|2|2558|6 / 0|0%|0%|0.000|
| TL |173|156|0|17|2391|127 / 118|90.17%|26.35%|0.408|
| TLS |336|305|0|31|2228|256 / 232|90.77%|51.52%|0.657|
| TLE |173|156|0|17|2391|129 / 120|90.17%|26.35%|0.408|

TLS covered 13.10% of all windows, including 243/499 ABAB and 62/93
ABBA successes. It never interchanged the two eligible patterns.
The other ten false starts involved two rows in a different pattern
(four) or three rows (six). A false proposal ends at sorted mark 64
in CETI23-037 after deduplication. No test positives were lost before
scoring, so end-to-end recall equals the table values. T's sparse
output makes its zero score specific to this operating point.

## Dependence and checks

TLS emitted in 11 of 14 recording groups. These groups approximate
encounters. The group beginning CETI23-203 supplied 210 proposals
and 191 correct, far more than any other. Removing it left F1 0.552
versus 0.390 for TL and 0.372 for TLE. Across all single-group
deletions TLS ranged 0.552–0.687, TL 0.382–0.423, TLE 0.372–0.423,
and T stayed zero. All frozen coverage and accuracy gates held.
Overlapping windows are dependent and these ranges describe sensitivity.

| Check | Windows | True pairs | TLS correct / proposed | TLS F1 | TL F1 | TLE F1 |
|---|---:|---:|---:|---:|---:|---:|
| Greedy disjoint windows |962|168|88 / 98|0.662|0.413|0.413|
| Remove cross-file gap matches within 2 ms |2122|493|277 / 300|0.699|0.390|0.396|
| Exclude shared timestamps and refit |2546|591|305 / 336|0.658|0.408|0.408|

The retrospective shared-time check removed 18 test windows after
flagging 63 timestamps shared across distinct Remote rows. No S04
timestamps were shared. Neither this check nor time-shifted shapes
can rule out annotation conventions, echoes or common recording paths.
Before using these starts for a dialogue test, check them on new
recordings with independently localized sources and measure errors
through the subsequent tracking steps.

## Replay

Run from the repository root with S04 and Remote under the input
directory. The script checks XLS and audio hashes from inputs.sha256,
may-audio.sha256 and paired-opening.sha256 and prints group omissions,
confusion tables and sensitivity counts. A separate BFGS fit to the
same extracted features reproduced 305/336. Tested with Python 3.11.6,
NumPy 2.3.5, SciPy 1.17.1, SoundFile 0.13.1 and xlrd 2.0.2.

```sh
python3 -IB experiments/id_bootstrap.py ../inputs
```
