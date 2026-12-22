# T02 · Conditional first-gap change

[Report in Russian](../../theories/failed/gap-size.md) · [Frozen plan](plan.md)
· [S01 credit and terms](../../SOURCES.md#s01-dominica-dialogues).
From the repository root, Python 3.10+ standard library, curl, GNU coreutils.
Use a fresh private directory for each arithmetic replay. No manual labels.

```sh
set -eu
D=$(mktemp -d)
curl --max-time 25 -fsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o "$D/S01.csv"
echo "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2  $D/S01.csv" | sha256sum -c -
timeout 15 python3 -I experiments/gap-size/score.py "$D/S01.csv"
timeout 15 python3 -I experiments/gap-size/score.py "$D/S01.csv" --details > "$D/cases.csv"
timeout 15 python3 -I experiments/gap-size/check.py "$D/S01.csv" "$D/cases.csv"
```

Expected 149 distinct targets, equal-date MAE H C F R in milliseconds
40.455672 42.750203 42.530195 42.804883, retire. Details list source
line numbers, observed Y, predictions and absolute errors. Independent
integer-nanosecond reconstruction from adjacent starts checks every
line and forecast (86 worse, 63 better vs H). Same data, same author,
no biological replication. No repository analysis or notebook dependencies.
