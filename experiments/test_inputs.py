"""Offline release checks. Run with python3 -I experiments/test_inputs.py."""
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
DIALOGUES = "S01/sperm-whale-dialogues.csv"
CSV = (b"REC,nClicks,TsTo,ICI1,ICI2,ICI3,ICI4,ICI5,ICI6,ICI7,ICI8\n"
       b"sw106a001,9,0,.05,.05,.05,.05,.05,.05,.05,.11\n")


class ReleaseChecks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.scripts = self.root / "scripts"
        self.scripts.mkdir()
        for script in HERE.glob("*.py"):
            shutil.copy(script, self.scripts)
        self.manifest = self.scripts / "inputs.sha256"

    def pin(self, key, data):
        with self.manifest.open("a", encoding="ascii") as f:
            print(hashlib.sha256(data).hexdigest(), key, sep="  ", file=f)
        path = self.root / key
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(data)
        return path

    def cli(self, name, *args):
        return subprocess.run([sys.executable, "-I", "-S", self.scripts / name, *args],
                              cwd=self.root, text=True, capture_output=True)

    def test_select_collection_and_report_missing_and_changed_files(self):
        self.pin(DIALOGUES, CSV)
        self.pin("S04/example.xls", b"v1").write_bytes(b"v2")
        self.pin("S06/example.mat", b"v1").unlink()
        good = self.cli("check_inputs.py", self.root, "S01")
        self.assertEqual(good.returncode, 0, good.stderr)
        all_files = self.cli("check_inputs.py", self.root)
        self.assertNotEqual(all_files.returncode, 0)
        self.assertIn("S04/example.xls", all_files.stderr)
        self.assertIn("S06/example.mat", all_files.stderr)

    def test_unknown_selection_cannot_pass_as_zero_files(self):
        self.pin(DIALOGUES, CSV)
        bad = self.cli("check_inputs.py", self.root, "S99")
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("S99", bad.stderr)

    def test_only_launch_files_count_even_with_later_inputs_present(self):
        self.pin("S06/launch.mat", b"launch")
        for key in ("S06/sw16_103aprh10.mat", "S06/array.wav", "retagged.csv"):
            (self.root / key).write_bytes(b"later")
        for selection in ((), ("S06",)):
            result = self.cli("check_inputs.py", self.root, *selection)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("1/1 launch", result.stdout)
            self.assertIn("unlisted files ignored", result.stdout)
        bad = self.cli("check_inputs.py", self.root, "S06/sw16_103aprh10.mat")
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("Unknown input selection", bad.stderr)

    def test_select_individual_file_and_group_without_unrelated_data(self):
        self.pin("retagged.csv", CSV)
        self.pin(DIALOGUES, CSV).unlink()
        self.pin("S04/example.xls", b"v1")
        for key in ("retagged.csv", "S04/example.xls"):
            result = self.cli("check_inputs.py", self.root, key, "S04")
            self.assertEqual(result.returncode, 0, result.stderr)
        self.pin("S02/example.csv", CSV)
        (self.root / "retagged.csv").write_bytes(b"changed")
        bad = self.cli("check_inputs.py", self.root, "S02", "retagged.csv")
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("retagged.csv", bad.stderr)

    def test_replay_needs_manifest_only_for_external_inputs(self):
        shutil.copy(HERE / "dive-events.csv", self.scripts)
        summary = self.cli("dive.py")
        self.assertEqual(summary.returncode, 0, summary.stderr)
        bad = self.cli("closing.py", "--dominica", "sample.csv")
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("inputs.sha256", bad.stderr)
        self.assertNotIn("Traceback", bad.stderr)

    def test_conflicting_versions_for_one_key_are_rejected(self):
        self.pin(DIALOGUES, CSV)
        self.pin(DIALOGUES, b"other release")
        bad = self.cli("check_inputs.py", self.root)
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn(DIALOGUES, bad.stderr)

    def test_renamed_dialogues_use_canonical_version(self):
        renamed = self.pin(DIALOGUES, CSV).rename(self.root / "copy.csv")
        result = self.cli("closing.py", "--dominica", renamed)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("1/1 within two", result.stdout)
        renamed.write_bytes(CSV + b"\n")
        changed = self.cli("closing.py", "--dominica", renamed)
        self.assertNotEqual(changed.returncode, 0)
        self.assertIn(DIALOGUES, changed.stderr)

    def test_wrong_worksheet_stops_before_optional_reader(self):
        self.pin("S04/sw140a_Coda_15.xls", b"original")
        key = "S04/sw140a_Coda_16.xls"
        path = self.pin(key, b"original")
        path.write_bytes(b"changed")
        result = self.cli("closing.py", "--may", path.parent)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(key, result.stderr)
        self.assertIn("SHA-256", result.stderr)

    def test_wrong_sensor_stops_before_optional_reader(self):
        dialogues = self.pin(DIALOGUES, CSV)
        self.pin("S06/sw14_106aprh10.mat", b"original")
        key = "S06/sw14_106bprh10.mat"
        path = self.pin(key, b"original")
        path.write_bytes(b"changed")
        (self.scripts / "dive-events.csv").write_text(
            "date,tag,dialogue_row,fast,descending,away\n"
            "2014-04-16,sw106a,2,1,1,1\n2014-04-16,sw106b,3,0,1,0\n")
        result = self.cli("dive.py", "--dialogues", dialogues, "--tags", path.parent)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(key, result.stderr)
        self.assertIn("SHA-256", result.stderr)


if __name__ == "__main__":
    unittest.main()
