"""Offline tests for tools/run_checks.py.

Usage:
    python3 -I tools/test_run_checks.py
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

TOOL = Path(__file__).resolve().with_name("run_checks.py")
REPO_ROOT = Path(__file__).resolve().parents[1]


def run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def main() -> None:
    # 1. --list prints curated checks
    ls = run([sys.executable, "-I", str(TOOL), "--list"])
    assert ls.returncode == 0 and "tools/test_ledger_pilot.py" in ls.stdout

    # 2. --only filters cleanly and returns 2 on no match
    filt = run([sys.executable, "-I", str(TOOL), "--root", str(REPO_ROOT), "--only", "check_whale_guides"])
    assert filt.returncode == 0 and "1/1 offline checks passed." in filt.stdout, f"{filt.stdout} {filt.stderr}"

    nomatch = run([sys.executable, "-I", str(TOOL), "--only", "no-such-check-xyz"])
    assert nomatch.returncode == 2

    # 3. Missing script fails nonzero
    with tempfile.TemporaryDirectory() as tmp:
        miss = run([sys.executable, "-I", str(TOOL), "--root", tmp, "--only", "check_whale_guides"])
        assert miss.returncode == 1 and "MISSING" in miss.stderr

    print("All run_checks tests passed.")


if __name__ == "__main__":
    main()
