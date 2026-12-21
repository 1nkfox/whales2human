"""Get the credited original files and verify their hashes outside the checkout."""

import hashlib
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def fetch(row):
    sha, rel, url = row.split("\t")
    p = Path(sys.argv[1]) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    data = (
        p.read_bytes()
        if p.exists()
        else subprocess.check_output(["curl", "-fsSL", "--retry", "2", "--max-time", "90", url])
    )
    if hashlib.sha256(data).hexdigest() != sha:
        raise ValueError(f"Check original archive or existing file for {rel}")
    if not p.exists():
        p.write_bytes(data)
    return rel


if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        print(
            len(
                list(
                    pool.map(
                        fetch,
                        Path(__file__).with_name("onset-sources.tsv").read_text().splitlines(),
                    )
                )
            ),
            "verified files",
        )
