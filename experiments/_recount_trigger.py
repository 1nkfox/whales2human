"""Temporary recount of the T-184 trigger-click table. Delete after use."""
import importlib.util
from collections import defaultdict
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("closing", ROOT / "closing.py")
closing = importlib.util.module_from_spec(spec)
spec.loader.exec_module(closing)
INPUTS = Path.home() / "whales2human-inputs"
FILES = {
    "Dominica development": ("dominica", INPUTS / "S01" / "sperm-whale-dialogues.csv"),
    "Main Pacific": ("pacific", INPUTS / "S02" / "pacific_coda_data.csv"),
    "Birth encounter": ("birth", INPUTS / "S05" / "Haifa_annotations.csv"),
}


def split(calls):
    by_day = defaultdict(list)
    for day, gaps, pace in calls:
        by_day[day].append((gaps, pace))
    buckets = {k: {"issued": 0, "misses": 0, "O": 0, "E": 0.0, "n": 0} for k in ("9-11", "12+")}
    early = []
    for day, group in sorted(by_day.items()):
        for g, pace in group:
            k = next((i + 1 for i in range(7, len(g)) if g[i] >= 0.100), None)
            if k is None:
                continue
            click = k + 1
            key = "9-11" if click <= 11 else "12+"
            left = len(g) - k
            hit = left <= 2
            buckets[key]["issued"] += 1
            buckets[key]["misses"] += not hit
            elapsed = sum(g[:k])
            peers = []
            for h, other_pace in group:
                if len(h) < k or max(h[7:k]) >= 0.100:
                    continue
                dt = abs(sum(h[:k]) - elapsed)
                dp = abs(other_pace - pace)
                if dt <= 0.100 and dp <= 0.010:
                    peers.append((dt + 4 * dp, len(h) - k))
            if not peers:
                continue
            near = sorted(peers, key=lambda x: x[0])[:3]
            buckets[key]["O"] += hit
            buckets[key]["E"] += mean(left2 <= 2 for _, left2 in near)
            buckets[key]["n"] += 1
            if key == "9-11":
                early.append((day, click, len(g) + 1, hit))
    return buckets, early


for name, (kind, path) in FILES.items():
    print("====", name, "====")
    buckets, early = split(list(closing.calls(kind, path)))
    for key, row in buckets.items():
        print(
            f"  {key}: forecasts {row['issued']} misses {row['misses']} "
            f"matched {row['O']}/{row['n']} vs {row['E']:.4f} excess {row['O'] - row['E']:+.4f}"
        )
    if name.startswith("Dominica"):
        print("  early", early)
