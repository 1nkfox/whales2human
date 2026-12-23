"""Run one of our merged pair tests without the two tags whose click list lacks whole dives. without.py PROGRAM ARGUMENTS"""
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "companion-stop"))
import companion_stop as cs  # noqa: E402

GONE = {"sw14_119b", "sw15_078c"}
for name in ("SHARED_CLICKS", "DEPTH"):
    groups = {d: [{t: v for t, v in g.items() if t not in GONE} for g in gs] for d, gs in getattr(cs, name).items()}
    setattr(cs, name, {d: k for d, gs in groups.items() if (k := [g for g in gs if len(g) > 1])})
sys.argv = sys.argv[1:]
sys.path.insert(0, str(Path(sys.argv[0]).resolve().parent))
runpy.run_path(sys.argv[0], run_name="__main__")
