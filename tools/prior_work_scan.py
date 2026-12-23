"""Read-only prior-work and clone finder for whales2human.

Standard library only (Python 3.9+). Optionally delegates large code-clone scans
to Apache-2.0 `fastscan` (https://github.com/crimeacs/fastscan) when installed.

Usage:
    python3 -I tools/prior_work_scan.py --query theories/current/dive-intention.md --top 8
    python3 -I tools/prior_work_scan.py --query "coda tempo matching within 5 seconds" --top 8
    python3 -I tools/prior_work_scan.py --clones experiments/my_script.py --against experiments/
    python3 -I tools/prior_work_scan.py --export-jsonl /tmp/w2h_corpus.jsonl
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

WORD_RE = re.compile(r"[a-z0-9_]+")
CORPUS_DIRS = ("discoveries", "theories/current", "theories/failed")
STOPWORDS = frozenset({
    "the", "and", "for", "that", "with", "this", "from", "are", "not", "was",
    "were", "have", "has", "had", "but", "all", "can", "one", "two", "more",
    "than", "when", "what", "which", "each", "into", "over", "after", "before",
    "only", "also", "been", "does", "did", "its", "their", "there", "these",
    "those", "same", "other", "both", "about", "between", "against", "under",
})


def iter_corpus_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for rel in CORPUS_DIRS:
        base = root / rel
        if not base.is_dir():
            continue
        for p in sorted(base.glob("*.md")):
            if p.name.lower() == "readme.md":
                continue
            files.append(p)
    return files


def extract_title(text: str, fallback: str) -> str:
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("#"):
            return s.lstrip("#").strip()
    return fallback


def tokenize(text: str) -> list[str]:
    return [w for w in WORD_RE.findall(text.lower()) if len(w) >= 2 and w not in STOPWORDS]


def shingles(tokens: list[str], k: int = 3) -> set[tuple[str, ...]]:
    if len(tokens) < k:
        return {tuple(tokens)} if tokens else set()
    return {tuple(tokens[i : i + k]) for i in range(len(tokens) - k + 1)}


def jaccard(a: set, b: set) -> float:
    if not a or not b:
        return 0.0
    inter = len(a & b)
    if inter == 0:
        return 0.0
    return inter / (len(a) + len(b) - inter)


def query_prior_work(root: Path, query_arg: str, top_k: int = 8) -> list[dict]:
    q_path = Path(query_arg)
    exclude_resolved: Path | None = None
    if q_path.is_file():
        q_text = q_path.read_text(encoding="utf-8", errors="replace")
        exclude_resolved = q_path.resolve()
    else:
        q_text = query_arg

    q_toks = tokenize(q_text)
    q_sh3 = shingles(q_toks, 3)
    q_uni = set(q_toks)
    if not q_uni:
        return []
    short_query = (exclude_resolved is None) and (len(q_toks) < 30)

    scored: list[dict] = []
    for p in iter_corpus_files(root):
        if exclude_resolved is not None and p.resolve() == exclude_resolved:
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        toks = tokenize(text)
        sh3 = shingles(toks, 3)
        uni = set(toks)
        if short_query:
            j1 = len(q_uni & uni) / len(q_uni)
            j3 = len(q_sh3 & sh3) / len(q_sh3) if q_sh3 else 0.0
            score = 0.5 * j3 + 0.5 * j1
        else:
            j3 = jaccard(q_sh3, sh3)
            j1 = jaccard(q_uni, uni)
            score = 0.7 * j3 + 0.3 * j1
        if score > 0.0:
            scored.append({
                "path": str(p.relative_to(root)),
                "title": extract_title(text, p.stem),
                "score": round(score, 4),
                "shingle3_jaccard": round(j3, 4),
                "token_jaccard": round(j1, 4),
            })

    scored.sort(key=lambda r: (-r["score"], -r["shingle3_jaccard"], r["path"]))
    return scored[:top_k]


def export_jsonl(root: Path, out_path: Path) -> int:
    files = iter_corpus_files(root)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as f:
        for p in files:
            rec = {
                "id": str(p.relative_to(root)),
                "text": p.read_text(encoding="utf-8", errors="replace"),
            }
            f.write(json.dumps(rec) + "\n")
    return len(files)


def _norm_lines(path: Path) -> list[str]:
    out = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        s = re.sub(r"\s+", " ", line.strip())
        if s and not s.startswith("#"):
            out.append(s)
    return out


def stdlib_clone_scan(target: Path, against: Path, threshold: float = 0.5, top_k: int = 10) -> list[dict]:
    if not target.is_file():
        raise SystemExit(f"Stdlib fallback requires a single file for --clones (got {target}); install fastscan for directory scans.")
    t_lines = _norm_lines(target)
    t_sh = shingles(t_lines, 5)
    if not t_sh:
        return []
    t_res = target.resolve()
    candidates = [against] if against.is_file() else sorted(against.rglob("*.py"))
    hits: list[dict] = []
    for p in candidates:
        if p.resolve() == t_res:
            continue
        sh = shingles(_norm_lines(p), 5)
        sim = jaccard(t_sh, sh)
        if sim >= threshold:
            hits.append({"file": str(p), "line5_jaccard": round(sim, 4)})
    hits.sort(key=lambda r: (-r["line5_jaccard"], r["file"]))
    return hits[:top_k]


def run_clones(target: Path, against: Path, min_lines: int, threshold: float, fastscan_bin: str | None) -> int:
    exe = fastscan_bin or shutil.which("fastscan")
    if exe:
        cmd = [
            exe, "clones", str(target),
            "--against", str(against),
            "--min-lines", str(min_lines),
            "-s", str(threshold),
            "--reporters", "console",
        ]
        proc = subprocess.run(cmd, check=False)
        return proc.returncode

    hits = stdlib_clone_scan(target, against, threshold=threshold)
    print(f"[stdlib fallback; install fastscan for sub-second Type-3 clone search] {len(hits)} matches >= {threshold}:")
    for h in hits:
        print(f"  {h['line5_jaccard']:.4f}  {h['file']}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Find closest prior studies or code clones in whales2human.")
    ap.add_argument("--root", type=Path, default=Path("."), help="Repository root (default: .)")
    ap.add_argument("--query", help="Draft markdown path or free-text query to match against discoveries/ and theories/")
    ap.add_argument("--top", type=int, default=8, help="Number of closest prior studies to display (default: 8)")
    ap.add_argument("--export-jsonl", type=Path, help="Export discoveries/ and theories/ to JSONL for fastscan dedup")
    ap.add_argument("--clones", type=Path, help="Script or directory to check for code clones")
    ap.add_argument("--against", type=Path, default=Path("experiments"), help="Reference directory for --clones (default: experiments)")
    ap.add_argument("--min-lines", type=int, default=15, help="Minimum clone lines for fastscan (default: 15)")
    ap.add_argument("--threshold", type=float, default=0.75, help="Similarity threshold for --clones (default: 0.75)")
    ap.add_argument("--fastscan-bin", default=None, help="Optional explicit path to fastscan binary")
    args = ap.parse_args(argv)

    did_work = False
    if args.query:
        did_work = True
        hits = query_prior_work(args.root, args.query, top_k=args.top)
        print(f"Top {len(hits)} closest prior studies (score = 0.7*3-gram + 0.3*token Jaccard):")
        for h in hits:
            print(f"  {h['score']:.4f} (3g={h['shingle3_jaccard']:.4f}, tok={h['token_jaccard']:.4f})  {h['path']}  |  {h['title']}")

    if args.export_jsonl:
        did_work = True
        n = export_jsonl(args.root, args.export_jsonl)
        print(f"Exported {n} documents to {args.export_jsonl}")

    if args.clones:
        did_work = True
        return run_clones(args.clones, args.against, args.min_lines, args.threshold, args.fastscan_bin)

    if not did_work:
        ap.print_help()
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
