"""Offline stdlib unit tests for tools/prior_work_scan.py."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prior_work_scan as pws


class PriorWorkScanTests(unittest.TestCase):
    def _make_repo(self, tmp: Path) -> Path:
        for d in ("discoveries", "theories/current", "theories/failed", "experiments"):
            (tmp / d).mkdir(parents=True, exist_ok=True)
        (tmp / "discoveries/README.md").write_text("# Index\n", encoding="utf-8")
        (tmp / "discoveries/closing.md").write_text(
            "# A slowdown near the end\n\nIn fast sequences, a long gap from click nine onward often leaves at most two more clicks.\n",
            encoding="utf-8",
        )
        (tmp / "theories/current/dive-intention.md").write_text(
            "# Dive intentions\n\nDoes a fast five-click opening predict a deep dive by the listening sperm whale?\n",
            encoding="utf-8",
        )
        (tmp / "theories/failed/monterey-codas.md").write_text(
            "# Monterey codas\n\nQuiet Monterey Bay samples show no excess of coda-like patterns over shuffled controls.\n",
            encoding="utf-8",
        )
        (tmp / "experiments/a.py").write_text(
            "def load(p):\n    rows = []\n    for x in open(p):\n        rows.append(x.strip())\n    return rows\n\ndef score(rows):\n    return len(rows)\n",
            encoding="utf-8",
        )
        (tmp / "experiments/b.py").write_text(
            "def load(p):\n    rows = []\n    for x in open(p):\n        rows.append(x.strip())\n    return rows\n\ndef other():\n    return 42\n",
            encoding="utf-8",
        )
        return tmp

    def test_query_finds_closest_study_and_excludes_readme(self):
        with tempfile.TemporaryDirectory() as td:
            root = self._make_repo(Path(td))
            hits = pws.query_prior_work(root, "fast five-click opening predict deep dive listening sperm whale", top_k=5)
            self.assertTrue(hits)
            self.assertEqual(hits[0]["path"], "theories/current/dive-intention.md")
            self.assertFalse(any(h["path"].endswith("README.md") for h in hits))

    def test_query_from_file_excludes_self(self):
        with tempfile.TemporaryDirectory() as td:
            root = self._make_repo(Path(td))
            q = root / "theories/current/dive-intention.md"
            hits = pws.query_prior_work(root, str(q), top_k=5)
            self.assertFalse(any(h["path"] == "theories/current/dive-intention.md" for h in hits))

    def test_export_jsonl(self):
        with tempfile.TemporaryDirectory() as td:
            root = self._make_repo(Path(td))
            out = Path(td) / "out.jsonl"
            n = pws.export_jsonl(root, out)
            self.assertEqual(n, 3)
            lines = [json.loads(l) for l in out.read_text(encoding="utf-8").splitlines()]
            self.assertEqual(len(lines), 3)
            self.assertIn("discoveries/closing.md", {r["id"] for r in lines})

    def test_stdlib_clone_fallback(self):
        with tempfile.TemporaryDirectory() as td:
            root = self._make_repo(Path(td))
            hits = pws.stdlib_clone_scan(root / "experiments/a.py", root / "experiments", threshold=0.2)
            self.assertEqual(len(hits), 1)
            self.assertTrue(hits[0]["file"].endswith("b.py"))


if __name__ == "__main__":
    unittest.main()
