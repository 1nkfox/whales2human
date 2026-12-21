# Replay the two-receiver study

[Interpretation](../../theories/current/receiver-overlap.md) · [Plan by stage](plan.md)
· T02 · @yes-i-like-pina-coladas with Codex

Use an external working directory with at least 12 GB free. Run from
the repository root with Python 3.12, FFmpeg and curl on the path.
We tested versions 3.12.14, NumPy 2.3.5, SciPy 1.17.0, xlrd 2.0.1
and h5py 3.15.1. h5py is needed only for downloading buoy samples.
There are no hand-selected or moved peaks.

```sh
D=$(mktemp -d)
I="$D/inputs"
O="$D/results"
mkdir -p "$I/S04" "$I/S19A" "$I/receiver" "$I/buoys" "$O"
python3 -m venv "$D/env"
. "$D/env/bin/activate"
python3 -m pip install numpy==2.3.5 scipy==1.17.0 xlrd==2.0.1 h5py==3.15.1
echo "$D"
```

## Acquire original material

1. **Dominica.** Use the [S19A](../../SOURCES.md#s19a-retagged-deployment)
   retagged table from Assayag, Gero, Paradise and Diamant (2026) and
   Zer0dot's [S207R index](../../SOURCES.md#s207r-artifact-audit) (2026).
   The filename sw103a.csv is a local convention for the entire table.
   The 36 previous pilot line numbers in pairs.py identify candidate
   calls in this version. We only check whether they have a second view.

```sh
curl -fLsS 'https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv' -o "$I/S19A/sw103a.csv"
curl -fLsS 'https://raw.githubusercontent.com/Zer0dot/sperm-whale-coda-labels/f5f7a5ba19589efa341e7a33c80b3a32bff3042c/out/join.csv' -o "$I/join.csv"
```

2. **May tags.** From Gubnitsky, Mevorach, Gero, Gruber and Diamant
   (2025), [S04](../../SOURCES.md#s04-may-recordings), put all 21
   [sw140 worksheets](https://drive.google.com/drive/folders/18QCPA8cVxPD4j2qKmZoVAfSkJGHuSi5K)
   and the four [FLAC recordings](https://drive.google.com/drive/folders/1Q6jTnLI9OhtLmjRDMKodFG4sNUi2bCUE)
   in `$I/S04`. Keep original names, e.g. sw140a_Coda_15.xls. Use
   a2, a3, a15, a16 and b7, b8, b11–14, b19, b21, b25–28, b30, b31,
   b33, b36, b38 for sheets. The FLACs are a15, a16, b19 and b21.
   [Launch](../inputs.sha256) and [additional](../sensor-shape.sha256)
   checksums are verified on read. No separate grant was identified
   for the workbook, tag audio, retagged table or inferred index.
   Obtain originals from the source teams.

3. **April array.** Download [Jacobs et al. (2024), S06 v2](../../SOURCES.md#s06-depth-and-posture)
   and extract the 30 [deployment 1 WAVs](../vertical.sha256) to
   `$I/receiver`. The scripts verify the hashes before analysis.
   The files are contiguous parts of one recording. CC BY 4.0.

```sh
curl -fLsS --retry 3 'https://data.mendeley.com/public-api/zip/msvscjgtfp/download/2' -o "$D/jacobs.zip"
unzip -j "$D/jacobs.zip" '*/mergedwav_master_1610883135_deployment1_file*.wav' -d "$I/receiver"
```

4. **Northern Norway.** Use the [S09](../../SOURCES.md#s09-whalesonic)
   two-buoy minute samples from Rychen et al. (2026), CC BY 4.0.
   The existing [archive reader](../array_download.py) builds the same
   32 four-channel arrays named by the [manifest](../array-pace.sha256).
   The program checks every sample digest.

```sh
python3 -I experiments/array_download.py "$I/buoys"
python3 -I experiments/array_download.py "$I/buoys" --transfer
```

## Run and check

```sh
sh experiments/receiver-overlap/replay.sh "$I" "$O"
cat "$O/pairs.txt" "$O/recount.txt" "$O/mix.txt"
tail -21 "$O/array.txt"
cat "$O/stress.txt" "$O/buoys.txt" "$O/transfer.txt"
```

To replay one archive group, run its scripts individually in the order
below using `python3 -I experiments/receiver-overlap/NAME.py "$I" "$O"`.
Create the output directory first. Read the resulting text on stdout.

- **pairs, mix, recount.** Expect 306 S19A links and 19 May links, no
  natural position in either archive. Each links CSV uses source rows
  counted from one including header. The nearer side of an isolated
  pair is still isolated. The May audit uses 83 targets across 17 calls.
  In placements.csv ch=0 is A, ch=1 is B, and times or lags are samples
  at 60 kHz. The alternate-donor rows leave half, double and related
  sensitivity columns blank. Use only populated half rows for primary
  counts. Expect 464/2,656 newly long, 353 gap hits, +0.154097 per coda
  on average. Recount uses a different decoder output format, filter
  representation, taper implementation and FFT.
- **array, challenge.** Expect 213 initial timing pairs, 19 after screens
  in ten files. Six versus one crossings. In array-events.csv first and
  second are zero-based triple indices within file. Each first3 through
  second5 value is a zero-based sample at 72 kHz. Multiply by four for
  the original recording. Sensor numbers are one-based. Durations and
  delays are in samples at 72 kHz except native columns in stress.csv
  at 288 kHz. Stress checks both time decoys, geometry, nonunique
  arrivals and the peak-removal test. No secure localization follows.
- **buoys, transfer_check.** Expect 1,410 links and four qualifying
  pairs in buoy-cases.csv under primary. The two-support sensitivity
  overlaps them. A side of zero means the alphabetically first buoy
  (A/B on December 1, B/D otherwise). Start is seconds from the HDF5
  origin. Within-minute times and delay picks are samples at 100 kHz.
  Expect no >7 ms pick on the close side and one on the far side.

The code uses assertions for input and comparison checks. Keep Python
optimization off. Raw recordings, tables, worksheets and waveform
excerpts are excluded from the contribution.
