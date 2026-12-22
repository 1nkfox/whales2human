"""Run with python3 -I tools/test_replays.py."""

import runpy
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

checker = runpy.run_path(str(Path(__file__).with_name("check_replays.py")))
guide_errors = checker["guide_errors"]
GUIDE = """## Spectral entry test
```sh
python3 -I experiments/spectral_entry.py
```
## Paired opening test
~~~bash
python3 -I experiments/paired_opening.py
~~~
"""
FILES = {
    "experiments/spectral_entry.py",
    "experiments/paired_opening.py",
    "experiments/waveforms.py",
}


class TestSources(unittest.TestCase):
    ledger = "## S-AZORES-ECHO Surface returns\n## S-AZORES-ECHO Foraging clicks\n"

    def test_strict_reports_duplicate_with_multiple_hyphens(self):
        with self.assertRaisesRegex(SystemExit, "S-AZORES-ECHO"):
            checker["check_sources"](self.ledger)

    def test_base_allows_existing_count_but_not_another_copy(self):
        with redirect_stdout(StringIO()) as output:
            checker["check_sources"](self.ledger, self.ledger)
        self.assertIn("S-AZORES-ECHO", output.getvalue())
        with self.assertRaisesRegex(SystemExit, "S-AZORES-ECHO"):
            checker["check_sources"](self.ledger + "## S-AZORES-ECHO\n", self.ledger)
        checker["check_sources"]("## S-AZORES-ECHO\n", self.ledger)

    def test_fixing_one_duplicate_cannot_hide_a_different_one(self):
        for key in ("S01", "SP1", "S-LR", "S-Schulz-2008"):
            with self.subTest(key=key), self.assertRaisesRegex(SystemExit, key):
                checker["check_sources"](f"## {key} First\n## {key}\n", self.ledger)

    def test_missing_ids_fail_even_with_base(self):
        with self.assertRaisesRegex(SystemExit, "Missing"):
            checker["check_sources"]("## Use log\n## Adding credit\n", self.ledger)


class TestGuide(unittest.TestCase):
    def test_inline_paths(self):
        text = (
            GUIDE + "For details use `python3 -I experiments/waveforms.py --details`."
        )
        self.assertEqual(guide_errors(text, FILES), set())
        self.assertEqual(
            guide_errors(text, FILES - {"experiments/waveforms.py"}),
            {"Unfenced or missing command: waveforms.py"},
        )

    def test_wrapped_inline_command(self):
        text = GUIDE + "Use `python3 -I experiments/waveforms.py\n--details` here."
        self.assertEqual(guide_errors(text, FILES), set())
        self.assertIn(
            "Unfenced or missing command: waveforms.py",
            guide_errors(text, FILES - {"experiments/waveforms.py"}),
        )

    def test_bare_command_next_to_example(self):
        text = GUIDE + "Try `--details`. python3 -I experiments/waveforms.py"
        self.assertEqual(
            guide_errors(text, FILES), {"Unfenced or missing command: waveforms.py"}
        )

    def test_inline_is_not_a_replay_block(self):
        text = GUIDE.replace(
            "```sh\npython3 -I experiments/spectral_entry.py\n```",
            "`python3 -I experiments/spectral_entry.py`",
        )
        self.assertEqual(
            guide_errors(text, FILES), {"Missing command under Spectral entry test"}
        )


if __name__ == "__main__":
    unittest.main()
