"""Offline test suite for tools/check_pr_hygiene.py.

Usage:
    python3 -I tools/test_pr_hygiene.py
"""
from __future__ import annotations

import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

TOOL = Path(__file__).resolve().with_name("check_pr_hygiene.py")


def run(cmd: list[str], cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=False)


def init_repo(repo: Path, seed_hash: str) -> None:
    run(["git", "init", "-b", "main"], cwd=repo)
    run(["git", "config", "user.email", "test@example.com"], cwd=repo)
    run(["git", "config", "user.name", "Test"], cwd=repo)
    (repo / "experiments").mkdir()
    (repo / "experiments" / "inputs.sha256").write_text(f"{seed_hash}  S01/fake_dataset.csv\n", encoding="utf-8")
    (repo / "README.md").write_text("# Seed\n", encoding="utf-8")
    run(["git", "add", "."], cwd=repo)
    run(["git", "commit", "-m", "Base"], cwd=repo)


def main() -> None:
    dataset_bytes = b"col1,col2\n1,2\n"
    dataset_sha = hashlib.sha256(dataset_bytes).hexdigest()
    head_only_bytes = b"new_data,123\n"
    head_only_sha = hashlib.sha256(head_only_bytes).hexdigest()

    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        init_repo(repo, dataset_sha)

        # 1. Clean branch passes (even when shared LOG.md exceeds --max-bytes)
        run(["git", "checkout", "-b", "clean-pr", "main"], cwd=repo)
        (repo / "analysis.py").write_text("print('clean')\n", encoding="utf-8")
        (repo / "LOG.md").write_text("row\n" * 600, encoding="utf-8")
        run(["git", "add", "analysis.py", "LOG.md"], cwd=repo)
        run(["git", "commit", "-m", "Clean PR"], cwd=repo)
        ok = run([sys.executable, "-I", str(TOOL), "--root", str(repo), "--base", "main", "--head", "clean-pr", "--max-bytes", "1024"])
        assert ok.returncode == 0 and "HYGIENE PASS" in ok.stdout, f"{ok.stdout} {ok.stderr}"

        # 2. Dirty branch catches extension, size, dataset SHA (from head manifest!), bare home path, and secret
        run(["git", "checkout", "-b", "dirty-pr", "main"], cwd=repo)
        (repo / "notebook.ipynb").write_text("{}", encoding="utf-8")
        (repo / "copied_data.csv").write_bytes(dataset_bytes)
        (repo / "head_only.csv").write_bytes(head_only_bytes)
        with (repo / "experiments" / "inputs.sha256").open("a", encoding="utf-8") as mf:
            mf.write(f"{head_only_sha}  S02/head_only.csv\n")
        (repo / "big.txt").write_bytes(b"a" * 2048)
        fake_tok = "ghp_" + "A" * 36
        fake_home = "/ho" + "me/alice"
        (repo / "leaky.py").write_text(
            f'HOME_DIR = "{fake_home}"\nTOKEN = "{fake_tok}"\n',
            encoding="utf-8",
        )
        run(["git", "add", "."], cwd=repo)
        run(["git", "commit", "-m", "Dirty PR"], cwd=repo)

        # Switch worktree back to main so --head dirty-pr must read experiments/inputs.sha256 from dirty-pr!
        run(["git", "checkout", "main"], cwd=repo)
        bad = run([
            sys.executable, "-I", str(TOOL), "--root", str(repo),
            "--base", "main", "--head", "dirty-pr", "--max-bytes", "1024",
        ])
        assert bad.returncode == 1
        err = bad.stderr
        assert "forbidden file extension '.ipynb'" in err, err
        assert "exceeds 1,024-byte limit" in err, err
        assert "matches external dataset 'S01/fake_dataset.csv'" in err, err
        assert "matches external dataset 'S02/head_only.csv'" in err, err
        assert "absolute local path" in err, err
        assert "GitHub classic token" in err, err

        # 3. Unresolved base fails closed
        miss = run([sys.executable, "-I", str(TOOL), "--root", str(repo), "--base", "no-such-ref", "--head", "clean-pr"])
        assert miss.returncode == 1 and "could not resolve merge-base" in miss.stderr

    print("All check_pr_hygiene tests passed.")


if __name__ == "__main__":
    main()
