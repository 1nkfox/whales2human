"""One voice or two behind T-297's opposite-credit links? Read pair-voice-plan.md.

Uses T-297's link set unchanged (link() and direct() from pair_range.py) and
the within-click pulse intervals (IPI) of Assayag et al.'s retagged table to
ask whether codas credited to the wearer of tag a and codas credited to the
wearer of tag b sound like two whales or one. Standard library only.

    python3 -I experiments/pair_voice.py "$D"            # summary and verdicts
    python3 -I experiments/pair_voice.py "$D" --details  # one line per link
    python3 -I experiments/pair_voice.py "$D" --checks   # post hoc sensitivity

Everything printed under --checks was chosen after the frozen verdicts were
seen. It is labelled post hoc and cannot change them.
"""
import argparse
import csv
import random
import statistics as st
import sys
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pair_range as pr  # noqa: E402  (T-297 links, hashes and S01 reader)

S19A = "S19A/dswp-2014-2016-retagged-maor-2025.csv"
SENTINEL = 65535.0
JOIN_TOL = 1e-4      # every interval within 0.1 ms for an S01-S19A join
MIN_CLICK_IPI = 3    # valid click IPIs per view
MIN_SIG = 10         # codas per same-day signature
MIN_LOCAL = 5        # codas per time-local signature
LOCAL_S = 900.0      # +-15 min
MIN_CONTRAST = 0.10  # ms
ONE_VOICE = 0.05     # ms
N_PERM = 20000
OTHER_DAY = {"FORK": ["078a", "085a"], "TBB": ["097a", "091a", "119b"]}
WEARER = {"090a": "PINCHY", "090b": "FORK", "091a": "TBB", "091b": "SAM",
          "119a": "SALLY", "119b": "TBB", "078a": "FORK", "078c": "TWEAK",
          "133a": "JOCASTA", "133b": "JONAH"}
PRIMARY = ("090a", "090b")
CHECK = ("091a", "091b")


def load_s19a(root):
    idx = defaultdict(list)
    with pr.checked(root, S19A).open(newline="", encoding="utf-8-sig") as f:
        for i, r in enumerate(csv.DictReader(f), 2):
            n = int(r["nClicks"])
            gaps = [float(r[f"ICI{k}"]) for k in range(1, min(n - 1, 40) + 1)]
            ipis = []
            for k in range(1, min(n, 40) + 1):
                try:
                    x = float(r[f"IPI{k}"])
                except ValueError:
                    continue
                if x == x and 0 < x < float("inf") and x != SENTINEL:
                    ipis.append(x)
            idx[(r["REC"], round(float(r["TsTo"]), 3), n)].append(
                dict(line=i, gaps=gaps, ipis=ipis))
    return idx


def join(rows, idx):
    """S01 row number -> coda IPI (or None), with counts of each outcome."""
    out, why = {}, Counter()
    for r in rows:
        cands = [c for c in idx.get((r["rec"], round(r["t"], 3), r["n"]), [])
                 if len(c["gaps"]) >= len(r["gaps"])
                 and all(abs(p - q) <= JOIN_TOL for p, q in zip(r["gaps"], c["gaps"]))]
        if len(cands) != 1:
            out[r["row"]] = None
            why["no unique S19A match" if not cands else "several S19A matches"] += 1
            continue
        ipis = cands[0]["ipis"]
        if len(ipis) < MIN_CLICK_IPI:
            out[r["row"]] = None
            why["fewer than 3 valid click IPIs"] += 1
            continue
        out[r["row"]] = st.median(ipis)
        why["coda IPI"] += 1
    return out, why


def any_candidate(by_tag, a, b):
    """Rows of tags a and b in any candidate link (T-297 criteria, any offset)."""
    seen = set()
    for x, y in product(by_tag[a], by_tag[b]):
        if (x["n"] == y["n"] >= 3 and min(x["gaps"]) > 0 and min(y["gaps"]) > 0
                and max(abs(p - q) for p, q in zip(x["gaps"], y["gaps"])) < pr.TOL):
            seen.add(x["row"])
            seen.add(y["row"])
    return seen


