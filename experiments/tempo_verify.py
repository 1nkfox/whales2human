"""Independent T02 recount. Requires NumPy; no imports from tempo_forecast.py.

Start with each role-2 cue rather than each role-1 target. Verify the event
manifest and predictions from tempo_forecast.py --events using least squares
on a ridge-augmented design (not normal equations or custom elimination).
"""
import argparse
import csv
import hashlib
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

TAGS = dict(zip(
    ("sw106a", "sw114a", "sw119a", "sw061b", "sw078a", "sw085a", "sw090a"),
    ("2014-04-16", "2014-04-24", "2014-04-29", "2015-03-02",
     "2015-03-19", "2015-03-26", "2015-03-31"),
))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dialogues", type=Path, required=True)
    parser.add_argument("--events", type=Path, required=True)
    args = parser.parse_args()
    assert hashlib.sha256(args.dialogues.read_bytes()).hexdigest() == (
        "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
    )
    recordings, onsets = defaultdict(list), defaultdict(list)
    with args.dialogues.open(newline="", encoding="utf-8-sig") as f:
        for number, r in enumerate(csv.DictReader(f), 2):
            name = r["REC"]
            if name[:6] not in TAGS:
                continue
            n = int(r["nClicks"])
            gaps = np.array([float(r[f"ICI{k}"]) for k in range(1, n)])
            assert np.all(np.isfinite(gaps)) and np.all(gaps > 0)
            t = float(r["TsTo"])
            recordings[name].append(dict(row=number, role=int(r["Whale"]), t=t,
                                         n=n, end=t+gaps.sum(),
                                         span=gaps[:4].sum()))
            onsets[name[:6]].append((t, name))
    # Independent duplicate screen across fragments of the same chosen tag.
    for seq in onsets.values():
        seq.sort()
        for i, (time, rec) in enumerate(seq):
            for t, other in seq[i+1:]:
                if t-time > .002:
                    break
                assert other == rec, "Cross-REC starts within 2 ms; review duplicates"
    selected = {}
    cue_coverage = Counter()
    for rec, calls in recordings.items():
        calls.sort(key=lambda c: (c["t"], c["row"]))
        for i, a in enumerate(calls):
            if a["role"] == 2 and a["n"] >= 5:
                cue_coverage["role2_five"] += 1
                if i == len(calls)-1:
                    cue_coverage["no_next_annotation"] += 1
                else:
                    following = calls[i+1]
                    margin = following["t"] - a["t"] - a["span"]
                    key = ("next_not_wearer" if following["role"] != 1 else
                           "short_target" if following["n"] < 5 else
                           "too_early" if margin < .25 else
                           "too_late" if margin > 10 else "passes_sequence_time")
                    cue_coverage[key] += 1
        for i, a in enumerate(calls[:-1]):
            b = calls[i+1]
            if (a["role"], b["role"]) != (2, 1) or min(a["n"], b["n"]) < 5:
                continue
            end5 = a["t"]+a["span"]
            if not .25 <= b["t"]-end5 <= 10:
                continue
            if sum(c["t"] == a["t"] for c in calls) != 1:
                continue
            if sum(c["t"] == b["t"] for c in calls) != 1:
                continue
            past = calls[:i]
            own = [c for c in reversed(past) if c["role"] == 1][:2]
            other = next((c for c in reversed(past) if c["role"] == 2), None)
            if len(own) != 2 or other is None:
                continue
            h = own+[other]
            if any(c["n"] < 5 or c["end"] >= a["t"] or
                   not 0 < a["t"]-c["t"] <= 60 or
                   sum(d["t"] == c["t"] for d in past) != 1 for c in h):
                continue
            if any(c["t"] <= end5 <= c["end"] for c in past):
                continue
            x = np.log([own[0]["span"], own[1]["span"], other["span"]]).tolist()
            x.extend(np.log1p([
                end5-own[0]["t"], own[0]["t"]-own[1]["t"], end5-other["t"],
                sum(a["t"]-30 <= c["t"] < a["t"] for c in past),
            ]).tolist())
            x.append(np.log(a["span"]))
            selected[b["row"]] = (TAGS[rec[:6]], a["row"], own[1]["row"],
                                  own[0]["row"], other["row"], x, np.log(b["span"]))
    with args.events.open(newline="") as f:
        events = {int(r["target"]): r for r in csv.DictReader(f)}
    assert set(events) == set(selected), (set(events)-set(selected), set(selected)-set(events))
    dates = sorted({v[0] for v in selected.values()})
    scores = defaultdict(list)
    for day in dates:
        train = [v for v in selected.values() if v[0] != day]
        for cols, model in [(7, "baseline"), (8, "enhanced")]:
            x = np.array([v[5][:cols] for v in train])
            y = np.array([v[6] for v in train])
            mu, sd = x.mean(axis=0), x.std(axis=0)
            sd[sd == 0] = 1
            z = (x-mu)/sd
            coef, *_ = np.linalg.lstsq(np.vstack((z, np.eye(cols))),
                                      np.r_[y-y.mean(), np.zeros(cols)], rcond=None)
            for key, v in selected.items():
                if v[0] != day:
                    continue
                ref = events[key]
                assert (ref["date"], *(int(ref[k]) for k in (
                    "cue", "prior0", "prior1", "prior_other"))) == v[:5]
                pred = y.mean()+((np.array(v[5][:cols])-mu)/sd) @ coef
                assert abs(pred-float(ref[model])) < 1e-9
                assert abs(v[6]-float(ref["y"])) < 1e-9
                assert abs(v[5][0]-float(ref["persistence"])) < 1e-9
                scores[(day, model)].append((pred-v[6])**2)
    print(f"Independently reconstructed {len(selected)} events on {len(dates)} dates; "
          "all row locators and both sets of held-date predictions agree to 1e-9.")
    print("No selected-tag onsets within 2 ms across distinct REC groups.")
    print("Cue-first coverage (conditional on annotations):", dict(cue_coverage))
    for model in ("baseline", "enhanced"):
        print(model, f"{np.sqrt(np.mean([np.mean(scores[day, model]) for day in dates])):.6f}")


if __name__ == "__main__":
    main()
