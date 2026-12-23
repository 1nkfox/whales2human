"""Independent profile-level recount for the surface latency coverage audit."""
import argparse
import csv
import hashlib
from pathlib import Path
import unicodedata

import numpy as np
from scipy.io import loadmat
from scipy.ndimage import median_filter


def canon_date(s):
    s = unicodedata.normalize("NFKC", s).strip().casefold()
    month = {"מרץ": "03", "מאי": "05"}.get(s.split("-")[1], s.split("-")[1])
    day, _, year = s.split("-")
    return f"{year}-{int(month):02d}-{int(day):02d}"


def starts(a, threshold, op):
    b = np.isfinite(a) & (a <= threshold if op == "le" else a > threshold)
    padded = np.concatenate(([False], b, [False]))
    edges = np.diff(padded.astype(np.int8))
    begin = np.flatnonzero(edges == 1)
    end = np.flatnonzero(edges == -1)
    return begin[end - begin >= 50]


def run():
    ap = argparse.ArgumentParser()
    ap.add_argument("--retag", required=True, type=Path)
    ap.add_argument("--tags", required=True, type=Path)
    args = ap.parse_args()
    if hashlib.sha256(args.retag.read_bytes()).hexdigest() != "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856":
        raise ValueError("S19A retag CSV checksum mismatch")
    rows = list(csv.DictReader(open(args.retag, encoding="utf-8-sig", newline="")))
    manifest = {}
    for line in Path("experiments/surface-event-latency-inputs.sha256").read_text().splitlines():
        sha, rel = line.split()
        manifest[Path(rel).name] = sha
    out = {"full": 0, "edge": 0, "short": 0, "long_tail": 0}
    for name, sha in manifest.items():
        tag = "sw" + name[5:9]
        year = "20" + name[2:4]
        subset = [r for r in rows if r["Tag"].strip() == tag and canon_date(r["Date"]).startswith(year)]
        if not subset:
            continue
        path = args.tags / name
        if hashlib.sha256(path.read_bytes()).hexdigest() != sha:
            raise ValueError(f"hash mismatch {name}")
        m = loadmat(path, squeeze_me=True, variable_names=["p", "fs"])
        if float(m["fs"]) != 10:
            raise ValueError(f"wrong fs {name}")
        p = np.asarray(m["p"], dtype=float)
        p[0] = p[1]
        z = np.roll(median_filter(p, size=5, mode="nearest"), 2)
        z[:4] = np.nan
        deep = starts(z, 100, "gt")
        shallow = starts(z, 10, "le")
        for s in shallow:
            if not np.any(deep + 49 < s):
                continue
            later_deep = deep[deep >= s + 50]
            returned = later_deep.size and np.any(shallow >= later_deep[0] + 50)
            tail = len(z) / 10 - s / 10
            if returned:
                out["full"] += 1
            elif tail < 120:
                out["short"] += 1
            elif tail <= 900:
                out["edge"] += 1
            else:
                out["long_tail"] += 1
    print("Independent counts: " + ", ".join(f"{k}={v}" for k, v in out.items()))


if __name__ == "__main__":
    run()
