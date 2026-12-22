"""Check that the scripted-download host for S06 v2 serves the pinned files.

data.mendeley.com answers scripted file downloads with a browser check.
Elsevier's Digital Commons Data host serves the same deposit (msvscjgtfp,
version 2) without one. This script:

1. reads that host's catalogue for version 2 and compares every file's
   `sha256_hash` with each SHA-256 pinned for the same file name in this
   repository's text files;
2. optionally downloads named files from the host and hashes the bytes.

Standard library only. Nothing is written except files named with --download.

    python3 experiments/s06_host_check.py
    python3 experiments/s06_host_check.py --download sw15_061cprh10.mat sw16_115aprh10.mat
"""

import argparse
import json
import re
import subprocess
from hashlib import sha256
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent.parent
HOST = "https://elsevier.digitalcommonsdata.com"
CATALOG = HOST + "/public-api/datasets/msvscjgtfp/files?folder_id=root&version=2"
FILE = HOST + "/public-files/datasets/msvscjgtfp/files/{}/file_downloaded"
HEX = re.compile(r"\b[0-9a-f]{64}\b")


def get(url):
    with urlopen(Request(url, headers={"User-Agent": "s06-host-check"}), timeout=300) as r:
        return r.status, r.read()


def pins(names):
    """Map file name -> set of SHA-256 values pinned for it in tracked text files.

    On each line, every SHA-256 is assigned to the nearest catalogue file name
    on that line (manifests have one name and one hash per line; prose lines
    may name several files, each next to its own hash). A hash more than 200
    characters from any catalogue name is ignored: on long rows it belongs to
    another source.
    """
    found = {n: set() for n in names}
    name_re = re.compile("|".join(re.escape(n) for n in sorted(names, key=len, reverse=True)))
    files = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files"], capture_output=True, text=True, check=True
    ).stdout.splitlines()
    for f in files:
        p = ROOT / f
        if p.suffix not in {".md", ".sha256", ".py", ".txt", ".csv", ".tsv", ".json"}:
            continue
        try:
            text = p.read_text(errors="ignore")
        except OSError:
            continue
        for line in text.splitlines():
            hashes = [(m.start(), m.group()) for m in HEX.finditer(line)]
            if not hashes:
                continue
            hits = [(m.start(), m.end(), m.group()) for m in name_re.finditer(line)]
            if not hits:
                continue
            for pos, h in hashes:
                dist = lambda t: min(abs(pos - t[0]), abs(pos - t[1]))
                near = min(hits, key=dist)
                if dist(near) <= 200:
                    found[near[2]].add(h)
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", nargs="*", default=[], metavar="NAME")
    a = ap.parse_args()

    status, body = get(CATALOG)
    cat = {x["filename"]: x for x in json.loads(body)}
    print(f"catalogue: HTTP {status}, {len(cat)} files")
    repo = pins(list(cat))
    pinned = [n for n in cat if repo[n]]
    agree = [n for n in pinned if repo[n] == {cat[n]["content_details"]["sha256_hash"]}]
    print(f"pinned in this repository: {len(pinned)}; every pin equals the catalogue hash: {len(agree)}")
    for n in sorted(set(pinned) - set(agree)):
        print("  differs:", n, sorted(repo[n]), cat[n]["content_details"]["sha256_hash"])
    for n in sorted(set(cat) - set(pinned)):
        print("  not pinned here:", n)

    for n in a.download:
        x = cat[n]
        status, data = get(FILE.format(x["id"]))
        h = sha256(data).hexdigest()
        want = x["content_details"]["sha256_hash"]
        Path(n).write_bytes(data)
        print(f"{n}: HTTP {status}, {len(data):,} bytes, sha256 {h}, catalogue {'match' if h == want else 'MISMATCH'}")


if __name__ == "__main__":
    main()
