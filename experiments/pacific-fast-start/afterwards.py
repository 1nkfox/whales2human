#!/usr/bin/env python3
"""Checks thought of after the counts, so none of them has a vote. From the tables alone, needs no packages.

    python3 -I afterwards.py DIRECTORY
"""
import csv, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score as one

SOUND, STEEP = 1500.0, 1.0            # m/s; ms of echo delay per s, about 0.75 m/s for a whale straight above
FAST = 0.5                            # ms/s: the second bounce of a whale at the surface changes that fast only if it swims 1.9 m/s or more


def away(ms, deep):
    """Nearest whale at the surface, in km, whose second bounce comes as early as this. The microphone hangs 10 m above the seabed."""
    a, b = 0.0, 1e6
    for _ in range(60): c = (a + b) / 2; a, b = (c, b) if math.hypot(c, 3 * deep - 10) - math.hypot(c, deep - 10) > ms * SOUND / 1e3 else (a, c)
    return a / 1e3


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

    H, A = deep, {(r["file"], r["at_s"]): r for r in read("angle.csv")}
    if not A: return
    def deep(r):                                              # angle.py: the second bounce would come later, or a whale at the surface would have to swim 1.9 m/s or more
        q = A.get((r["file"], r["at_s"]), {}); return abs(float(r["after_v"])) >= FAST or one.num(q.get("second_bounce_ms", "")) >= 1.15 * float(r["after_delay_ms"])
    late = lambda r: float(r["after_delay_ms"]) > 300; F = one.firsts(one.encounters(S)); print("\n4. Could a late echo have touched the seabed first (angle.py)? Calls that vote and have an echo later than 300 ms:")
    for k, name in ((True, "fast start"), (False, "slower start")): q = [r for r in F[k] if late(r)]; print(f"  {name}: {len(q)}, surely deep {sum(deep(r) for r in q)}, with a sinking echo at 8 to 200 ms {sum(one.num(A[r['file'], r['at_s']]['sinking_z']) >= 5.5 for r in q)}")
    F = one.firsts(one.encounters([r for r in S if not late(r) or deep(r)])); a, n, c, m = one.table(F); print(f"  the first test without the others: {a} of {n}, {c} of {m}. {one.verdict(a, n, c, m)[0]}")
    far = lambda r: away(float(r["after_delay_ms"]), H[r["recorder"]]); q = sorted((far(r), r["recorder"]) for k in F for r in F[k] if not late(r) and r["recorder"] in H)
    F = one.firsts(one.encounters([r for r in S if (not late(r) or deep(r)) and float(r["after_delay_ms"]) >= 60])); a, n, c, m = one.table(F); print(f"  and without echoes earlier than 60 ms: {a} of {n}, {c} of {m}. {one.verdict(a, n, c, m)[0]}")
    print(f"  an echo up to 300 ms can be a second bounce only if a whale at the surface is far away, for these {len(q)} callers at least " + ", ".join(f"{x:.1f} ({r})" for x, r in q[:4]) + " km and more")
    F = one.firsts(one.encounters([r for r in S if deep(r) or not late(r) and r["recorder"] in H and far(r) >= 3])); a, n, c, m = one.table(F); print(f"  only callers that are surely deep or for whom it would be 3 km or more: {a} of {n}, {c} of {m}. {one.verdict(a, n, c, m)[0]}")


if __name__ == "__main__":
    main(sys.argv[1])
