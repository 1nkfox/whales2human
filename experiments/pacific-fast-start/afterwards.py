#!/usr/bin/env python3
"""Checks thought of after the counts, so none of them has a vote. From the tables alone, needs no packages.

    python3 -I afterwards.py DIRECTORY
"""
import csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score as one, surface_score as two

SOUND, STEEP = 1500.0, 1.0            # m/s; ms of echo delay per s, about 0.75 m/s for a whale straight above


def main(d):
    read = lambda f: list(csv.DictReader(open(os.path.join(d, f)))) if os.path.exists(os.path.join(d, f)) else []; M = [r for r in read("minutes.csv") if one.num(r["z"]) >= 7]; delay = lambda r: float(r["delay_ms"]); v = lambda r: float(r["v"])

    print("1. Does the reader see real dives? Ordinary clicking, the strongest line of a minute, by echo delay:")
    for lo, hi in ((30, 100), (100, 200), (200, 400), (400, 600), (600, 1200)):
        q = [v(r) for r in M if lo <= delay(r) < hi]; print(f"  {lo:4d} to {hi:4d} ms: {len(q):4d} minutes, sinking {sum(x >= one.DEEPER for x in q):3d}, rising {sum(x <= -one.DEEPER for x in q):3d}; steeply ({STEEP:g} ms/s or more) sinking {sum(x >= STEEP for x in q):2d}, rising {sum(x <= -STEEP for x in q):2d}")

    print("\n2. Are they echoes off the surface? None can come later than the way up from the seabed and back takes (5% allowed):")
    deep = {r["recorder"]: max(float(x) for x in r["recorder_m"].split()) for r in read("effort.csv") if r["recorder_m"].split()}; T = {}
    for rec, m in deep.items():
        end = 2e3 * m / SOUND * 1.05; q = [delay(r) > end for r in M if r["recorder"] == rec]
        if end < 1200 and q: T[rec] = sum(q), len(q), (1200 - end) / 1170, m
    late, n = sum(q[0] for q in T.values()), sum(q[1] for q in T.values()); most = sorted(T, key=lambda r: -T[r][0])[:4]
    print(f"  {len(T)} recorders where that limit lies in the range we search: {late} of {n} strong lines come later ({late / n:.0%}), and {sum(q[1] * q[2] for q in T.values()) / n:.0%} of the delays searched do")
    print("  most of them at " + ", ".join(f"{r} ({T[r][0]} of {T[r][1]}, {T[r][3]:.0f} m by its header)" for r in most))

    S = [r for r in read("calls.csv") if one.readable(r) and int(r["near"]) >= one.BOUT]; print("\n3. The first test with echoes from part of the range only (fast, slower going down):")
    for lo, hi in ((30, 1200), (36, 1200), (60, 1200), (36, 300), (60, 300), (300, 1200)):
        F = one.firsts(one.encounters([r for r in S if lo <= float(r["after_delay_ms"]) <= hi])); a, n, c, m = one.table(F); print(f"  {lo:4d} to {hi:4d} ms: {a} of {n}, {c} of {m}. {one.verdict(a, n, c, m)[0]}")

    if not os.path.exists(os.path.join(d, "surface_looks.csv")): return
    T = two.planned(two.votes(two.encounters(d)[0]), two.looked(d)); (a, n, au, _), (c, m, cu, _) = T[True], T[False]
    print("\n4. False lines pull the ratio of the second test towards 1. If the tie were as on the tags (98% and 17% going down), the reader found every dive alike, and false lines were as many as:")
    for name, f in (("none", 0.0), ("the callers seen coming up, all of them false", (au + cu) / (n + m))):
        D = max(0.0, (c / m - f) / .17); want = .98 * D + f; p = sum(one.math.comb(n, k) * want ** k * (1 - want) ** (n - k) for k in range(a + 1)) if want < 1 else 0.0
        print(f"  {name} ({f:.1%}): the {c} of {m} slower callers mean that the reader finds {D:.0%} of the dives, so {want * n:.0f} of the {n} fast callers should be seen going down. Seen: {a}. Chance of that few or fewer {p:.2g}")


if __name__ == "__main__":
    main(sys.argv[1])
