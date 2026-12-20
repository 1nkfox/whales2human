"""Run with python3 -I tools/test_cards.py."""

import json
import runpy
import tempfile
import unittest
from pathlib import Path

cards = runpy.run_path(str(Path(__file__).with_name("cards.py")))
sample = json.loads((cards["ROOT"] / "records/144.json").read_text())


class TestCards(unittest.TestCase):
    def test_bad_card(self):
        for delta in [
            {"owner": ""},
            {"pr": 7},
            {"report": "../private.md"},
            {"use": "reused"},
            {"sources": ["S999999"]},
            {"support": "passed"},
            {"unknown": True},
        ]:
            with self.subTest(delta=delta), self.assertRaises(ValueError):
                cards["validate"](sample | delta, Path("144.json"), {"S01"})
        with self.assertRaises(ValueError):
            json.loads('{"pr":1,"pr":2}', object_pairs_hook=cards["unique"])

    def test_order_and_escaping(self):
        with tempfile.TemporaryDirectory() as d:
            for n in (100, 9):
                record = sample | {"pr": n, "sources": ["S01"], "use": "Date check"}
                (Path(d) / f"{n}.json").write_text(json.dumps(record))
            self.assertEqual([r["pr"] for r in cards["read"](Path(d))], [9, 100])
        self.assertEqual(cards["escape"]("<b>|"), r"&lt;b&gt;\|")


if __name__ == "__main__":
    unittest.main()
