"""Stream some files again and compare every value with files.csv. Without arguments: three files of each hydrophone (0.23 GB, about a minute).

check.py [--files N]   N more, drawn at random. check.py --all OUT.csv   everything, about 86 GB. Sound is not stored."""

import argparse
import csv
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pair import slot
from table import load

FIRST = {("2024-04-08", "04:15"), ("2024-06-16", "10:05"), ("2023-10-19", "07:50")}  # knocking, several whales, faint noise
KEYS = {
    "alone": "train_105",
    "knocking": "knocking",
    "whale": "whale",
    "minutes": "minutes",
    "whale_minutes": "whale_minutes",
    "two_plus": "two_plus",
    "most": "most",
}


def main():
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--files", type=int, default=0)
    a.add_argument("--all")
    a = a.parse_args()
    rows = [r for r in load("files.csv") if r["whale"]]
    some = [r for r in rows if (r["date"], r["time"]) in FIRST]
    some += random.sample(rows, a.files)
    out, bad = [], 0
    for r in rows if a.all else some:
        new = slot(r["date"], r["time"])
        if new is None:
            print(r["date"], r["time"], "is no longer served")
            bad += 1
            continue
        new = {KEYS[k]: str(v) for k, v in new.items()}
        same = all(r[k] == v for k, v in new.items())
        bad += not same
        out.append({"date": r["date"], "time": r["time"], **new})
        print(r["date"], r["time"], "same" if same else f"DIFFERENT: {new}", flush=True)
    if a.all:
        with open(a.all, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, out[0], lineterminator="\n")
            w.writeheader()
            w.writerows(out)
    print(bad, "differences in", len(rows if a.all else some), "files")
    return bad > 0


if __name__ == "__main__":
    sys.exit(main())
