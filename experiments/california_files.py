"""Usage: python3 -I experiments/california_files.py LISTING DETECTIONS OTHER > experiments/california-codas-files.csv

Which NOAA drifting-buoy recordings (S285P, S279A) are searched for codas, chosen from published sperm whale click times
(S285A) alone. LISTING has one line per object of the public bucket: name, bytes, MD5, separated by tabs. DETECTIONS is
AllDetections_wGPS.csv. OTHER lists the files reserved by pull request #1429, which are left out.
"""

import bisect
import csv
import math
import random
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime

SEED = 20261222
QUIET, NEAR = 24, 200  # h and km: detections closer than both, on any buoys, are one encounter
MOST = 80  # files with published clicks per encounter, evenly spread; the file after each is added
DEVELOPMENT = 0.4  # share of the encounters, drawn within survey and size class
LONG = 120  # s, a file


def hours(text, form="%Y-%m-%d %H:%M:%S"):
    return (datetime.strptime(text, form) - datetime(2016, 1, 1)).total_seconds() / 3600


def recordings(path):
    """{drift: sorted [(start in h, name, bytes, MD5)]}"""
    out = defaultdict(list)
    for line in open(path):
        name, size, md5 = line.rstrip("\n").split("\t")
        stamp = re.search(r"(20\d{6})_(\d{6})\.flac$", name) or re.search(r"\.(\d{6})(\d{6})\.flac$", name)
        if stamp:
            survey, drift = name.split("/")[2:4]
            start = hours((stamp[1] + stamp[2])[-12:], "%y%m%d%H%M%S")
            out[f"{survey.upper()}_{int(drift.split('_')[1]):03d}"].append((start, name, int(size), md5))
    return {k: sorted(v) for k, v in out.items()}


def detections(path):
    out = defaultdict(list)
    for r in csv.DictReader(open(path)):
        if r["species"] == "Pm" and r["DriftName"][:4] in ("PASC", "CCES"):
            place = [float(r[k]) if r[k] not in ("", "NA") else math.nan for k in ("Latitude", "Longitude")]
            out[r["DriftName"]].append((hours(r["UTC"][:19]), *place))
    return {k: sorted(v) for k, v in out.items()}


def encounters(marks):
    """Lists of (drift, detections); buoys within NEAR of each other and QUIET hours share an encounter."""
    parts = []
    for drift, rows in marks.items():
        parts.append((drift, [rows[0]]))
        for a, b in zip(rows, rows[1:]):
            if b[0] - a[0] > QUIET:
                parts.append((drift, []))
            parts[-1][1].append(b)

    def place(rows, k):
        good = [r[k] for r in rows if r[k] == r[k]]
        return sum(good) / len(good) if good else math.nan

    def joined(p, q):
        (a, b), (c, d) = [(x[1][0][0], x[1][-1][0]) for x in (p, q)]
        lat, lon = [[place(x[1], k) for x in (p, q)] for k in (1, 2)]
        far = math.hypot((lat[0] - lat[1]) * 111, (lon[0] - lon[1]) * 111 * math.cos(math.radians(lat[0])))
        return a < d + QUIET and c < b + QUIET and not far > NEAR

    groups = []
    for p in parts:
        touching = [g for g in groups if any(joined(p, q) for q in g)]
        groups = [g for g in groups if g not in touching] + [[p, *(q for g in touching for q in g)]]
    return sorted(groups, key=lambda g: (min(r[0][0] for _, r in g), min(d for d, _ in g)))


def main():
    files, marks = recordings(sys.argv[1]), detections(sys.argv[2])
    other = {line.split("/")[-1].strip() for line in open(sys.argv[3])}
    chosen = []
    for group in encounters(marks):
        hit, follow = [], {}
        for drift, rows in group:
            times, own = [r[0] for r in rows], files.get(drift, [])
            for i, f in enumerate(own):
                n = bisect.bisect_left(times, f[0] + LONG / 3600) - bisect.bisect_left(times, f[0])
                if n and f[1].split("/")[-1] not in other:
                    hit.append((*f, n))
                    if i + 1 < len(own):
                        follow[f[1]] = (*own[i + 1], 0)
        hit = sorted(set(hit))
        if len(hit) > MOST:
            hit = [hit[int((k + 0.5) * len(hit) / MOST)] for k in range(MOST)]
        some = {f[1]: f for f in (follow[h[1]] for h in hit if h[1] in follow) if f[1].split("/")[-1] not in other}
        some.update({h[1]: h for h in hit})
        if hit:
            chosen.append((len(hit), sorted(some.values())))
    strata = defaultdict(list)
    for k, (n, rows) in enumerate(chosen):
        strata[rows[0][1].split("/")[2], (n >= 3) + (n >= 15)].append(k)
    rng, held = random.Random(SEED), {}
    for _, members in sorted(strata.items()):
        rng.shuffle(members)
        cut = round(DEVELOPMENT * len(members))
        held.update({k: "development" if i < cut else "held-out" for i, k in enumerate(members)})
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["encounter", "part", "published_clicks", "bytes", "md5", "object"])
    total = Counter()
    for k, (_, rows) in enumerate(chosen):
        for _, name, size, md5, n in rows:
            out.writerow([k + 1, held[k], n, size, md5, name])
            total[held[k]] += size
            total[held[k] + " files"] += 1
        total[held[k] + " encounters"] += 1
    print(dict(total), file=sys.stderr)


if __name__ == "__main__":
    main()
