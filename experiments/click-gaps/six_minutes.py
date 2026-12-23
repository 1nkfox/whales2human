"""Run a merged test that takes its hunts from companion_stop.py with another silence between two hunts.
six_minutes.py SECONDS PROGRAM ARGUMENTS"""
import runpy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "companion-stop"))
import companion_stop as cs  # noqa: E402

cs.SILENCE = int(sys.argv[1])
sys.argv = sys.argv[2:]
sys.path.insert(0, str(Path(sys.argv[0]).resolve().parent))
runpy.run_path(sys.argv[0], run_name="__main__")