def med(v):
    return st.median(v) if v else float("nan")


def nearer(L, own, other):
    return abs(L - own) < abs(L - other)


def perm(vals, labels, sign, seed=0):
    obs = med([v for v, s in zip(vals, labels) if s == 1]) - med([v for v, s in zip(vals, labels) if s == -1])
    rng, lab = random.Random(seed), list(labels)
    one = two = 0
    for _ in range(N_PERM):
        rng.shuffle(lab)
        d = med([v for v, s in zip(vals, lab) if s == 1]) - med([v for v, s in zip(vals, lab) if s == -1])
        one += d * sign >= obs * sign - 1e-12
        two += abs(d) >= abs(obs) - 1e-12
    return obs, (one + 1) / (N_PERM + 1), (two + 1) / (N_PERM + 1)


def verdict(E, nsig, n_a, n_b, agree_a, agree_b, delta, p1, p2):
    if abs(E) < MIN_CONTRAST or min(nsig) < MIN_SIG or n_a < 5 or n_b < 5:
        return "inconclusive, no contrast"
    sgn = 1 if E > 0 else -1
    if agree_a >= 2 / 3 and agree_b >= 2 / 3 and delta * sgn >= 0.5 * abs(E) and p1 <= 0.01:
        return "two voices"
    if abs(delta) <= ONE_VOICE and p2 > 0.05:
        return "one voice"
    return "mixed"


def band(x):
    return "high" if x >= 2 / 3 else "low" if x <= 1 / 3 else "middle"


