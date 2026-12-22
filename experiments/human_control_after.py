"""Looks added after the score of human_control.py, not in its plan.

    python -I experiments/human_control_after.py penalty RETAG AMI [FIRST DRAWS]
    python -I experiments/human_control_after.py labels|strangers RETAG AMI [FIRST DRAWS]
    python -I experiments/human_control_after.py states RETAG AMI
    python -I experiments/human_control_after.py credits RETAG AMI [FIRST DRAWS]
    python -I experiments/human_control_after.py compare SCORES

`credits` leaves out the codas that the source credits to both wearers of a
date, and cuts the people to the smaller size that remains. `compare` reads
human_control_scores.csv and sets the whales against the people.
"""
import csv
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import human_control as hc  # noqa: E402



def compare(path):
    rows = [r for r in csv.DictReader(open(path, encoding="utf-8")) if r["test"] in ("when omnibus", "when timing")]
    for whale, human, gaps in (("whales", "people", [73, 23, 98, 376, 88, 176, 157]),
                               ("whales, no double credits", "people, cut to 915 gaps",
                                [73, 23, 34, 376, 88, 176, 145])):
        g = np.array(gaps, float)
        views = {"mean of dates": g > 0, "weighted by gaps": g, "weighted, without the 23-gap date": g * (g != 23)}
        for test in ("when omnibus", "when timing"):
            v = {who: np.array([[float(x) for x in r["by_date"].split()] for r in rows
                                if r["run"] == who and r["test"] == test]) for who in (whale, human)}
            for name, w in views.items():
                a, b = (v[k] @ w / w.sum() for k in (whale, human))
                print("%-26s %-12s %-34s whales %+.3f | people min %+.3f median %+.3f, at or below whales %d of %d"
                      % (whale, test[5:], name, a[0], b.min(), np.median(b), (b <= a[0]).sum(), len(b)))


if sys.argv[1] == "compare":
    compare(sys.argv[2])
    sys.exit()
job, retag, ami = sys.argv[1:4]


def single_credit(path):
    """The whale recordings without codas credited to both wearers of a date:
    same click count, every gap within 2 ms, wearer on two different tags."""
    own = {}
    for r in csv.DictReader(open(path, encoding="utf-8")):
        if r["Tag"] in hc.DAYS and r["Focal"] == "1.0":
            n = int(float(r["nClicks"]))
            g = np.array([float(r["ICI%d" % k]) for k in range(1, min(n, 41))])
            own.setdefault((hc.DAYS[r["Tag"]], n), []).append((r["Tag"], r["REC"], float(r["TsTo"]), g))
    bad = set()
    for v in own.values():
        for i, a in enumerate(v):
            for b in v[i + 1:]:
                if a[0] != b[0] and len(a[3]) and np.abs(a[3] - b[3]).max() < 0.002:
                    bad |= {a[1:3], b[1:3]}
    recs = hc.whale_recordings(path)
    keys = []                          # whale_recordings keeps first-seen order
    for r in csv.DictReader(open(path, encoding="utf-8")):
        if r["Tag"] in hc.DAYS and r["Focal"] in ("0.0", "1.0") and (r["Tag"], r["REC"]) not in keys:
            keys.append((r["Tag"], r["REC"]))
    for (_, name), r in zip(keys, recs):
        r["own"] = [e for e in r["own"] if (name, e[0]) not in bad]
    return recs, len(bad)


whales = hc.whale_recordings(retag)
shape, big = hc.whale_shape(whales)
people = hc.meetings(ami, hc.SCORED, 0.5)


def draw(i, strange=False):
    rng = np.random.default_rng([2026, 12, 22, 1, i])
    return hc.human_sample(people, shape, rng, 1, strange), rng


if job == "penalty":
    first, n = (int(x) for x in sys.argv[4:6])
    for lam in (10.0, 100.0, 1000.0):
        hc.RIDGE = lam
        if first == 0:
            out = hc.one(whales, ["whale classes"], 0, None, 1, big)["what whale classes"]
            print(json.dumps(dict(lam=lam, draw="whales", size=[out[0], out[3], out[2]])), flush=True)
        for i in range(first, first + n):
            recs, rng = draw(i)
            o = hc.one(recs, ["size", "act"], 39, rng, 1, big)
            print(json.dumps(dict(lam=lam, draw=i, size=o["what size"], act=o["what act"])), flush=True)
elif job in ("labels", "strangers"):
    # Give a share of runs to the wrong voice, as may happen on a whale tag.
    first, n = (int(x) for x in sys.argv[4:6])
    for bad in (0.1, 0.25):
        for i in range(first, first + n):
            recs, rng = draw(i, job == "strangers")
            for r in recs:
                own = [(e, rng.random() < bad) for e in r["own"]]
                oth = [(e, rng.random() < bad) for e in r["other"]]
                r["own"] = sorted([e for e, b in own if not b] + [e for e, b in oth if b])
                r["other"] = sorted([e for e, b in oth if not b] + [e for e, b in own if b])
            o = hc.one(recs, ["when"], 19, rng, 1, big)
            print(json.dumps(dict(bad=bad, draw=i, **o)), flush=True)
elif job == "credits":
    whales, n = single_credit(retag)
    shape, big = hc.whale_shape(whales)
    first, many = (int(x) for x in sys.argv[4:6])
    if first == 0:
        o = hc.one(whales, ["when", "whale classes"], 200, np.random.default_rng(1), 1, big)
        print(json.dumps(dict(draw="whales", rows=n, gaps=[sum(d) for d in shape], **o)), flush=True)
    for i in range(first, first + many):
        recs, rng = draw(i)
        print(json.dumps(dict(draw=i, **hc.one(recs, ["when"], 0, rng, 1, big))), flush=True)
else:
    # Odds of an own start in the next 0.25 s, by what the other voice is doing,
    # against the same model's odds when it has been silent for 8 s or more.
    names = ["speaking now", "ended 0-1 s ago", "1-2 s", "2-4 s", "4-8 s"]

    def odds(recs):
        H, X, y, gid, t, rid, days = hc.when_own(recs)
        Z = np.empty((len(t), 9))
        for ri in np.unique(rid):
            Z[rid == ri] = hc.when_other(hc.arr(recs[ri]["other"]), t[rid == ri])
        M = np.hstack([X, Z[:, :7]])
        every, warm = np.ones(len(y), bool), {}
        hc.fit_bits_binary(H, M, y, every, every, warm, 0)
        return np.exp(warm[0][-5:] / M.std(0)[-5:])
    print("whales   ", dict(zip(names, odds(whales).round(2).tolist())))
    print("whales, no double credits", dict(zip(names, odds(single_credit(retag)[0]).round(2).tolist())))
    near = [dict(r, other=[e for e in r["other"] if not r["own"] or
                           min(abs(e[0] - o[0]) for o in r["own"]) >= 0.5]) for r in whales]
    print("whales, no near starts", dict(zip(names, odds(near).round(2).tolist())), flush=True)
    v = np.array([odds(draw(i)[0]) for i in range(40)])
    s = np.array([odds(draw(i, True)[0]) for i in range(40)])
    for who, a in (("people", v), ("strangers", s)):
        q = np.quantile(a, [.05, .5, .95], axis=0).round(2)
        print(who.ljust(9), {k: "%.2f (%.2f to %.2f)" % (q[1, j], q[0, j], q[2, j]) for j, k in enumerate(names)})
