"""Attempts to break the frozen result, chosen after seeing it. See challenges.md.

    python3 -I experiments/off-beat/challenge.py "$D" [--runs 200] [--procs 2]

1 Which moments we compare with: same activity cluster; moments isolated from the wearer's
  own next start (the comparison that reversed the order in T-740), on real data and in
  planted worlds.
2 A stronger joint shift, planted to match the heard side of the real data, with masking.
3 Ground truth for masking: does a coda known from a second tag go missing on the wearer's
  tag when it starts just after the wearer does?
4 Lags: heard and unheard onsets in finer bins.
"""
import argparse
import importlib.util
import math
import multiprocessing as mp
from collections import defaultdict
from pathlib import Path

import numpy as np

_s = importlib.util.spec_from_file_location("simulate", Path(__file__).with_name("simulate.py"))
si = importlib.util.module_from_spec(_s)
_s.loader.exec_module(si)
sc, wj = si.sc, si.sc.wj
COLS = list(range(13))


def isolate(ivs, pr, space=2.0):
    """Keep risk-set members with no start of their own within `space` s after the moment,
    at least `space` s of elapsed time and of remaining follow-up. The case always stays."""
    ev, mem, t, first = pr
    case = np.zeros(len(t), bool)
    case[first] = True
    stop = np.array([ivs[j]["stop"] for j in mem])
    E = np.array([ivs[j]["E"] for j in mem])
    ok = (stop - t >= space) & (t - E >= space)
    keep_event = np.repeat((t[first] - E[first]) >= space, np.diff(np.append(first, len(t))))
    return thin(pr, (case | ok) & keep_event)


def thin(pr, keep):
    ev, mem, t, first = pr
    size = np.diff(np.append(first, len(t)))
    n = np.add.reduceat(keep.astype(int), first)
    keep = keep & np.repeat(n > 1, size)
    n = np.add.reduceat(keep.astype(int), first)
    n = n[n > 0]
    return ev[keep], mem[keep], t[keep], np.concatenate([[0], np.cumsum(n)[:-1]])


def same_cluster(ivs, ctx, pr):
    ev, mem, t, first = pr
    c = np.array([hash((v["tag"], ctx[v["tag"]]["cl"][v["line"]])) for v in ivs])
    return thin(pr, c[ev] == c[mem])


def fitted(ivs, pr, M, O, lo=0.0, exact=True):
    X = sc.design(ivs, pr, M, O, lo=lo)
    dates = [ivs[pr[0][f]]["date"] for f in pr[3]]
    cox = sc.Cox(X, pr[3], dates)
    b = cox.fit(COLS)
    _, J = cox.jackknife(COLS, b, exact)
    q = {n: sc.hr(*sc.contrast(b, J, w)) for n, w in sc.QUANTITIES.items()}
    o, e = sc.expected(X, pr[3])
    return q, o, e, len(dates)


def show(name, r):
    q, o, e, n = r
    f = lambda k: "{:.2f} ({:.2f}-{:.2f})".format(*q[k])
    print(f"{name:30s} starts {n:4d} | heard off {o[1]:3.0f}/{e[1]:6.2f} HR {f('heard off')} | "
          f"unheard off {o[4]:3.0f}/{e[4]:6.2f} HR {f('unheard off')} | "
          f"R {f('R = heard off / unheard off')}", flush=True)


# ------------------------------------------------------------------ planted worlds

def _world(args):
    world, h, seed = args
    G = si.G
    rng = np.random.default_rng([sc.SEED, 11, seed, int(h * 100), len(world)])
    ivs = []
    for i, (v, base) in enumerate(zip(G["ivs"], G["base"])):
        m = G["M"][v["tag"]]
        t = v["E"] + si.GRID
        s = np.sort(m["t"])
        hit = sc.cnt(s, t - 1, t if world.startswith("sound") else t + 1) > 0
        k = np.where(hit, h, 1.0)
        haz = base * k / G["scale"][world.split(",")[0], h]
        T = np.searchsorted(np.cumsum(haz) * si.DT, rng.exponential())
        w = si.GRID[T] + (rng.random() - 0.5) * si.DT if T < len(si.GRID) else math.inf
        e = v["E"] + w < v["limit"]
        ivs.append(dict(v, event=e, stop=v["E"] + w if e else v["limit"]))
    M = G["M"]
    if "masked" in world:
        M = {}
        for tag, m in G["M"].items():
            s = np.sort([v["stop"] for v in ivs if v["event"] and v["tag"] == tag])
            under = sc.cnt(s, m["t"] - 1, m["t"] - 1e-9) > 0
            M[tag] = dict(m, keep=m["keep"] & ~(under & (rng.random(len(under)) < sc.MASK)))
    pr = sc.pairs(ivs)
    out = []
    for p in (pr, isolate(ivs, pr)):
        q, *_ = fitted(ivs, p, M, G["O"], exact=False)
        out.append((q["heard off"][0], q["unheard off"][0], *q["R = heard off / unheard off"]))
    return world, h, out


