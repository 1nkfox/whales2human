"""Read-only PR diff hygiene scanner enforcing AGENTS.md submission rules.

Standard library only (Python 3.11+). Scans only files added or modified on
<head> since merge-base(<base>, <head>) without modifying the working tree.

Checks:
1. Forbidden extensions: notebooks (.ipynb), pickled/model objects (.pkl, .pickle,
   .joblib, .pt, .pth, .onnx, .rds, .rda), raw audio/sensor/binary dumps (.wav,
   .flac, .mp3, .mat, .h5, .hdf5, .parquet, .feather).
2. File size ceiling (default 1 MiB) for newly added/modified files.
3. Accidental redistribution of known external inputs listed in
   experiments/inputs.sha256 (matched by SHA-256 of the file's bytes).
4. Added text lines containing absolute local paths (/Users/..., /home/...,
   C:\\Users\\...) or common credential/token patterns.

Usage:
    python3 -I tools/check_pr_hygiene.py --base main --head HEAD
"""
from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

FORBIDDEN_EXTS = frozenset({
    ".ipynb", ".pkl", ".pickle", ".joblib", ".pt", ".pth", ".onnx",
    ".rds", ".rda", ".wav", ".flac", ".mp3", ".mat", ".h5", ".hdf5",
    ".parquet", ".feather",
})

LOCAL_PATH_RE = re.compile(
    r"(?:(?<![A-Za-z0-9_])/(?:Users|home)/[A-Za-z0-9._-]+/|(?<![A-Za-z0-9_])[A-Za-z]:\\Users\\[A-Za-z0-9._-]+\\)"
)
SECRET_PATTERNS = [
    ("GitHub classic token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("GitHub fine-grained token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("Private key block", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("AWS access key ID", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
]

DEFAULT_MAX_BYTES = 1_048_576  # 1 MiB
SIZE_EXEMPT_LEDGERS = frozenset({
    "DISCOVERY_REVIEWS.md",
    "LOG.md",
    "SOURCES.md",
    "experiments/README.md",
    "theories/current/README.md",
    "theories/failed/README.md",
})


def run_git(root: Path, args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def run_git_bytes(root: Path, args: list[str]) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        check=False,
    )


def load_known_input_hashes(root: Path) -> dict[str, str]:
    manifest = root / "experiments" / "inputs.sha256"
    hashes: dict[str, str] = {}
    if not manifest.exists():
        return hashes
    for line in manifest.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(None, 1)
        if len(parts) == 2 and len(parts[0]) == 64:
            hashes[parts[0].lower()] = parts[1].strip()
    return hashes


def scan_diff(root: Path, base: str, head: str, max_bytes: int) -> list[str]:
    mb = run_git(root, ["merge-base", base, head])
    if mb.returncode != 0:
        return [f"could not resolve merge-base({base}, {head}): {mb.stderr.strip()}"]
    merge_base = mb.stdout.strip()

    raw = run_git(root, ["diff", "--name-status", "--no-renames", "-z", merge_base, head])
    if raw.returncode != 0:
        return [f"git diff failed: {raw.stderr.strip()}"]

    tokens = raw.stdout.split("\0")
    changed: list[tuple[str, str]] = []
    i = 0
    while i + 1 < len(tokens):
        status, path = tokens[i], tokens[i + 1]
        i += 2
        if status and path and status != "D":
            changed.append((status, path))

    known_hashes = load_known_input_hashes(root)
    findings: list[str] = []

    for _status, rel_path in changed:
        suffix = Path(rel_path).suffix.lower()
        if suffix in FORBIDDEN_EXTS:
            findings.append(f"{rel_path}: forbidden file extension '{suffix}' (keep raw data, notebooks, and models outside git)")

        blob = run_git_bytes(root, ["show", f"{head}:{rel_path}"])
        if blob.returncode != 0:
            findings.append(f"{rel_path}: could not read blob at {head}")
            continue
        data = blob.stdout
        if rel_path not in SIZE_EXEMPT_LEDGERS and len(data) > max_bytes:
            findings.append(f"{rel_path}: file size {len(data):,} bytes exceeds {max_bytes:,}-byte limit")

        digest = hashlib.sha256(data).hexdigest().lower()
        if digest in known_hashes:
            findings.append(f"{rel_path}: SHA-256 matches external dataset '{known_hashes[digest]}' in experiments/inputs.sha256")

        # Scan added text lines only (skip binary files and this scanner's own test file)
        if b"\x00" in data[:8192]:
            continue
        if rel_path in {"tools/check_pr_hygiene.py", "tools/test_pr_hygiene.py"}:
            continue
        patch = run_git(root, ["diff", "-U0", merge_base, head, "--", rel_path])
        if patch.returncode != 0:
            continue
        for line in patch.stdout.splitlines():
            if not line.startswith("+") or line.startswith("+++"):
                continue
            added = line[1:]
            if LOCAL_PATH_RE.search(added):
                findings.append(f"{rel_path}: added line contains absolute local path: {added.strip()[:100]}")
            for label, pat in SECRET_PATTERNS:
                if pat.search(added):
                    findings.append(f"{rel_path}: added line matches {label} pattern")

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only PR diff hygiene scanner for whales2human.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--base", default="main")
    parser.add_argument("--head", default="HEAD")
    parser.add_argument("--max-bytes", type=int, default=DEFAULT_MAX_BYTES)
    args = parser.parse_args()

    findings = scan_diff(args.root.resolve(), args.base, args.head, args.max_bytes)
    if findings:
        for item in findings:
            print(f"HYGIENE FAIL: {item}", file=sys.stderr)
        return 1
    print(f"HYGIENE PASS: {args.head} vs {args.base} passed all policy checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
