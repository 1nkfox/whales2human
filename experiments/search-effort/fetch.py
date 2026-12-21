"""Optional T-687 download. Never run the supplement or replace existing files."""
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = ("https://raw.githubusercontent.com/TiagoAMarques/SpermWhaleCueRates/"
         "f35af43d1978877a95bf832dc5c2b2725512b377/SpermWhaleCueRatesSuppPub1.Rmd")
SENSORS = "https://data.mendeley.com/public-api/datasets/msvscjgtfp/files"


def get(url, stream=subprocess.PIPE):
    cmd = ["curl", "-q", "--proto", "=https", "-fsSL", "--retry", "3", "--retry-all-errors", "--max-time", "600", url]
    if (reply := subprocess.run(cmd, check=False, stdout=stream)).returncode:
        raise SystemExit("Download failed. Check source availability and retry.")
    return reply.stdout


def verify(path, digest):
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != digest:
            raise ValueError(f"Unexpected checksum for {path.name}")


def main(root):
    if root.is_relative_to(HERE.parents[1]):
        raise SystemExit("Supply an input directory outside the repository")
    (root/"S06").mkdir(exist_ok=True, parents=True)
    needed = {}
    for line in (HERE/"inputs.sha256").read_text().splitlines():
        digest, name = line.split()
        path = root/name
        if path.exists():
            verify(path, digest)
        else:
            needed[path] = digest
    if not needed:
        print("All inputs verified")
        return
    sensors = json.loads(get(SENSORS+"?version=2&folder_id=root"))
    ids = {e["filename"]: e["id"] for e in sensors}

    def download(path):
        if path.name == "clall.txt":
            supplement = get(PAPER).decode()
            link, = re.findall(r'https://www\.dropbox\.com/scl/fi/\w+/clall\.txt\?rlkey=\w+&dl=0', supplement)
            url = link[:-1]+"1"
        else:
            url = json.loads(get(f"{SENSORS}/{ids[path.name]}/file_downloaded?version=2"))["url"]
        with tempfile.TemporaryDirectory(dir=root) as tmp:
            candidate = Path(tmp)/path.name
            with candidate.open("wb") as file:
                get(url, file)
            verify(candidate, needed[path])
            path.hardlink_to(candidate)
        print(path.name, "verified", flush=True)

    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(download, needed))


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
