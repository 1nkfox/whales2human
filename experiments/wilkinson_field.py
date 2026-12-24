"""T-2497. Does removing the repeated-delay veto change T-1152's sample?"""

import sys
from collections import Counter
from pathlib import Path
from unittest.mock import patch
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent / "adeon-onsets"
sys.path.insert(0, str(HERE))
import acoustic
import fetch
import forecast
from inventory import read_rows


def load(folder, files):
    folder.mkdir(exist_ok=True, parents=True)

    def get(url):
        with urlopen(url, timeout=150) as src:
            return src.read()

    with patch.object(fetch, "get", get):
        for item in fetch.inputs("test"):
            if Path(item["path"]).name in files:
                fetch.fetch((folder, item))


def exposed(rows):
    return {
        (int(r["A"]), int(r["B"]), float(r["t"])): str(r["y"])
        for r in rows
        if int(r["cue"])
    }


def analyze_one(path, ref, log):
    x = acoustic.decode(path)
    b = forecast.select(acoustic.detect(x))
    duration = len(x) / acoustic.FS
    original, tracks, counts = forecast.analyze(b, duration)
    for key in (
        "trains",
        "starts",
        "active_pairs",
        "unstable_B",
        "old_or_locked",
        "close",
        "echo_risk",
        "leading_copy",
    ):
        assert counts[key] == int(ref[key]), (path.name, key)
    assert len(b) == int(ref["physical"]) and len(original) == int(ref["opportunities"])
    first = exposed(original)
    assert len(first) == int(ref["exposed"])
    if ref["calibrated"] == "1":
        assert first == exposed([r for r in log if r["file"] == path.name])
    # Each detector peak belongs to at most one track. This identifies calls made at cue events.
    flags = {k: forecast.states(v) for k, v in tracks.items()}
    cue = {
        t: int(flag == 2)
        for k, v in tracks.items()
        for t, flag in zip(v[:, 0], flags[k], strict=True)
    }
    assert len(cue) == sum(map(len, tracks.values()))
    lag = Counter()
    lock = forecast.copy_lock

    def count(a, b):
        rejected = lock(a, b)
        if cue[a[-1]]:
            lag["calls"] += 1
            lag["rejected"] += int(rejected)
        return rejected

    with patch.object(forecast, "copy_lock", count):
        check = forecast.eligible(tracks, flags, Counter())
        assert [(r["t"], r["A"], r["B"]) for r in original] == [
            (r["t"], r["A"], r["B"]) for r in check
        ]
    az = counts["echo_risk"] - lag["rejected"]
    assert az >= 0
    with patch.object(forecast, "copy_lock", lambda a, b: False):
        new = exposed(forecast.analyze(b, duration)[0])
    assert all(first[k] == new[k] for k in first.keys() & new.keys())
    print(
        path.stem,
        "cal",
        ref["calibrated"],
        "angle",
        az,
        "checked",
        lag["calls"],
        "blocked",
        lag["rejected"],
        "before",
        first,
        "after",
        new,
        flush=True,
    )
    return first, new


def main(folder):
    root = HERE / "results"
    clips = read_rows(root / "test-clips.csv")
    log = [r for r in read_rows(root / "decisions.csv") if r["split"] == "test"]
    files = {r["file"] for r in clips if int(r["echo_risk"])}
    assert len(files) == 7 and len(clips) == 72
    load(folder, files)
    change = Counter()
    for r in clips:
        name = r["file"]
        if name not in files:
            assert r["calibrated"] == "1" or int(r["exposed"]) == 0
            continue
        old, new = analyze_one(folder / name, r, log)
        if r["calibrated"] == "1":
            change[r["date"]] += sum(new[k] != "?" for k in new.keys() - old.keys())
    print(
        "calibrated known additions",
        sum(change.values()),
        "by affected date",
        dict(change),
    )
    print(
        "delete one",
        sorted(
            {
                sum(change.values()) - change[r["date"]]
                for r in clips
                if r["calibrated"] == "1"
            }
        ),
    )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
