"""Run with python3 -I tools/test_replays.py."""

import runpy
import unittest
from pathlib import Path

guide_errors = runpy.run_path(str(Path(__file__).with_name("check_replays.py")))[
    "guide_errors"
]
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
