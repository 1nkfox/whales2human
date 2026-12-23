"""Independent aggregate recount for task_self_history.py; never emits text."""
import argparse
import csv
import hashlib
import itertools
import math
import re
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict

import numpy as np

SHA = "d6126b417d111233806c6319b0c3fbddf58fa0ccb9c80405ba87f760b9504416"


def sequence_bounds(blob):
    """Independent timing-only scan; return no words or labels."""
    seq = []
    root = ET.fromstring(blob)
    for node in list(root):
        if node.tag.rsplit("}", 1)[-1] not in {"tu", "w"}:
            continue
        if node.attrib.get("punc") == "true" or node.attrib.get("c") in {".", "CD"}:
            continue
        try:
            left = float(node.attrib.get("starttime", node.attrib.get("start")))
            right = float(node.attrib.get("endtime", node.attrib.get("end")))
        except (TypeError, ValueError):
            continue
        if right < left or not re.search("[a-z]", (node.text or "").lower()):
            continue
        if seq and left - seq[-1][1] < 0.5:
            seq[-1][1] = max(seq[-1][1], right)
        else:
            seq.append([left, right])
    return seq


def recount_groups(path):
    groups = defaultdict(lambda: defaultdict(dict))
    with zipfile.ZipFile(path) as zf:
        members = (m for m in zf.namelist() if m.lower().endswith(".xml") and m.split("/")[-2:-1] == ["timed-units"])
        for member in members:
            stem = member.rsplit("/", 1)[-1].rsplit(".", 1)[0].split(".")
            if len(stem) < 2:
                continue
            conv, speaker = stem[:2]
            bounds = sequence_bounds(zf.read(member))
            if len(bounds) >= 20:
                groups[conv[:4]][conv][speaker] = bounds
    names = sorted(groups)
    rows = []
    for held in names:
        events = history8 = old_a = 0
        for _, speakers in groups[held].items():
            sides = sorted(speakers)
            if len(sides) != 2:
                continue
            for bname, aname in ((sides[0], sides[1]), (sides[1], sides[0])):
                own, other = speakers[bname], speakers[aname]
                ends = [r[1] for r in other]
                for i in range(1, len(own)):
                    previous, target = own[i - 1][1], own[i][0]
                    j = 0
                    while j < len(ends) and ends[j] < target:
                        j += 1
                    cue = j - 1
                    if not (0 < target - previous <= 30.0 and cue >= 0 and ends[cue] > previous):
                        continue
                    old_idx = 0
                    while old_idx < len(ends) and ends[old_idx] <= previous:
                        old_idx += 1
                    events += 1
                    history8 += int(i >= 8)
                    old_a += int(old_idx > 0)
        rows.append((events, history8, old_a))
    return names, rows, sum(len(ds) for ds in groups.values())


def exact_signflip(values):
    observed = abs(sum(values) / len(values))
    hit = 0
    for signs in itertools.product((-1.0, 1.0), repeat=len(values)):
        statistic = abs(sum(s * v for s, v in zip(signs, values)) / len(values))
        if statistic >= observed - 1e-15:
            hit += 1
    return hit / (2 ** len(values))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scores", required=True)
    ap.add_argument("--archive", required=True)
    ap.add_argument("--bootstrap", type=int, default=100000)
    ap.add_argument("--seed", type=int, default=1533084)
    args = ap.parse_args()
    if hashlib.sha256(open(args.archive, "rb").read()).hexdigest() != SHA:
        raise SystemExit("archive checksum mismatch")
    names, recount, dialogue_count = recount_groups(args.archive)
    with open(args.scores, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len(names) != 16 or len(rows) != 16 or dialogue_count != 128:
        raise SystemExit("expected 16 distinct participant groups and score folds")
    event_counts, h8_counts, old_counts = [], [], []
    losses = [[], [], []]
    for i, (raw, checked) in enumerate(zip(rows, recount)):
        if int(raw["fold"]) != i:
            raise SystemExit("fold index mismatch")
        got = tuple(int(raw[k]) for k in ("events", "history8_available", "older_A_available"))
        if got != checked:
            raise SystemExit("independent event/feature availability recount mismatch")
        event_counts.append(got[0]); h8_counts.append(got[1]); old_counts.append(got[2])
        losses[0].append(float(raw["short_loss"]))
        losses[1].append(float(raw["long_loss"]))
        losses[2].append(float(raw["long_plus_cue_loss"]))
    gain_self = np.asarray(losses[0]) - np.asarray(losses[1])
    gain_cue = np.asarray(losses[1]) - np.asarray(losses[2])
    p = exact_signflip(gain_cue.tolist())
    rng = np.random.default_rng(args.seed)
    draws = rng.integers(0, 16, size=(args.bootstrap, 16))
    boot = gain_cue[draws].mean(axis=1)
    lo, hi = np.quantile(boot, [0.025, 0.975])
    print("independent_groups=%d dialogues=%d events=%d history8_available=%d older_A_available=%d" % (len(names), dialogue_count, sum(event_counts), sum(h8_counts), sum(old_counts)))
    print("short_loss=%.9f long_loss=%.9f plus_cue_loss=%.9f" % (np.mean(losses[0]), np.mean(losses[1]), np.mean(losses[2])))
    print("self_history_gain=%.9f cue_gain=%.9f exact_signflip_p=%.9f bootstrap95=[%.9f,%.9f]" % (gain_self.mean(), gain_cue.mean(), p, lo, hi))
    print("fold_cue_gains=" + ",".join("%.9f" % x for x in gain_cue))


if __name__ == "__main__":
    main()
