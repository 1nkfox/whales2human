# Early arrivals and the cost of a missing train

[Study and verdict](../../theories/failed/early-arrival.md) · @astandrik with OpenAI Codex · 23 December 2026

**Offline replay.** Use a clean checkout with this directory and the original readers.
The reference base is `11415b77316a4847cb4148027d22f26735fd34e3`. The first local
plan was committed at `f43c1bcdc`. This is exploratory reuse of previously analysed
encounters. There is no new reservation. Data stay outside Git.

## Inputs

Arrange the 301 files below under a single external directory D. See the source entries
for attribution, overlap and terms. DSWP collected the field data. Do not redistribute
the source recordings, reconstructed pulse tables, or blind-review files. No field playback.

| Path in D | Count | Source and selection |
|---|---:|---|
| `S01/DominicaCodas.csv` | 1 | [S01, Sharma et al.](../../SOURCES.md#s01-dominica-dialogues), [pinned CSV](https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/DominicaCodas.csv) |
| `S19A/dswp-2014-2016-retagged-maor-2025.csv` | 1 | [S19A, Assayag et al.](../../SOURCES.md#s19a-retagged-deployment), [pinned CSV](https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv). Both tables use [these hashes](../wearer-join.sha256). |
| `S06/*.mat` | 19 | [S06, Jacobs et al. v2](../../SOURCES.md#s06-depth-and-posture), [catalogue](https://doi.org/10.17632/msvscjgtfp.2). Use [sensor names](../translator/sensors.sha256) excluding 078c, 091a and 133a. |
| `S04/*.xls` | 30 | [S04, Gubnitsky et al.](../../SOURCES.md#s04-may-recordings), [Drive IDs](../join-may-files.txt), [pins](../join-opening-match.sha256), first sheets only. |
| `S04/*.flac` | 29 | Same [audio folder](https://drive.google.com/drive/folders/1Q6jTnLI9OhtLmjRDMKodFG4sNUi2bCUE), [27 ordinary files](../may-audio.sha256), [links](../voice-id/may.tsv), plus sw140b_Coda_19 and _21 for the second view, [pins](../third-pulse-views.sha256). The extra audio for _26 is unused. |
| `S07/*.wav` | 219 | [S07, Paradise et al.](../../SOURCES.md#s07-wham-clips), [release](https://huggingface.co/datasets/orrp/DSWP/tree/a2e5d6dd02fc60343e1288c33314e14e8b7aa5be), 1204–1422, including unmapped 1390. [Pins](../stereo-caller-label.sha256). |
| `deployments.csv` | 1 | Copy [the wear estimates](../behaviour-labels/deployments.csv) from this revision. |
| `faults.csv` | 1 | [T-1927](https://github.com/DenisSergeevitch/whales2human/pull/1927), @sergey-nechaev, use [the pinned file](https://raw.githubusercontent.com/sergey-nechaev/whales2human/00810642d5bcdf85d277e093ab5491ce17a52649/experiments/pressure-faults/faults.csv). |

`replay.inputs` checks every digest before processing and again at exit. It intentionally
rejects changes to a file even where our three columns are identical. Total input
1,156,993,720 bytes. A recording labelled by two teams remains one recording.

## Run from the repository root

Reference platform macOS arm64, Python 3.12.14, FFmpeg 9.0.1, Lean 4.33.1 with
`leanchecker` in the same bin directory. Set D and LEAN_BIN to the absolute
input and Lean bin paths. Use two separate environments to preserve #1647's
NumPy and SciPy versions. Use a fresh external directory for the result.

```sh
RUN="$(mktemp -d)"
python3.12 -m venv "$RUN/primary"
python3.12 -m venv "$RUN/audit"
"$RUN/primary/bin/python" -m pip install --only-binary=:all: numpy==2.4.6 scipy==1.15.3
"$RUN/audit/bin/python" -m pip install --only-binary=:all: numpy==2.3.5 scipy==1.16.3 xlrd==2.0.2 soundfile==0.13.1
"$RUN/primary/bin/python" -IB experiments/early-arrival/replay.py \
  "$D" "$RUN/evidence" --audit-python "$RUN/audit/bin/python" --lean-bin "$LEAN_BIN"
```

After installation the replay works offline. Do not use Python optimization flags.
The full pass prints `PASS 301 files 28 steps 523 checks`. Omitting the optional
`--lean-bin` skips the formal check. It does not verify any proofs. Source readers
write temporary candidate labels and times only to an OS temporary directory.
After a failed attempt use a new output path. No script edits the checkout or data.
[Expected fields](expected.json) pin counts and selected contrasts. The absolute
tolerance on scalar floats is 10⁻⁷, with tighter or one-sided assertions in the
individual checks. Some decoder and optimization details can vary by platform.
Counts and the sign in the four/five certificate must agree. Do not bypass a failed check.

## How to audit the result

| Question | Plan and implementation | Output files |
|---|---|---|
| What can a completed prefix explain? | [Initial plan](plan.md), [sets](cohorts.py), [score](evaluate.py), [geometry](geometry.py). LP versus greedy sections. | `frontier.json` |
| Wrong clock or shared activity? | [Challenges](challenges.md), [separate](stress.py) and [joint](joint.py) error bounds, [pressure](pressure.py), [independent readers](independent.py). | `stress.json`, `joint.json`, `pressure.json`, `independent.json` |
| Did the later click arrive in time? | [Peak check](acoustics.py), [exact shared PCM](wavecheck.py), [alternative estimator](views.py). | `acoustics.json`, `wavecheck.json`, `views.json` |
| Is there a train on the other recorder? | [Plan](train-plan.md), [suffix alignment](other_mic.py), [shifts](dense.py), [search](trains.py), [order](permutation.py), [earlier search](overlap.py). | `other-mic.json`, `dense.json`, `trains.json`, `permutation.json`, `overlap1647.json` |
| Does an early mark forecast a start? | [Clock plan](forward-plan.md), [clock](clock.py), [calibration](calibration.py). | `clock.json`, `calibration.json` |
| What if the sheets missed calls? | [Omission plan](omission-plan.md), [recovery](pool.py), [role assignments](omissions.py), [continuous bounds](continuous.py), [speaker checks](roles.py), [triage](triage.py). | `omissions.json`, `continuous.json`, `roles.json` |
| What could unknown omissions do? | [Coverage](budget.py), [tighter weights](sharp.py), [independent rational check](certificate.py). | `budget.json`, `sharp.json`, `certificate.json` |
| What was verified? | [18 synthetic tests](test_controls.py), [21 algebraic lemmas](Arrival.lean), [signatures](CheckArrival.lean), [runner](replay.py). | `controls.txt`, `kernel.txt`, `axioms.txt`, `receipt.json` |

## Optional blind annotation, separate from scoring

```sh
for REC in sw140b_Coda_19 sw143a_Coda_2
do
  "$RUN/primary/bin/python" -IB experiments/early-arrival/blind.py \
    "$D" "$RUN/blind-$REC" --recording "$REC"
done
```

The coordinator keeps the key. Each reviewer gets only their own folder, without
this report, other reviews or hints about where to listen. Blank sheets are not
annotations. The two independent random orders have 29 and 26 clips respectively
per person, with two seconds of contextual padding per side. The central intervals
tile each source recording once. The builder verifies the sample values and order.
The task is to find trains in the full recording. Sender attribution would still
need independent acoustic or spatial evidence.
