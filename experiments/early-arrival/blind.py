"""Make a local blind pass over a whole tag recording. Never write audio to Git."""

import argparse
import csv
import hashlib
import json
from pathlib import Path
import secrets
import sys
import wave
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cohorts import checked, manifest, P
from acoustics import decode

NOTE = """# Independent listening and marking

One anonymized recording, in randomized order. Wear headphones in a quiet room.
Do not play sound to animals. Keep all materials local.
No cue type, number of candidate locations or time hints are provided.

* Each file contains 12 seconds, with context at both ends. Record a train only if
  it begins from 2.000 s inclusive to 10.000 s exclusive in this file. A train
  continuing beyond that boundary may use the trailing context. Mark uncertain
  cases as uncertain. Do not force individual identities.
* In marks.csv enter one row per train. Fields are the item, your local train ID,
  confidence (clear or uncertain), and ascending click times in seconds since the
  start of the file, separated by spaces. Include doubtful sounds separately. Use
  the waveform and a spectrogram at original sample rate, not just playback.
* In review.csv complete every status with reviewed, none or unusable. Mark none
  only after checking the entire central interval. Optional comments may record
  clipping, echoes, a possible continuation or a competing assignment.
* Finish independently. Seal both tables before opening another person's answers
  or comparing to the original annotations. The coordinator keeps the time key.
  No field data or individual time tables may be uploaded as part of the study.
"""


def filehash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def slices(audio, rate):
    n = 8 * rate
    items = []
    for j in range(0, len(audio), n):
        lo, hi = max(0, j - 2 * rate), min(len(audio), j + 10 * rate)
        dst = np.zeros(12 * rate, dtype="<i2")
        start = lo - j + 2 * rate
        dst[start : start + hi - lo] = audio[lo:hi]
        items.append((j, min(n, len(audio) - j), dst))
    return items


def prepare(root, dest, recording):
    if dest.is_relative_to(P.parent) or dest.is_relative_to(root):
        raise ValueError(
            "Use a fresh private directory outside the repository and input collection"
        )
    name = "S04/" + recording + ".flac"
    hashes = manifest("may-audio.sha256")
    hashes.update(manifest("third-pulse-views.sha256"))
    original = checked(root / name, hashes[name])
    fs, x = decode(original)
    assert fs == 60000
    pcm = np.rint(x * 32768).astype("<i2")
    assert np.array_equal(pcm.astype(float) / 32768, x)
    dest.mkdir(mode=0o700, exist_ok=False)
    key = dest / "coordinator"
    key.mkdir(mode=0o700)
    for pass_id in ["R1", "R2"]:
        d = dest / pass_id
        d.mkdir(mode=0o700)
        (d / "INSTRUCTIONS.md").write_text(NOTE)
        items = slices(pcm, fs)
        secrets.SystemRandom().shuffle(items)
        k = {}
        for j, (pos, n, y) in enumerate(items, 1):
            tag = f"{pass_id}-{j:02d}"
            f = d / (tag + ".wav")
            with wave.open(str(f), "wb") as w:
                w.setparams((1, 2, fs, 0, "NONE", "not compressed"))
                w.writeframes(y.tobytes())
            k[tag] = [pos, n, filehash(f)]
        with (d / "marks.csv").open("w", newline="") as out:
            csv.writer(out).writerow(["item", "train", "confidence", "clicks_s"])
        with (d / "review.csv").open("w", newline="") as out:
            w = csv.writer(out)
            w.writerow(["item", "status", "notes"])
            w.writerows((i, "", "") for i in k)
        (key / (pass_id + ".json")).write_text(json.dumps(k, indent=2) + "\n")
        cursor = 0
        for tag, (pos, n, sha) in sorted(k.items(), key=lambda z: z[1][0]):
            assert pos == cursor and filehash(d / (tag + ".wav")) == sha
            with wave.open(str(d / (tag + ".wav")), "rb") as w:
                assert w.getnframes() == 12 * fs and w.getframerate() == fs
                w.setpos(2 * fs)
                assert w.readframes(n) == pcm[pos : pos + n].tobytes()
            cursor += n
        assert cursor == len(x)
        print(pass_id, len(k), "files,", cursor, "central samples checked")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("root", type=Path)
    cli.add_argument("dest", type=Path)
    cli.add_argument(
        "--recording",
        choices=["sw140b_Coda_19", "sw143a_Coda_2"],
        default="sw140b_Coda_19",
    )
    args = cli.parse_args()
    prepare(args.root.resolve(), args.dest.resolve(), args.recording)
