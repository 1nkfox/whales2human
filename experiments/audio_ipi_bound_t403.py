"""How sensitive is T-403 (size and reply) to the non-focal table-IPI error profile?

Imports experiments/size_reply.py from the checkout (merged on main) unchanged,
perturbs the IPI of non-wearer codas after loading (table -> plausible truth:
with probability RATE, half of errors are doubled, the rest divided by
U(0.64, 0.91), matching the adjudicated S19A non-focal profile), rebuilds the
cases with T-403's own functions and reports the development counts
(larger / smaller, replies) and the pooled risk difference.

    python -I experiments/audio_ipi_bound_t403.py --data "$D" [--draws 200]
"""
import argparse
import random
import sys
from collections import defaultdict
from fractions import Fraction


def counts(sr, codas, tagdate):
    streams = defaultdict(list)
    for c in codas:
        streams[c.tag, c.rec].append(c)
    cases = []
    for k in sorted(streams):
        for e in sr.build(streams[k]):
            e["date"] = tagdate[e["c"].tag]
            cases.append(e)
    dev = [c for c in cases if not c["reason"] and c["date"] in sr.DEV and c["y"] is not None]
    L = [c for c in dev if c["big"]]
    S = [c for c in dev if not c["big"]]
    return len(L), sum(c["y"] for c in L), len(S), sum(c["y"] for c in S)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--code", default=str(__import__("pathlib").Path(__file__).resolve().parent))
    ap.add_argument("--data", required=True)
    ap.add_argument("--draws", type=int, default=200)
    ap.add_argument("--rate", type=float, default=0.225, help="non-wearer table error rate (S19A census estimate)")
    a = ap.parse_args()
    sys.path.insert(0, a.code)
    import size_reply as sr
    sr.IPI_MODE = "grid"
    codas, tagdate = sr.load(a.data)
    sr.flag_duplicates(codas, tagdate)   # timing only, independent of IPI
    base = {id(c): c.ipi for c in codas}
    nL, kL, nS, kS = counts(sr, codas, tagdate)
    print(f"published rule: larger {kL}/{nL} ({kL / nL:.3f}) vs smaller {kS}/{nS} ({kS / nS:.3f}); "
          f"difference {kL / nL - kS / nS:+.3f}")
    rng = random.Random(20261221)
    res = []
    for _ in range(a.draws):
        for c in codas:
            v = base[id(c)]
            if c.focal == 0 and v is not None and rng.random() < a.rate:
                v = v * 2 if rng.random() < 0.5 else Fraction(v) / Fraction(rng.uniform(0.64, 0.91)).limit_denominator(1000)
            c.ipi = v
        res.append(counts(sr, codas, tagdate))
    for c in codas:
        c.ipi = base[id(c)]
    diffs = sorted(kl / nl - ks / ns for nl, kl, ns, ks in res if nl and ns)
    nls = sorted(r[0] for r in res)
    print(f"perturbed non-wearer IPIs (rate {a.rate}, {a.draws} draws): larger n median {nls[len(nls) // 2]} "
          f"(range {nls[0]}-{nls[-1]}); reply-rate difference larger minus smaller median "
          f"{diffs[len(diffs) // 2]:+.3f} (2.5-97.5 % {diffs[int(.025 * len(diffs))]:+.3f} to "
          f"{diffs[int(.975 * len(diffs)) - 1]:+.3f}); draws with difference > 0: {sum(d > 0 for d in diffs)}")


if __name__ == "__main__":
    main()