def post_hoc(key, ls, recs, sig, other, bouts):
    """Sensitivity checks chosen after the frozen verdicts. Descriptive only."""
    ta_, tb_ = key
    sa, sb = sig[ta_][0], sig[tb_][0]
    print("  POST HOC (chosen after seeing the verdicts; cannot change them)")
    # 1. Drop a view more than 25% from the mean of the two wearer signatures
    #    (pulse-count errors such as half or double intervals), as in #348.
    centre = (sa + sb) / 2
    rob, rlab, byrow, dropped = [], [], {}, 0
    for r in recs:
        views = [x for x in (r["xa"], r["xb"]) if abs(x - centre) <= 0.25 * centre]
        dropped += 2 - len(views)
        if views:
            rob.append(sum(views) / len(views))
            rlab.append(r["l"]["s"])
            byrow[r["l"]["ra"]] = rob[-1]
    ra = [v for v, s in zip(rob, rlab) if s == 1]
    rb = [v for v, s in zip(rob, rlab) if s == -1]
    ka = sum(nearer(v, sa, sb) for v in ra)
    kb = sum(nearer(v, sb, sa) for v in rb)
    print(f"    views beyond +-25% dropped: {dropped}; delta {med(ra) - med(rb):+.4f} ms; "
          f"nearer credited: a {ka}/{len(ra)}, b {kb}/{len(rb)}")
    # 2. Clear calls only: distance to the two signatures differs by >= 0.02 ms.
    ca = [v for v in ra if abs(abs(v - sa) - abs(v - sb)) >= 0.02]
    cb = [v for v in rb if abs(abs(v - sa) - abs(v - sb)) >= 0.02]
    print(f"    clear by >= 0.02 ms (robust IPI): a-credited nearer {WEARER.get(ta_)} "
          f"{sum(nearer(v, sa, sb) for v in ca)}/{len(ca)}, b-credited nearer {WEARER.get(tb_)} "
          f"{sum(nearer(v, sb, sa) for v in cb)}/{len(cb)}")
    # 3. Other-day signature in place of a same-day one, where one exists.
    for t in key:
        name = WEARER.get(t)
        alts = [(tt, v) for (nm, tt), v in other.items() if nm == name and tt != t]
        for tt, (s_o, n_o) in alts:
            s2 = {ta_: sa, tb_: sb}
            s2[t] = s_o
            k1 = sum(nearer(v, s2[ta_], s2[tb_]) for v in ra)
            k2 = sum(nearer(v, s2[tb_], s2[ta_]) for v in rb)
            print(f"    {name} signature from {tt} ({s_o:.4f} ms) for {t}: nearer credited "
                  f"a {k1}/{len(ra)}, b {k2}/{len(rb)}")
    # 3b. T-297's refit: two-way path difference q on voice-verified links only
    #     (robust IPI nearer the credited wearer's same-day signature by >= 0.02 ms).
    ver = []
    for r in recs:
        v = byrow.get(r["l"]["ra"])
        if v is None:
            continue
        own, oth = (sa, sb) if r["l"]["s"] == 1 else (sb, sa)
        if abs(v - oth) - abs(v - own) >= 0.02:
            ver.append(r["l"])
    n1 = sum(l["s"] == 1 for l in ver)
    if n1 >= 2 and len(ver) - n1 >= 2:
        tbar = sum(l["ta"] for l in ver) / len(ver)
        for deg in (1, 2):
            A = [[1.0] + [((l["ta"] - tbar) / 3600) ** k for k in range(1, deg + 1)] + [l["s"] / pr.C]
                 for l in ver]
            beta, se = pr.solve(A, [l["d"] for l in ver])
            print(f"    q on voice-verified links {n1}/{len(ver) - n1}, clock degree {deg}: "
                  f"{beta[-1]:+.2f} m (se {se[-1]:.2f})")
    # 4. Bout medians by credit (robust IPI), and a within-bout permutation.
    strata = []
    for b in bouts:
        va = [byrow[l["ra"]] for l in b if l["s"] == 1 and l["ra"] in byrow]
        vb = [byrow[l["ra"]] for l in b if l["s"] == -1 and l["ra"] in byrow]
        print(f"    bout rows {b[0]['ra']}-{b[-1]['ra']}: credited a n {len(va)} median "
              f"{med(va):.4f}, credited b n {len(vb)} median {med(vb):.4f}")
        if va and vb:
            strata.append((va, vb))
    if strata:
        def stat(st_):
            return sum(sum(x) / len(x) - sum(y) / len(y) for x, y in st_) / len(st_)
        obs = stat(strata)
        rng, hit = random.Random(0), 0
        for _ in range(N_PERM):
            sh = []
            for x, y in strata:
                pool = x + y
                rng.shuffle(pool)
                sh.append((pool[:len(x)], pool[len(x):]))
            hit += abs(stat(sh)) >= abs(obs) - 1e-12
        print(f"    within-bout (bouts with both credits: {len(strata)}): mean a-minus-b "
              f"{obs:+.4f} ms, two-sided permutation p {(hit + 1) / (N_PERM + 1):.4f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", type=Path)
    ap.add_argument("--details", action="store_true")
    ap.add_argument("--checks", action="store_true")
    a = ap.parse_args()
    rows = pr.read(a.root)
    rowmap = {r["row"]: r for r in rows}
    by_tag = defaultdict(list)
    for r in rows:
        by_tag[r["tag"]].append(r)
    ipi, why = join(rows, load_s19a(a.root))
    print(f"S01 rows {len(rows)}; S19A join and coda IPI: {dict(sorted(why.items()))}")
    pairs, _, marks = pr.link(rows)
    pr.PAIRS.update(pairs)
    links, _ = pr.direct(pairs, marks)
    print(f"directed links {sum(map(len, links.values()))} "
          f"({', '.join(f'{k[0]}-{k[1]} {len(v)}' for k, v in sorted(links.items()))})")

    print("\n## Other-day signatures (all own-tag role-1 codas, label-independent of the day tested)")
    other = {}
    for name, tags in OTHER_DAY.items():
        for t in tags:
            v = [ipi[r["row"]] for r in by_tag[t] if r["wearer"] and ipi[r["row"]] is not None]
            other[(name, t)] = (med(v), len(v))
            print(f"  {name} on {t}: {med(v):.4f} ms from {len(v)} codas")

    results = {}
    for key in sorted(links):
        ta_, tb_ = key
        ls = links[key]
        if not ls:
            continue
        excl = any_candidate(by_tag, ta_, tb_)
        sig, local_rows = {}, {}
        for t in key:
            own = [r for r in by_tag[t] if r["wearer"] and r["row"] not in excl and ipi[r["row"]] is not None]
            sig[t] = (med([ipi[r["row"]] for r in own]), len(own))
            local_rows[t] = own
        E = sig[ta_][0] - sig[tb_][0]
        print(f"\n## {ta_}-{tb_} ({WEARER.get(ta_)} on {ta_}, {WEARER.get(tb_)} on {tb_})")
        print(f"  same-day signatures: {ta_} {sig[ta_][0]:.4f} ms (n {sig[ta_][1]}), "
              f"{tb_} {sig[tb_][0]:.4f} ms (n {sig[tb_][1]}); contrast E = {E:+.4f} ms")
        val, lab, va, vb, recs = [], [], [], [], []
        miss = Counter()
        for l in ls:
            xa, xb = ipi[l["ra"]], ipi[l["rb"]]
            if xa is None or xb is None:
                miss["a view" if xa is None and xb is not None else
                     "b view" if xb is None and xa is not None else "both views"] += 1
                continue
            L = (xa + xb) / 2
            val.append(L)
            lab.append(l["s"])
            va.append(xa)
            vb.append(xb)
            # time-local signatures on each wearer's own clock
            loc = {}
            for t, tt in ((ta_, l["ta"]), (tb_, l["tb"])):
                near = [ipi[r["row"]] for r in local_rows[t] if abs(r["t"] - tt) <= LOCAL_S]
                loc[t] = med(near) if len(near) >= MIN_LOCAL else None
            recs.append(dict(l=l, L=L, xa=xa, xb=xb, loc=loc))
        n_a, n_b = lab.count(1), lab.count(-1)
        print(f"  directed links {len(ls)} (a-credited {sum(l['s'] == 1 for l in ls)}, "
              f"b-credited {sum(l['s'] == -1 for l in ls)}); valid on both views {len(val)} "
              f"(a {n_a}, b {n_b}); abstain {dict(miss)}")
        if n_a == 0 or n_b == 0:
            print("  one direction only: no comparison")
            continue
        sgn = 1 if E > 0 else -1
        delta, p1, p2 = perm(val, lab, sgn)
        own_sig = {1: (sig[ta_][0], sig[tb_][0]), -1: (sig[tb_][0], sig[ta_][0])}
        agree = {s: sum(nearer(r["L"], *own_sig[s]) for r in recs if r["l"]["s"] == s) for s in (1, -1)}
        agree_a, agree_b = agree[1] / n_a, agree[-1] / n_b
        ma = med([v for v, s in zip(val, lab) if s == 1])
        mb = med([v for v, s in zip(val, lab) if s == -1])
        print(f"  median link IPI: credited {ta_} {ma:.4f} ms, credited {tb_} {mb:.4f} ms; "
              f"delta = {delta:+.4f} ms (expected under two voices {E:+.4f})")
        print(f"  nearer the credited wearer's signature: a-credited {agree[1]}/{n_a}, "
              f"b-credited {agree[-1]}/{n_b}")
        print(f"  permutation (20000, seed 0): one-sided p {p1:.4f} in the direction of E, "
              f"two-sided p {p2:.4f}")
        for t, vv in ((ta_, va), (tb_, vb)):
            d1 = med([v for v, s in zip(vv, lab) if s == 1]) - med([v for v, s in zip(vv, lab) if s == -1])
            print(f"  single view on {t}: delta {d1:+.4f} ms")
        v = verdict(E, (sig[ta_][1], sig[tb_][1]), n_a, n_b, agree_a, agree_b, delta, p1, p2)
        # time-local guard
        lk = {1: [0, 0], -1: [0, 0]}
        for r in recs:
            s = r["l"]["s"]
            own_t, oth_t = (ta_, tb_) if s == 1 else (tb_, ta_)
            if r["loc"][own_t] is None or r["loc"][oth_t] is None:
                continue
            lk[s][1] += 1
            lk[s][0] += nearer(r["L"], r["loc"][own_t], r["loc"][oth_t])
        flips = []
        for s, prim in ((1, agree_a), (-1, agree_b)):
            k, n = lk[s]
            if n:
                loc_share = k / n
                if {band(prim), band(loc_share)} == {"high", "low"}:
                    flips.append(s)
        print(f"  time-local signatures (+-15 min, >= 5 codas): a-credited {lk[1][0]}/{lk[1][1]}, "
              f"b-credited {lk[-1][0]}/{lk[-1][1]} nearer the credited wearer"
              + ("; GUARD: share crossed the 1/3-2/3 band" if flips else ""))
        if flips:
            v = "inconclusive (time-local guard)"
        # nearest other-day signature for each credit group (descriptive)
        for s, m in ((1, ma), (-1, mb)):
            best = min(other.items(), key=lambda kv: abs(kv[1][0] - m))
            print(f"  credited {ta_ if s == 1 else tb_}: nearest other-day signature "
                  f"{best[0][0]} on {best[0][1]} ({abs(best[1][0] - m):.4f} ms away)")
        # third voices, descriptive (T-297 links with role 1 on neither tag)
        mode, kept, _ = pairs[key]
        mult = Counter(r["row"] for xy in kept for r in xy)
        third = [(ipi[x["row"]] + ipi[y["row"]]) / 2 for x, y in kept
                 if not x["wearer"] and not y["wearer"] and mult[x["row"]] == 1 and mult[y["row"]] == 1
                 and ipi[x["row"]] is not None and ipi[y["row"]] is not None]
        if third:
            qs = st.quantiles(third, n=4) if len(third) >= 4 else [min(third), med(third), max(third)]
            print(f"  third-voice links valid {len(third)}: median {med(third):.4f} ms, "
                  f"quartiles {qs[0]:.4f}-{qs[-1]:.4f}, range {min(third):.4f}-{max(third):.4f}")
        print(f"  verdict by the frozen rule: {v}")
        results[key] = dict(v=v, E=E)
        if a.checks:
            # were the second view's click times copied from the first? (post hoc)
            dg = sorted(1e6 * max(abs(p - q) for p, q in zip(rowmap[l["ra"]]["gaps"], rowmap[l["rb"]]["gaps"]))
                        for l in ls)
            print(f"  POST HOC: largest gap difference between the two views of a link: median "
                  f"{st.median(dg):.1f} us, identical (< 1 us) {sum(x < 1 for x in dg)}/{len(dg)}")
            post_hoc(key, ls, recs, sig, other, pr.bouts(ls))
        if a.details:
            print("  rows a/b, credit, IPI on a, IPI on b, link IPI, nearer credited (same-day), "
                  "local a, local b")
            for r in recs:
                l = r["l"]
                own = own_sig[l["s"]]
                la, lb = r["loc"][ta_], r["loc"][tb_]
                print(f"    {l['ra']}/{l['rb']} {ta_ if l['s'] == 1 else tb_} {r['xa']:.4f} {r['xb']:.4f} "
                      f"{r['L']:.4f} {'yes' if nearer(r['L'], *own) else 'no'} "
                      f"{'-' if la is None else f'{la:.4f}'} {'-' if lb is None else f'{lb:.4f}'}")

    print("\n## Verdicts")
    for key, r in results.items():
        print(f"  {key[0]}-{key[1]}: {r['v']}")
    chk = results.get(CHECK)
    prim = results.get(PRIMARY)
    if prim:
        final = prim["v"]
        if chk and chk["v"] == "one voice" and abs(chk["E"]) >= MIN_CONTRAST:
            final = "inconclusive (method check failed on 091a-091b)"
        print(f"  primary 090a-090b after the method check: {final}")


if __name__ == "__main__":
    sys.exit(main())
