"""Usage: python3 -s -E experiments/adeon_codas.py WORK_DIR [--frame | --scan SPLIT | --test] [--procs N]

Codas with a direction in ADEON's four-channel bottom recordings (SADEON, 16 kHz). Plan: adeon-codas-plan.md.

--frame picks the hours from the public presence worksheets (SADEONP), splits the weeks and writes hours.csv and
files.csv. --scan streams the files of one split, checks their MD5 and keeps clicks and short clips, never the audio.
Clicks and directions: adeon-onsets/acoustic.py (T-1152). Kinds of runs: array_codas.py (T-1090).
Needs numpy, scipy and soundfile.
"""

import argparse
import base64
import csv
import hashlib
import io
import json
import sys
import time
import urllib.parse
import urllib.request
import zipfile
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import soundfile as sf

sys.path[:0] = [str(Path(__file__).parent), str(Path(__file__).parent / "adeon-onsets")]
import acoustic  # noqa: E402
import array_codas  # noqa: E402
from inventory import API, BUCKET, FIG, IDS, root  # noqa: E402

SHEETS = "468ddafe40ceea8dbdb20c94afcf1bf998b71e360183671fa82860efe82f6e59"
# Deployments whose array geometry passed a published calibration (T-1060, T-1152); those in AUTO also give the hours
# in which only the archive's own detector reported sperm whales, because its stated precision there is 0.63 or more.
USABLE = {("BLE", 3), ("BLE", 4), ("SAV", 3), ("SAV", 4), ("CHB", 3), ("HAT", 3), ("JAX", 4), ("VAC", 3), ("WIL", 4)}
AUTO = {("BLE", 3), ("BLE", 4), ("JAX", 4), ("VAC", 3)}
SEED, DEV = 20261222, 1 / 3  # share of the ISO weeks used for development, all recorders together
FS = acoustic.FS
ARM, RMS, CC = (4.6, 5.9), 0.2, 0.45  # samples, samples, correlation: a plane wave across the four channels
SAME = 8.0  # degrees between clicks of one run
MERGE = 0.025  # s; later clicks this close from one direction are repeats
ECHO = (0.012, 4.0, 0.004)  # s: shortest and longest delay of a copy, and how constant it must be
EDGE = 5.0  # s without clicks at the start of each file, as in acoustic.detect


def get(url, tries=5):
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as f:
                return f.read()
        except OSError:
            if k == tries - 1:
                raise
            time.sleep(2**k)


# ---------------------------------------------------------------- which hours


def positive():
    """{(site, deployment, hour): 'validated', 'next to validated' or 'detector'} from the worksheets."""
    blob = get(FIG)
    if hashlib.sha256(blob).hexdigest() != SHEETS:
        raise SystemExit("the presence worksheets have changed")
    z, out = zipfile.ZipFile(io.BytesIO(blob)), {}
    for name in sorted(z.namelist()):
        key = (Path(name).stem.split("_")[-1], int(c) if (c := Path(name).name[5:6]).isdigit() else 0)
        if not name.endswith(".csv") or key not in USABLE:
            continue
        for r in csv.DictReader(io.StringIO(z.read(name).decode("latin1"))):
            hour = datetime.strptime(r["Time(UTC)"], "%Y-%m-%d %H:%M")
            auto = next(v for k, v in r.items() if k and k.startswith("AutomatedSpermWhale"))
            if r["ValidatedSpermWhale"] == "1":
                out[(*key, hour)] = "validated"
                for side in (-1, 1):
                    out.setdefault((*key, hour + timedelta(hours=side)), "next to validated")
            elif auto not in ("", "0") and key in AUTO:
                if out.get((*key, hour)) != "validated":
                    out[(*key, hour)] = "detector"
    return out


def listing(key):
    """[(start, name, size, MD5)] of every four-channel file of a deployment."""
    prefix, token, out = f"{root(*key)}audio/AMAR{IDS[key[0]][key[1] - 3]}.", "", []
    while token is not None:
        q = {"prefix": prefix, "fields": "items(name,size,md5Hash),nextPageToken", "pageToken": token}
        page = json.loads(get(API + urllib.parse.urlencode(q)))
        for x in page.get("items", []):
            if x["name"].endswith(".flac"):
                start = datetime.strptime(x["name"].split(".")[-2], "%Y%m%dT%H%M%SZ")
                out.append((start, x["name"], int(x["size"]), x["md5Hash"]))
        token = page.get("nextPageToken")
    return sorted(out)