def worlds(ivs, M, O, runs, procs):
    base = si.baseline(ivs)
    si.G.update(ivs=ivs, M=M, O=O, base=[base[v["key"]] for v in ivs])
    scale = {}
    jobs = [("sound", 2.5), ("joint shift", 2.5), ("joint shift, 30% masked", 2.5)]
    for w in ("sound", "joint shift"):
        x = []
        for v in ivs:
            t = v["E"] + si.GRID[:120]
            hit = sc.cnt(np.sort(M[v["tag"]]["t"]), t - 1, t if w == "sound" else t + 1) > 0
            x.append(np.where(hit, 2.5, 1.0).mean())
        scale[w, 2.5] = float(np.mean(x))
    si.G["scale"] = scale
    with mp.get_context("fork").Pool(procs) as pool:
        res = pool.map(_world, [(w, h, s) for w, h in jobs for s in range(runs)], chunksize=4)
    print(f"\nPlanted worlds, {runs} runs each. Joint shift here spans 1 s on both sides, so that "
          "its heard side is as strong as the real one.")
    print(f"{'world':26s}{'comparison':>12s}{'heard off':>11s}{'unheard off':>13s}{'R':>7s}"
          f"{'  R 90% range':>14s}{'  share R low > 1':>18s}{'  > 1.43':>9s}")
    for w, h in jobs:
        for k, n in enumerate(("frozen", "isolated")):
            a = np.array([r[2][k] for r in res if r[0] == w])
            print(f"{w:26s}{n:>12s}{np.median(a[:, 0]):11.2f}{np.median(a[:, 1]):13.2f}"
                  f"{np.median(a[:, 2]):7.2f}{np.quantile(a[:, 2], .05):8.2f}-"
                  f"{np.quantile(a[:, 2], .95):.2f}{(a[:, 3] > 1).mean():18.2f}"
                  f"{(a[:, 3] > 1 / (1 - sc.MASK)).mean():9.2f}")


# ------------------------------------------------------------------ masking from two tags

def two_tags(rows, tdate):
    """Codas credited to the wearer of tag b, looked for on tag a, by their timing against
    the wearer of a. Clock offset: median over codas matched by count and gaps within 2 ms."""
    by = defaultdict(list)
    for r in rows:
        by[r["tag"]].append(r)
    tot = defaultdict(lambda: [0, 0])
    print("\nCodas of a second tagged whale, found on the first whale's tag or not")
    for a in sorted(by):
        for b in sorted(by):
            if a == b or tdate[a] != tdate[b] or not tdate[a]:
                continue
            A, B = by[a], by[b]
            off = sorted(sc.sec(x["start"]) - sc.sec(y["start"]) for x in A for y in B
                         if x["n"] >= 4 and wj.same_gaps(x, y))
            if len(off) < 8:
                continue
            best = max(off, key=lambda o: sum(abs(x - o) < 1.5 for x in off))
            near = [x for x in off if abs(x - best) < 1.5]
            if len(near) < 8:
                continue
            o = float(np.median(near))
            own = np.sort([sc.sec(r["start"]) for r in A if r["focal"] == 1])
            seen = [(sc.sec(r["start"]), r["n"]) for r in A if r["focal"] != 1]
            cov = [(sc.sec(c[0]), sc.sec(c[1])) for c in wj.clusters(A)]
            res = defaultdict(lambda: [0, 0])
            for r in B:
                if r["focal"] != 1:
                    continue
                t = sc.sec(r["start"]) + o
                if not any(x <= t <= y for x, y in cov):
                    continue
                found = any(abs(t - s) < 0.75 for s, _ in seen)
                d = t - own
                k = ("after" if ((d > 0) & (d <= 1)).any() else
                     "before" if ((d < 0) & (d >= -1)).any() else "clear")
                for z in (res, tot):
                    z[k][0] += found
                    z[k][1] += 1
            print(f"  {b} on {a}: offset {o:9.2f} s from {len(near):3d} matches | "
                  + ", ".join(f"{k} {res[k][0]}/{res[k][1]}" for k in ("before", "after", "clear")))
    print("  all pairs: " + ", ".join(f"{k} {tot[k][0]}/{tot[k][1]}"
                                      for k in ("before", "after", "clear")))


# ------------------------------------------------------------------ lags

def lags(ivs, pr, M):
    edges = [0, .1, .2, .3, .4, .5, .75, 1, 1.5, 2, 3]
    print("\nStarts with an off-beat (all) onset at each lag, observed over expected at equal "
          "own time")
    ev, mem, t, first = pr
    size = np.diff(np.append(first, len(t)))
    tag = np.array([ivs[j]["tag"] for j in mem])
    for a, b in zip(edges[:-1], edges[1:]):
        cells = []
        for side in (-1, 1):
            for off in (True, False):
                x = np.zeros(len(t))
                for g in set(tag):
                    w = tag == g
                    m = M[g]
                    s = np.sort(m["t"][(m["lab"] == sc.OFF) | (not off)])
                    u = t[w]
                    x[w] = (sc.cnt(s, u - b, u - a) if side < 0 else sc.cnt(s, u + a, u + b)) > 0
                e = (np.add.reduceat(x, first) / size).sum()
                cells.append(f"{x[first].sum():3.0f}/{e:6.2f} = {x[first].sum() / e:4.2f}")
        print(f"  {a:4.2f}-{b:4.2f} s | heard off {cells[0]}  all {cells[1]} | "
              f"unheard off {cells[2]}  all {cells[3]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--runs", type=int, default=200)
    ap.add_argument("--procs", type=int, default=2)
    a = ap.parse_args()
    rows, tdate, flagged = sc.load(a.root)
    sc.add_roles(a.root, rows)
    is_other = lambda r: r["focal"] == 0
    ivs, ctx, M, O = sc.prepare(rows, tdate, flagged, sc.wearer, is_other)
    pr = sc.pairs(ivs)
    show("frozen comparison", fitted(ivs, pr, M, O))
    show("same activity cluster", fitted(ivs, same_cluster(ivs, ctx, pr), M, O))
    iso = isolate(ivs, pr)
    show("isolated moments", fitted(ivs, iso, M, O))
    show("isolated, 0.2-1 s", fitted(ivs, iso, M, O, lo=0.2))
    two_tags(rows, tdate)
    lags(ivs, pr, M)
    worlds(ivs, M, O, a.runs, a.procs)


if __name__ == "__main__":
    main()
