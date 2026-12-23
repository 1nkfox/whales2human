# Replay the click bandwidth test

[T-2107](https://github.com/DenisSergeevitch/whales2human/pull/2107) ·
[Frozen plan](plan.md) · [Input versions and clarification](implementation.md)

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
