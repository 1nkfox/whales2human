"""Pilot per-PR ledger fragments and read-only merge-conflict preflight (#434).

Standard library only (Python 3.11+). Designed to eliminate repeated append-only
merge conflicts in DISCOVERY_REVIEWS.md, LOG.md and SOURCES.md while preserving
a single readable combined history (same generated-block pattern as
assets/progress_bar.py).

Subcommands:
    validate  Validate per-PR fragments under records/{reviews,log,sources}/<PR>.md
    build     Deterministically compile fragments into marked ledger blocks (--check for CI)
    preflight Read-only merge simulation against base ref + conflict classification
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

PR_FILE_RE = re.compile(r"^(\d+)\.md$")
DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
OWNER_RE = re.compile(r"@[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?")

SHARED_LEDGERS = frozenset({
    "DISCOVERY_REVIEWS.md",
    "LOG.md",
    "SOURCES.md",
    "experiments/README.md",
    "theories/current/README.md",
    "theories/failed/README.md",
})

LEDGER_MAP = {
    "reviews": ("DISCOVERY_REVIEWS.md", "<!-- ledger-pilot:reviews:start -->", "<!-- ledger-pilot:reviews:end -->"),
    "log": ("LOG.md", "<!-- ledger-pilot:log:start -->", "<!-- ledger-pilot:log:end -->"),
    "sources": ("SOURCES.md", "<!-- ledger-pilot:sources:start -->", "<!-- ledger-pilot:sources:end -->"),
}


def discover_fragments(records_dir: Path, kind: str) -> list[tuple[int, Path]]:
    subdir = records_dir / kind
    if not subdir.exists():
        return []
    found: list[tuple[int, Path]] = []
    for path in sorted(subdir.iterdir()):
        if path.name.startswith(".") or path.name == "README.md":
            continue
        m = PR_FILE_RE.match(path.name)
        if not m:
            raise ValueError(f"Invalid fragment filename (expected <PR_NUMBER>.md): {path}")
        found.append((int(m.group(1)), path))
    found.sort(key=lambda item: item[0])
    return found


def validate_fragment(kind: str, pr_num: int, path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return [f"{path}: empty fragment"]
    if not DATE_RE.search(text):
        errors.append(f"{path}: missing YYYY-MM-DD date")
    pr_url_token = f"/pull/{pr_num}"
    pr_short_token = f"#{pr_num}"
    if pr_url_token not in text and pr_short_token not in text:
        errors.append(f"{path}: missing PR reference (#{pr_num} or /pull/{pr_num})")
    if kind in ("log", "sources") and not OWNER_RE.search(text):
        errors.append(f"{path}: missing @owner handle")
    if kind in ("log", "sources"):
        lines = [ln for ln in text.splitlines() if ln.strip()]
        if len(lines) != 1 or not (lines[0].startswith("|") and lines[0].endswith("|")):
            errors.append(f"{path}: expected single Markdown table row starting and ending with '|'")
    return errors


def cmd_validate(root: Path, records_dir: Path) -> int:
    all_errors: list[str] = []
    total = 0
    for kind in LEDGER_MAP:
        try:
            frags = discover_fragments(records_dir, kind)
        except ValueError as exc:
            all_errors.append(str(exc))
            continue
        for pr_num, path in frags:
            total += 1
            all_errors.extend(validate_fragment(kind, pr_num, path))
    if all_errors:
        for err in all_errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print(f"Validated {total} ledger fragment(s): OK")
    return 0


def compile_block(kind: str, fragments: list[tuple[int, Path]], start_marker: str, end_marker: str) -> str:
    body_parts = [path.read_text(encoding="utf-8").strip() for _, path in fragments]
    sep = "\n\n" if kind == "reviews" else "\n"
    body = sep.join(body_parts)
    if body:
        return f"{start_marker}\n{body}\n{end_marker}"
    return f"{start_marker}\n{end_marker}"


def update_marked_file(target: Path, start_marker: str, end_marker: str, block: str, check_only: bool) -> bool:
    original = target.read_text(encoding="utf-8")
    if start_marker in original and end_marker in original:
        pre, rest = original.split(start_marker, 1)
        _, post = rest.split(end_marker, 1)
        updated = f"{pre}{block}{post}"
    else:
        suffix = "" if original.endswith("\n") else "\n"
        updated = f"{original}{suffix}\n{block}\n"
    if updated == original:
        return False
    if not check_only:
        target.write_text(updated, encoding="utf-8")
    return True


def cmd_build(root: Path, records_dir: Path, check_only: bool) -> int:
    if cmd_validate(root, records_dir) != 0:
        return 1
    changed: list[str] = []
    for kind, (rel_target, start_m, end_m) in LEDGER_MAP.items():
        frags = discover_fragments(records_dir, kind)
        if not frags:
            continue
        target = root / rel_target
        if not target.exists():
            print(f"ERROR: target ledger missing: {target}", file=sys.stderr)
            return 1
        block = compile_block(kind, frags, start_m, end_m)
        if update_marked_file(target, start_m, end_m, block, check_only=check_only):
            changed.append(rel_target)
    if check_only:
        if changed:
            print(f"OUT OF SYNC: {', '.join(changed)}", file=sys.stderr)
            return 1
        print("Compiled ledgers are up to date.")
        return 0
    if changed:
        print(f"Updated: {', '.join(changed)}")
    else:
        print("No ledger changes needed.")
    return 0


def run_git(root: Path, args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def cmd_preflight(root: Path, base: str, head: str, prior_head: str | None) -> int:
    """Read-only merge simulation using git merge-tree --write-tree."""
    res = run_git(root, ["merge-tree", "--write-tree", "--name-only", base, head])
    if res.returncode == 0:
        print(f"CLEAN MERGE: {head} merges cleanly into {base} (zero conflicts).")
        conflicts: list[str] = []
    elif res.returncode == 1:
        lines = [ln.strip() for ln in res.stdout.splitlines() if ln.strip()]
        # Output format: <tree_oid>, then conflicted file paths, then blank/info lines
        conflicts = []
        for ln in lines[1:]:
            if ln.startswith("CONFLICT ") or ln.startswith("Auto-merging "):
                continue
            if "\t" in ln or " " in ln:
                continue
            conflicts.append(ln)
        ledger_conflicts = [p for p in conflicts if p in SHARED_LEDGERS]
        research_conflicts = [p for p in conflicts if p not in SHARED_LEDGERS]
        print(f"CONFLICTS DETECTED ({len(conflicts)} total):")
        print(f"  Shared ledgers ({len(ledger_conflicts)}): {', '.join(ledger_conflicts) or 'none'}")
        print(f"  Research/other ({len(research_conflicts)}): {', '.join(research_conflicts) or 'none'}")
        if ledger_conflicts and not research_conflicts:
            print("  Classification: LEDGER-ONLY CONFLICT (research files unaffected).")
    else:
        print(f"ERROR running git merge-tree: {res.stderr.strip()}", file=sys.stderr)
        return 2

    if prior_head:
        diff = run_git(root, ["diff", "--name-only", prior_head, head])
        if diff.returncode != 0:
            print(f"ERROR running git diff: {diff.stderr.strip()}", file=sys.stderr)
            return 2
        changed = [ln.strip() for ln in diff.stdout.splitlines() if ln.strip()]
        non_ledger = [p for p in changed if p not in SHARED_LEDGERS]
        if non_ledger:
            print(f"RECONCILIATION DRIFT: non-ledger files changed since {prior_head}: {', '.join(non_ledger)}")
            return 1
        print(f"RECONCILIATION VERIFIED: all non-ledger files byte-identical to {prior_head}.")

    return 1 if conflicts else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Per-PR ledger fragment pilot and read-only conflict preflight.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--records-dir", type=Path, default=None)
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("validate", help="Validate per-PR ledger fragments.")

    p_build = sub.add_parser("build", help="Compile per-PR fragments into combined ledgers.")
    p_build.add_argument("--check", action="store_true", help="Exit nonzero if ledgers are out of sync.")

    p_pre = sub.add_parser("preflight", help="Simulate merging base into head without touching working tree.")
    p_pre.add_argument("--base", default="main")
    p_pre.add_argument("--head", default="HEAD")
    p_pre.add_argument("--prior-head", default=None, help="Verify non-ledger files are byte-identical to this ref.")

    args = parser.parse_args()
    root = args.root.resolve()
    records_dir = (args.records_dir or (root / "records")).resolve()

    if args.cmd == "validate":
        return cmd_validate(root, records_dir)
    if args.cmd == "build":
        return cmd_build(root, records_dir, check_only=args.check)
    if args.cmd == "preflight":
        return cmd_preflight(root, args.base, args.head, args.prior_head)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
