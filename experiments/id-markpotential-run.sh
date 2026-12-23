set -eu
"${PYTHON:-python3}" -IB experiments/id_markpotential.py \
  ../research-id-markambiguity/experiments/id-markambiguity-clips.csv \
  ../research-id-markcoverage/experiments/id-markcoverage-rosters.csv
