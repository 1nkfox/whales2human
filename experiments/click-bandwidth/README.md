# Replay the click bandwidth test

[T-2107](https://github.com/DenisSergeevitch/whales2human/pull/2107) ·
[Frozen plan](plan.md) · [Input versions and clarification](implementation.md) ·
[Synchronized Norway test](#two-synchronized-hydrophones)

## California and Svalbard

Run from the repository root in Bash or Zsh with curl, Python 3.12 and about 2.3 GB
of temporary space. If the input files are already available, set
`d` to their directory and skip the download commands. The scorer
checks the full length and MD5 of each NOAA file and the SHA-256 of
the original Arctic ZIP before decoding. No manual peak picks.

```sh
d=$(mktemp -d)
python3.12 -m venv "$d/env"
"$d/env/bin/pip" install numpy==2.5.5 scipy==1.18.1 soundfile==0.14.0
while IFS="$(printf '\t')" read -r date site key remaining; do
  case "$key" in
    dclde/*) curl -fLSs --retry 2 "https://storage.googleapis.com/noaa-passive-bioacoustic/$key" -o "$d/${key##*/}" || break ;;
  esac
done < <(cat experiments/click-bandwidth/inputs.tsv experiments/click-bandwidth/extension.tsv)
curl -fLSs --retry 2 https://pmc-oa-opendata.s3.amazonaws.com/PMC10924940.1/41598_2024_56287_MOESM1_ESM.zip -o "$d/arctic.zip"
"$d/env/bin/python" -I experiments/click-bandwidth/score.py --planted
"$d/env/bin/python" -I experiments/click-bandwidth/score.py "$d" --arrivals "$d/fft-arrivals.csv" > "$d/results.csv"
"$d/env/bin/python" -I experiments/click-bandwidth/score.py "$d" --direct --arrivals "$d/direct-arrivals.csv" > "$d/recount.csv"
diff -u experiments/click-bandwidth/results.csv "$d/results.csv"
diff -u "$d/results.csv" "$d/recount.csv"
diff -u "$d/fft-arrivals.csv" "$d/direct-arrivals.csv"
"$d/env/bin/python" -I experiments/click-bandwidth/score.py "$d" --extension --arrivals "$d/extension-fft.csv" > "$d/extension.csv"
"$d/env/bin/python" -I experiments/click-bandwidth/score.py "$d" --extension --direct --arrivals "$d/extension-direct.csv" > "$d/extension-recount.csv"
diff -u experiments/click-bandwidth/extension-results.csv "$d/extension.csv"
diff -u "$d/extension.csv" "$d/extension-recount.csv"
diff -u "$d/extension-fft.csv" "$d/extension-direct.csv"
```

Expect the synthetic 4 ms recovery message and all six diffs empty.
The recount replaces FFT autocorrelation with direct products at each
trial lag. It shares the decoder, filtering, candidate selection and
decision rule. A successful recount verifies arithmetic for these inputs.

[Initial results](results.csv) and [extension results](extension-results.csv) show full 250 ms blocks, exclusions in screen order,
retained opportunities, hits, and missing reduced-band estimates.
Incomplete last blocks are discarded for all settings. A first-miss
locator is `center/reference/estimate` in native samples, measured from the
first sample in the file. Divide by `rate_hz` to get seconds. An absent
estimate is written as `absent`; the first-miss field is blank if all
opportunities hit or if the file lacks opportunities. `--arrivals` exports
all retained locators locally.

## Two synchronized hydrophones

[Plan and UTC intervals](pair-plan.md) · [Failed prediction](../../theories/failed/click-bandwidth-pair.md) ·
[S09 credit and terms](../../SOURCES.md#s09-whalesonic)

Run separately from the repository root with curl, Python 3.12 and
about 2.5 GB free. Use a working directory outside the repository.
The downloader uses the [existing HTTP range reader](../lead_download.py)
to read HDF5 timing, sensor metadata and the relevant pressure chunks.
It checks each new or cached 600 s extract against [pair.sha256](pair.sha256)
(60 million little-endian float32 samples in Pa per channel).
Rerun the download command to resume with any completed files.

```sh
d=$(mktemp -d)
python3.12 -m venv "$d/env"
"$d/env/bin/pip" install numpy==2.5.5 scipy==1.18.1 soundfile==0.14.0 h5py==3.16.0
p=experiments/click-bandwidth
"$d/env/bin/python" -I "$p/pair.py" planted
"$d/env/bin/python" -I "$p/pair_inputs.py" "$d/data"
"$d/env/bin/python" -I "$p/pair.py" lock "$d/data" "$d/fft"
"$d/env/bin/python" -I "$p/pair.py" lock "$d/data" "$d/direct" --direct
diff -u "$p/references.csv" "$d/fft/references.csv"
diff -u "$p/screens.csv" "$d/fft/screens.csv"
diff -u "$d/fft/references.csv" "$d/direct/references.csv"
diff -u "$d/fft/screens.csv" "$d/direct/screens.csv"
"$d/env/bin/python" -I "$p/pair.py" score "$d/data" "$d/fft"
"$d/env/bin/python" -I "$p/pair.py" score "$d/data" "$d/direct" --direct
diff -u "$p/paired-results.csv" "$d/fft/paired-results.csv"
diff -u "$d/fft/paired-results.csv" "$d/direct/paired-results.csv"
diff -u "$d/fft/bands.csv" "$d/direct/bands.csv"
```

Expect a synthetic pair at −17 samples with 4 ms lag and rejection of
the shifted pair. Both runs should report `Gain +5.6438 pp, recovery
target on 0/4 dates`, four date omissions and `Target failed`. All
seven diffs should be empty. The direct calculation changes only the
autocorrelation arithmetic. It reproduced all matches and scores.

- [references.csv](references.csv) gives each Top sample from the file
  start, the signed offset to A, full-band lags on Top and A, and the
  signed location of the second Top pulse relative to the first selected
  peak. Times are in samples at 100 kHz. The final field identifies the
  first failed early-path screen or `early` if all passed. The
  [visual inspection](pair-plan.md#full-band-observations-before-scoring--23-december)
  is optional for replay and changes no decision.
- [screens.csv](screens.csv) accounts for each block through `matched`.
  The last four columns give shifted matches, full-band agreements,
  missing full-band A estimates and candidates for a common early path.
  Scoring requires byte-for-byte reproduction of both locked tables.
- The local `bands.csv` lists each pair's Top lag, two A estimates and
  their hit indicators. Blank lags count as misses. Group by UTC date,
  count each indicator and their product to check the two totals and
  `both` in [paired-results.csv](paired-results.csv). Subtract `both`
  from each hit count for the two kinds of unshared hits. The last six
  columns give subset sizes and hits in each band.
