"""Coverage-proxy audit of first listed coda after pressure-defined surfacing."""
import argparse
import csv
import hashlib
from pathlib import Path
import unicodedata

import numpy as np
from scipy.io import loadmat
from scipy.ndimage import median_filter


def read_rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def date_key(value):
    s = unicodedata.normalize("NFKC", value).strip().casefold()
    months = {"מרץ": "03", "מאי": "05"}
    parts = s.split("-")
    if len(parts) == 3:
        month = months.get(parts[1], parts[1])
        if len(month) == 1:
            month = "0" + month
        return f"{parts[2]}-{month}-{int(parts[0]):02d}"
    return s


def depth_series(path):
    d = loadmat(path, squeeze_me=True, variable_names=["p", "fs"])
    if float(d["fs"]) != 10:
        raise ValueError(f"{path.name}: fs is not 10 Hz")
    p = np.asarray(d["p"], dtype=float)
    if p.ndim != 1 or len(p) < 4 or not np.isfinite(p).all():
        raise ValueError(f"{path.name}: invalid pressure vector")
    p[0] = p[1]
    z = np.roll(median_filter(p, 5, mode="nearest"), 2)
    z[:4] = np.nan
    return z


def runs(x, pred, width=50):
    out = []
    streak = 0
    for i, value in enumerate(x):
        streak = streak + 1 if np.isfinite(value) and pred(value) else 0
        if streak == width:
            out.append(i - width + 1)
    return out


def events(z, shift):
    surf = runs(z, lambda x: x <= 10)
    deep = runs(z, lambda x: x > 100)
    # Only the first index of each distinct surface run is an event.
    surf = [i for k, i in enumerate(surf) if k == 0 or i > surf[k - 1] + 1]
    out = []
    for t in surf:
        if not any(d + 49 < t for d in deep):
            continue
        t0 = t / 10 + shift
        next_deep = next((d for d in deep if d >= t + 50), None)
        next_surface = None if next_deep is None else next((s for s in surf if s >= next_deep + 50), None)
        complete = next_surface is not None
        tail = len(z) / 10 - t / 10
        cls = "full" if complete else ("short" if tail < 120 else ("edge" if tail <= 900 else "long_tail"))
        out.append((t0, cls, tail))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--retag", required=True, type=Path)
    ap.add_argument("--tags", required=True, type=Path)
    ap.add_argument("--details", action="store_true")
    args = ap.parse_args()
    retag_sha = hashlib.sha256(args.retag.read_bytes()).hexdigest()
    if retag_sha != "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856":
        raise ValueError("S19A retag CSV checksum mismatch")
    expected = {line.split()[1].split("/")[-1]: line.split()[0] for line in Path("experiments/surface-event-latency-inputs.sha256").read_text().splitlines()}
    by_tag = {name[5:9]: name for name in expected}
    rows = read_rows(args.retag)
    grouped = {}
    for suffix, filename in by_tag.items():
        tag = "sw" + suffix
        year = "20" + filename[2:4]
        eligible = [r for r in rows if r["Tag"].strip() == tag and date_key(r["Date"]).startswith(year)]
        if eligible:
            grouped[(tag, filename)] = eligible
    print(f"MATCHED_TAG_YEAR_PROFILES {len(grouped)}")
    print(f"S06_SUFFIXES {sorted(by_tag)}")
    date_rows = {}
    for (tag, filename), tagrows in grouped.items():
        path = args.tags / filename
        if not path.exists():
            raise FileNotFoundError(path)
        got = hashlib.sha256(path.read_bytes()).hexdigest()
        if got != expected[path.name]:
            raise ValueError(f"checksum mismatch: {path.name}")
        z = depth_series(path)
        listings = sorted(float(r["TsTo"]) for r in tagrows if r.get("TsTo", "").strip())
        date_times = [(float(r["TsTo"]), date_key(r["Date"])) for r in tagrows if r.get("TsTo", "").strip()]
        for delta in (0.0, -11.23, 11.23):
            for t0, cls, tail in events(z, delta):
                lag = next((t - t0 for t in listings if 0 <= t - t0 <= 120), None)
                value = 120.0 if lag is None else lag
                day = min(date_times, key=lambda x: abs(x[0] - t0))[1] if date_times else "undated"
                if day != "undated":
                    date_rows.setdefault((delta, day), []).append((tag, cls, value, lag is not None, tail))
    for delta in (0.0, -11.23, 11.23):
        per_date = []
        totals = {k: 0 for k in ("full", "edge", "short", "long_tail")}
        print(f"CLOCK_SHIFT {delta:+.2f}s")
        for (d, day), cases in sorted(date_rows.items()):
            if d != delta:
                continue
            full = [x for x in cases if x[1] == "full"]
            edge = [x for x in cases if x[1] == "edge"]
            for k in totals:
                totals[k] += sum(x[1] == k for x in cases)
            print(f"DATE_COUNTS {day.encode('unicode_escape').decode()} " + " ".join(f"{k}={sum(x[1]==k for x in cases)}" for k in totals))
            if full and edge:
                fmean = sum(x[2] for x in full) / len(full)
                emean = sum(x[2] for x in edge) / len(edge)
                per_date.append(emean - fmean)
                print(f"DATE {day!r} full={len(full)} edge={len(edge)} full_mean={fmean:.3f} edge_mean={emean:.3f} delta={emean-fmean:+.3f}")
        print("TOTAL " + " ".join(f"{k}={v}" for k, v in totals.items()) + f" BOTH_CLASS_DATES {len(per_date)} EQUAL_DATE_DELTA {sum(per_date)/len(per_date) if per_date else 'NA'}")
    if args.details:
        print("No-list rows are capped at 120 s, not interpreted as silence. Results are reused observations.")


if __name__ == "__main__":
    main()
