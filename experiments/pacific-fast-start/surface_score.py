#!/usr/bin/env python3
"""Counts of the second test, from surface.csv, surface_looks.csv and the tables of the first test. Needs no packages.

    python3 -I surface_score.py DIRECTORY            the result
    python3 -I surface_score.py DIRECTORY --count    how many callers can be scored, not which way they went
"""
import csv, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score as one

Z, CLICKS, REACH = 5.5, 20, 20.0      # score of a moving line, loud clicks in the next minute, s that they span
TAGS, WORSE = 5.8, 1.3                # on the tags fast calls are made 5.8 times as often on the way down; faint dives are found 1.3 times as often after slower calls (surface_planted.txt)
KINDS = ((True, "fast start"), (False, "slower start"))


def way(r, z=Z, v=0.0):
    """1 the caller goes down, -1 it comes up, 0 no movement seen."""
    d, u = one.num(r["down_z"]), one.num(r["up_z"]); k = 1 if d >= z and d >= u else -1 if u >= z else 0
    return k if not k or abs(one.num(r["down_v" if k > 0 else "up_v"])) >= v else 0


def ratio(a, n, c, m):
    """95% limits of (a of n) over (c of m), by the score test (Koopman 1984)."""
    if not a + c: return 0.0, math.inf
    def z(f):                                                # the two shares under a true ratio f
        A, B, C = (n + m) * f, -(f * (n + c) + a + m), a + c; q = (-B - math.sqrt(max(B * B - 4 * A * C, 0))) / (2 * A); p = min(f * q, 1 - 1e-12)
        s = p * (1 - p) / n + f * f * q * (1 - q) / m; return (a / n - f * c / m) / math.sqrt(s) if s > 0 else 0.0
    def cross(want, lo, hi):
        for _ in range(200):
            f = math.sqrt(lo * hi); lo, hi = (f, hi) if z(f) > want else (lo, f)
        return f
    return (cross(1.959964, 1e-6, 1e6) if a else 0.0), (cross(-1.959964, 1e-6, 1e6) if c else math.inf)


def share(R, **k): return sum(way(r, **k) > 0 for r in R), sum(way(r, **k) < 0 for r in R), len(R)


def line(name, F, S, **k):
    (a, au, n), (c, cu, m) = share(F, **k), share(S, **k)
    if not n or not m: return f"  {name:44s} fast {a} of {n}, slower {c} of {m}"
    lo, hi = ratio(a, n, c, m); r = (a / n) / (c / m) if c else math.inf
    return f"  {name:44s} fast {a:3d} of {n:3d} ({a / n:4.0%}), slower {c:3d} of {m:3d} ({c / m:4.0%}), ratio {r:.1f} ({lo:.1f} to {hi:.1f}), p {one.fisher(a, n - a, c, m - c):.2f}; coming up {au} and {cu}"


def encounters(d):
    """Encounters that the first test did not touch, the new calls of those that it did, and the numbers of calls before and after."""
    read = lambda f: list(csv.DictReader(open(os.path.join(d, f))))
    old = [r for f in ("calls.csv", "calls_weak.csv") for r in read(f) if r["beat"] and one.whale(r) and int(r["near"]) >= 1]; new = read("surface.csv")
    R = [r for r in new if one.num(r["next_n"]) >= CLICKS and one.num(r["next_to_s"]) >= REACH]; mark = {id(r) for r in old}; E = one.encounters(old + R)
    mixed = [[r for r in e if id(r) not in mark] for e in E if any(id(r) in mark for r in e)]; return [e for e in E if not any(id(r) in mark for r in e)], [e for e in mixed if e], new, R


def main(d, count=False):
    read = lambda f: list(csv.DictReader(open(os.path.join(d, f)))); fresh, mixed, new, R = encounters(d)
    looks = {(r["file"], r["at_s"]): r["call"] for r in read("surface_looks.csv")} if os.path.exists(os.path.join(d, "surface_looks.csv")) else {}
    kind = lambda r: float(r["opening_ms"]) < one.FAST
    first = {k: [next(r for r in e if kind(r) == k) for e in fresh if any(kind(r) == k for r in e)] for k, _ in KINDS}
    clear = {k: [c[0] for e in fresh for c in [[r for r in e if kind(r) == k and looks.get((r["file"], r["at_s"])) == "call"]] if c] for k, _ in KINDS}
    print(f"{len(new)} calls pass the checks, {len(R)} with enough clicks after them. {len(fresh)} encounters that the first test did not touch: {len(first[True])} with a fast start, {len(first[False])} with a slower one. {len(mixed)} more that it did.")
    if looks: print(f"Looked at {len(looks)} calls: {sum(v == 'call' for v in looks.values())} clear. Encounters with a clear call: fast {len(clear[True])}, slower {len(clear[False])}")
    if count: return
    F, S = clear[True], clear[False]; (a, au, n), (c, cu, m) = share(F), share(S); lo, hi = ratio(a, n, c, m); p = one.fisher(a, n - a, c, m - c)
    verdict = "CARRIES OVER" if p <= .05 and a >= 2 / 3 * (a + au) else "DOES NOT CARRY OVER" if p > .05 and hi * WORSE < TAGS else "UNDECIDED"
    print("\nSECOND TEST. First clear call of each kind in an encounter, is the caller seen going down in the next minute?")
    print(line("first clear call", F, S)); print(f"  upper limit of the ratio, times {WORSE} for the reader: {hi * WORSE:.1f}. On the tags {TAGS}. {verdict}")
    print("\nOther counts, no vote:"); print(line("first call, clear or not", first[True], first[False]))
    for z in (5.0, 6.0, 7.0): print(line(f"score of {z:g} or more", F, S, z=z))
    print(line("moving 0.5 ms/s or more", F, S, v=.5))
    A = [r for e in fresh for r in e]; B = [r for e in mixed for r in e]; print(line("every call, new encounters", [r for r in A if kind(r)], [r for r in A if not kind(r)])); print(line("every call, encounters of the first test", [r for r in B if kind(r)], [r for r in B if not kind(r)]))
    g = random.Random(1); W = [[(kind(r), way(r) > 0) for r in e] for e in fresh]; X = []
    for _ in range(4000):
        q = [w for e in g.choices(W, k=len(W)) for w in e]; f, s = [w for k, w in q if k], [w for k, w in q if not k]
        if f and s and sum(s): X.append(sum(f) / len(f) / (sum(s) / len(s)))
    X.sort(); print(f"  ratio over every call of the new encounters, encounters resampled: {X[len(X) // 40]:.1f} to {X[-len(X) // 40]:.1f}" if X else "")
    for s in sorted({one.site(r["recorder"]) for r in F + S}): print(line("only " + s, [r for r in F if one.site(r["recorder"]) == s], [r for r in S if one.site(r["recorder"]) == s]))
    print(f"\nFalse lines: with the clicks in shuffled order {sum(one.num(r['shuffled_down_z']) >= Z for r in R)} of {len(R)} calls are read as going down and {sum(one.num(r['shuffled_up_z']) >= Z for r in R)} as coming up.")


if __name__ == "__main__":
    main(sys.argv[1], "--count" in sys.argv)