def week(day):
    return "{}-W{:02d}".format(*day.isocalendar()[:2])


def frame(work):
    """The split is drawn over all weeks of the archive, then hours and files follow from the worksheets."""
    hours = positive()
    first, last = min(h for *_, h in hours).date(), max(h for *_, h in hours).date()
    days = [first + timedelta(d) for d in range((last - first).days + 1)]
    weeks = sorted({week(d) for d in days})
    chosen = np.random.default_rng(SEED).permutation(len(weeks))[: round(DEV * len(weeks))]
    dev = {weeks[i] for i in chosen}

    def split(day):
        if week(day) in dev:
            return "dev"
        near = any(week(day + timedelta(s)) in dev for s in (-1, 1))
        return "buffer" if near else "held"

    files = []
    with (work / "hours.csv").open("w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["site", "dep", "hour", "why", "split", "files"])
        for key in sorted(USABLE):
            have = listing(key)
            starts = np.array([x[0] for x in have], "datetime64[s]")
            for (*k, hour), why in sorted(hours.items(), key=lambda q: q[0]):
                if tuple(k) != key:
                    continue
                lo, hi = np.searchsorted(
                    starts, np.array([hour - timedelta(minutes=1), hour + timedelta(minutes=59)], "datetime64[s]")
                )
                part = split(hour.date())
                out.writerow([*key, f"{hour:%Y-%m-%dT%H:%M}", why, part, hi - lo])
                files += [[*key, f"{hour:%Y-%m-%dT%H:%M}", part, *x[1:]] for x in have[lo:hi]]
    with (work / "files.csv").open("w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["site", "dep", "hour", "split", "path", "size", "md5"])
        out.writerows(files)
    total = defaultdict(lambda: [0, 0])
    for site, dep, _, part, _, size, _ in files:
        for k in ((part, site, dep), (part, "all", "")):
            total[k][0] += 1
            total[k][1] += size
    print(f"weeks {len(weeks)}, development {len(dev)}: {' '.join(sorted(dev))}")
    for k, (n, size) in sorted(total.items(), key=str):
        print(*k, n, "files", round(size / 1e9, 1), "GB")


# ---------------------------------------------------------------- clicks, runs, codas


def clicks(x):
    """Rows of time (s), level (dB over the noise), middle over high band (dB), low over middle (dB), direction."""
    d = acoustic.detect(x)
    d = d[(d[:, 4] > ARM[0]) & (d[:, 4] < ARM[1]) & (d[:, 5] <= RMS) & (d[:, 6] >= CC)]
    u = d[:, 1:4] / d[:, 4:5]
    rows = np.column_stack([d[:, 0] / FS, 20 * np.log10(d[:, 7]), d[:, 8], d[:, 9], u])
    keep, kept = [], []
    for i, r in enumerate(rows):  # later pulses and near reflections of a click come from its direction at once
        kept = [j for j in kept if r[0] - rows[j, 0] < MERGE]
        if not any(angle(r[4:], rows[j, 4:]) <= SAME for j in kept):
            keep.append(i)
            kept.append(i)
    return rows[keep]


def angle(a, b):
    return np.degrees(np.arccos(np.clip(np.sum(np.asarray(a) * b, axis=-1), -1, 1)))


def middle(u):
    m = np.median(u, axis=0)
    return m / np.linalg.norm(m)


def runs(c):
    """array_codas.runs with a direction in space in place of one delay."""
    running, done = [], []
    for i in range(len(c)):
        still = []
        for r in running:
            (still if c[i, 0] - c[r[-1], 0] <= array_codas.GAP else done).append(r)
        running = still
        off = [angle(middle(c[r[-4:], 4:]), c[i, 4:]) for r in running]
        if off and min(off) <= SAME:
            running[int(np.argmin(off))].append(i)
        else:
            running.append([i])
    return done + running


def copy_of(c, r):
    """The delay at which most clicks of a run repeat earlier clicks from elsewhere, or None."""
    t = c[r, 0]
    lo, hi = np.searchsorted(c[:, 0], [t[0] - ECHO[1], t[-1]])
    other = np.setdiff1d(np.arange(lo, hi), r)
    if len(other) < 3:
        return None
    lags = (t[:, None] - c[other, 0][None]).ravel()
    lags = np.sort(lags[(lags >= ECHO[0]) & (lags <= ECHO[1])])
    if not len(lags):
        return None
    count = np.searchsorted(lags, lags + ECHO[2], "right") - np.arange(len(lags))
    k = int(np.argmax(count))
    return float(np.median(lags[k : k + count[k]])) if count[k] >= max(3, 0.75 * len(r)) else None


def table(c):
    """One dict per run of three or more clicks."""
    out = []
    for r in runs(c):
        if len(r) < 3:
            continue
        u, t = middle(c[r, 4:]), c[r, 0]
        lo, hi = np.searchsorted(c[:, 0], [t[0] - 3, t[-1] + 3])
        near = c[lo:hi]
        # kind() compares delays within 0.15 of the run's own, so SAME degrees become 0.15
        flat = np.column_stack([near[:, 0], near[:, 1], angle(near[:, 4:], u) * 0.15 / SAME, np.zeros(len(near))])
        order = np.argsort(flat[:, 2])
        what = array_codas.kind(flat, np.array(r) - lo, (flat[order, 2], flat[order, 0]))
        out.append(
            dict(
                t0=t[0], t1=t[-1], n=len(r), kind=what, u=u, level=np.median(c[r, 1]), ratio=np.median(c[r, 2]),
                rumble=np.median(c[r, 3]), gaps=np.diff(t), echo=copy_of(c, r) if what in ("coda", "three") else None,
                spread=np.median(angle(c[r, 4:], u)),
            )
        )  # fmt: skip
    return sorted(out, key=lambda q: q["t0"])


# ---------------------------------------------------------------- streaming


def scan_one(job):
    work, r = job
    out = work / "clicks" / (Path(r["path"]).stem + ".npz")
    if out.exists():
        return Path(r["path"]).name, None
    raw = get(BUCKET + urllib.parse.quote(r["path"]))
    if base64.b64encode(hashlib.md5(raw).digest()).decode() != r["md5"]:
        raise ValueError(f"MD5 mismatch for {r['path']}")
    x, fs = sf.read(io.BytesIO(raw), dtype="float32", always_2d=True)
    if fs != FS or x.shape[1] != 4:
        raise ValueError(f"unexpected format in {r['path']}")
    c = clicks(x)
    found = [q for q in table(c) if q["kind"] == "coda"]
    for q in found:
        a, b = max(0, int((q["t0"] - 2) * FS)), int((q["t1"] + 2) * FS)
        name = f"{out.stem}_{q['t0']:07.2f}.flac"
        sf.write(work / "clips" / name, x[a:b, 0], FS, subtype="PCM_24")
    np.savez_compressed(out, c=c.astype("f8"), seconds=len(x) / FS, raw=0)
    return Path(r["path"]).name, (len(c), len(found))


def rows(work, split):
    with (work / "files.csv").open(newline="") as f:
        return [r for r in csv.DictReader(f) if r["split"] == split]


def scan(work, split, procs):
    for d in ("clicks", "clips"):
        (work / d).mkdir(exist_ok=True)
    jobs = [(work, r) for r in rows(work, split)]
    # a fixed random order, so that a cut-off scan is still a fair sample of the split
    jobs = [jobs[i] for i in np.random.default_rng(SEED).permutation(len(jobs))]
    failed = 0
    with ProcessPoolExecutor(procs) as pool:
        futures = [pool.submit(scan_one, j) for j in jobs]
        for f in futures:
            try:
                print(*f.result(), flush=True)
            except Exception as e:
                failed += 1
                print("FAILED", repr(e)[:200], flush=True)
    print("done", len(jobs), "failed", failed)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("work", type=Path)
    ap.add_argument("--frame", action="store_true")
    ap.add_argument("--scan", choices=["dev", "held"])
    ap.add_argument("--procs", type=int, default=1)
    a = ap.parse_args()
    a.work.mkdir(parents=True, exist_ok=True)
    if a.frame:
        frame(a.work)
    if a.scan:
        scan(a.work, a.scan, a.procs)


if __name__ == "__main__":
    main()
