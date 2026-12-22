"""Three looks added after the score of human_control.py, not in its plan.

    python -I experiments/human_control_after.py penalty RETAG AMI [FIRST DRAWS]
    python -I experiments/human_control_after.py labels|strangers RETAG AMI [FIRST DRAWS]
    python -I experiments/human_control_after.py states RETAG AMI
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import human_control as hc  # noqa: E402

job, retag, ami = sys.argv[1:4]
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
    v = np.array([odds(draw(i)[0]) for i in range(40)])
    s = np.array([odds(draw(i, True)[0]) for i in range(40)])
    for who, a in (("people", v), ("strangers", s)):
        q = np.quantile(a, [.05, .5, .95], axis=0).round(2)
        print(who.ljust(9), {k: "%.2f (%.2f to %.2f)" % (q[1, j], q[0, j], q[2, j]) for j, k in enumerate(names)})
