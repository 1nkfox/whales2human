set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
"${PYTHON:-python3}" -IB experiments/id_markinfluence.py ../inputs ../research-id-runoff/experiments \
  ../research-id-markambiguity/experiments/id-markambiguity-sets.csv \
  ../research-id-markfit/experiments/id-markfit-decisions.csv
