"""Count coda bout onsets in the S05 birth annotations (T-64 feasibility only).

An onset is an annotated coda that starts at least 10 s after the previous
annotated coda in the same recording, with TfS >= 10 so the quiet 10 s lie
inside the recording. This is the frozen rule in birth-listeners-plan.md.
It reads only Recording and TfS and prints counts, never coda rows.

    python3 -I experiments/birth_onsets.py "$D/S05/Haifa_annotations.csv"
"""
import collections
import csv
import hashlib
import sys

SHA256 = "a5be2fc8c5f35efd3b5f815de7c9fcd4791e1e1e1e7eda8c116e399372f1e5b7"
GAP_S = 10.0
VIDEO_OVERLAP = {f"CETI23-{n}" for n in range(277, 284)}  # approximate, see plan


def main(path):
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    if digest != SHA256:
        sys.exit(f"unexpected SHA-256 {digest}")
    starts = collections.defaultdict(list)
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            starts[row["Recording"]].append(float(row["TfS"]))
    total = overlap = codas = 0
    print("recording  codas  onsets")
    for rec in sorted(starts):
        t = sorted(starts[rec])
        n = sum(1 for i, x in enumerate(t)
                if x >= GAP_S and (i == 0 or x - t[i - 1] >= GAP_S))
        print(f"{rec}  {len(t):5d}  {n:6d}")
        codas += len(t)
        total += n
        overlap += n if rec in VIDEO_OVERLAP else 0
    print(f"{codas} codas in {len(starts)} recordings; {total} onsets; "
          f"{overlap} in CETI23-277..283")


if __name__ == "__main__":
    main(sys.argv[1])
