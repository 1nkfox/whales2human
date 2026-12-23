set -eu
"${PYTHON:-python3}" -IB experiments/id_pcmleak.py ../inputs \
  ../research-id-pcmchallenge/experiments/id-pcmchallenge-runs.csv \
  ../research-id-runoff/experiments/id-runoffmask-decisions.csv
