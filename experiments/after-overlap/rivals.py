"""Attempts to break the first result of T-1806 (plan.md, Note 2). Post hoc.

  python3 -I rivals.py --synthetic    invented whales
  python3 -I rivals.py DIR            the recordings, as for score.py
"""
import argparse
import importlib.util
import math
import multiprocessing
import random
import statistics
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("score", HERE / "score.py")
S = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S)
WIDTHS = (0.05, 0.1, 0.2, 0.4)


class SharpClocks(S.Clocks):
    """Each voice against intervals that began at a similar own pace."""

    def __init__(self, codas, cases, width, **opts):
        super().__init__(codas, cases, **opts)
        self.width, self.known = width, {}
        self.lib = {cls: [(math.log(c.recent), min(int(c.span / S.BIN), S.NBIN), c.event)
                          for c in codas if c.focal == 1 - cls and c.clean
                          and not c.disputed and c.recent is not None] for cls in (0, 1)}
        self.base = {}
        for cls in (0, 1):
            ev, risk = self.table([c for c in codas if c.focal == 1 - cls and c.clean
                                   and not c.disputed])
            self.base[cls] = [e / r if r > 0 else 0.0 for e, r in zip(ev, risk)]

    def curve(self, cls, prev, recent):
        if recent is None:
            return self.rate[cls, 2]
        x = round(math.log(recent), 2)
        if (cls, x) not in self.known:
            ev, cens, gone = [0.0] * S.NBIN, [0.0] * S.NBIN, [0.0] * (S.NBIN + 1)
            left = 0.0
            for y, b, event in self.lib[cls]:
                w = math.exp(-((y - x) / self.width) ** 2 / 2)
                left += w
                gone[b] += w
                if b < S.NBIN:
                    if event:
                        ev[b] += w
                    else:
                        cens[b] += w
            out = []
            for b in range(S.NBIN):
                risk = max(left - cens[b] / 2, 0.0)
                h = (ev[b] + 10 * self.base[cls][b]) / (risk + 10)
                out.append(-math.log(1 - min(h, 0.99)) / S.BIN)
                left -= gone[b]
            self.known[cls, x] = out + [0.0]
        return self.known[cls, x]


class SharpStudy(S.Study):
    width = None

    def clocks(self, *left_out):
        if self.width is None:
            return super().clocks(*left_out)
        key = (self.width, frozenset(left_out))
        if key not in self.cache:
            self.cache[key] = SharpClocks(
                [c for c in self.codas if c.date not in left_out],
                [k for k in self.all if k.date not in left_out], self.width, **self.opts)
        return self.cache[key]

    def use(self, width, *more):
        self.width = width
        for k in [*self.all, *self.pairs_all, *more]:
            k.p, k.nested = self.clocks(k.date).race(k.run), {}


def interval_score(study, width):
    """Held-out log likelihood per clean interval, in 0.25 s bins."""
    study.width = width
    total = n = 0
    for c in study.codas:
        if c.clean and c.focal is not None:
            rate = study.clocks(c.date).curve(1 - c.focal, c.prev, c.recent)
            b = min(int(c.span / S.BIN), S.NBIN)
            total -= sum(rate[:b]) * S.BIN
            if c.event:
                total += math.log(max(-math.expm1(-rate[b] * S.BIN), 1e-12))
            n += 1
    return total / n


def area(rate, lo, hi):
    """Expected starts between two times since the last own start."""
    total, b = 0.0, int(lo / S.BIN)
    while lo < hi and b < S.NBIN:
        edge = min((b + 1) * S.BIN, hi)
        total += rate[b] * (edge - lo)
        lo, b = edge, b + 1
    return total


def own_timing(k, clocks, after):
    """For opener and joiner: class, role, own start came first, expected."""
    now = k.pair[0].t + after
    stop = k.next.t if k.next else min(now + 15, k.home.t[-1])
    out = []
    for role, c in enumerate(k.pair):
        rate = clocks.curve(1 - c.focal, c.prev, c.recent)
        e = area(rate, float(now - c.t), max(float(stop - c.t), float(now - c.t)))
        out.append((c.focal, role, int(k.next is not None and k.next.voice == c.voice), e))
    return out


def rate_ratio(rows):
    """Log ratio joiner / opener of observed over expected: both, wearer, other."""
    o, e = Counter(), defaultdict(float)
    for w, focal, role, hit, expected in rows:
        o[focal, role] += w * hit
        e[focal, role] += w * expected
    logs, weights = {}, {}
    for f in (1, 0):
        if o[f, 0] <= 0 or o[f, 1] <= 0:
            return None
        logs[f] = math.log(o[f, 1] / e[f, 1]) - math.log(o[f, 0] / e[f, 0])
        weights[f] = 1 / (1 / o[f, 0] + 1 / o[f, 1])
    both = sum(logs[f] * weights[f] for f in logs) / sum(weights.values())
    return both, logs[1], logs[0], o, e


def timing_test(study, pairs, draws, after=1):
    def rows(deleted):
        return [(1, *r) for k in pairs if k.date != deleted for r in
                own_timing(k, study.clocks(*({k.date, deleted} - {None})), after)]
    full = rate_ratio(rows(None))
    dates = sorted({k.date for k in pairs})
    per = defaultdict(lambda: defaultdict(list))
    for k in pairs:
        per[k.date][k.rec] += own_timing(k, study.clocks(k.date), after)
    rng, boot = random.Random(1223), []
    for _ in range(draws):
        got = []
        for d in dates:
            recs = sorted(per[d])
            for r in rng.choices(recs, k=len(recs)):
                got += [(1, *x) for x in per[d][r]]
        got = rate_ratio(got)
        if got:
            boot.append(got[:3])
    loo = [rate_ratio(rows(d))[:3] for d in dates]
    out = []
    for i in range(3):
        b = sorted(x[i] for x in boot)
        m = sum(x[i] for x in loo) / len(loo)
        se = math.sqrt((len(loo) - 1) / len(loo) * sum((x[i] - m) ** 2 for x in loo))
        t = S.T975.get(len(loo) - 1, 2.2)
        spans = [(S.quantile(b, .025), S.quantile(b, .975)), (full[i] - t * se, full[i] + t * se)]
        out.append((full[i], *max(spans, key=lambda s: s[1] - s[0])))
    return out, full[3], full[4]


def second_not_overlap(rec):
    """Test C: the other class starts 1 to 2 s after the opener, nobody else near."""
    out = []
    for i, x in enumerate(rec.codas[:-1]):
        y = rec.codas[i + 1]
        if x.focal is None or y.focal is None or y.focal == x.focal:
            continue
        if x.disputed or y.disputed or not S.ONE < y.t - x.t <= 2:
            continue
        if i and rec.codas[i - 1].t >= x.t - 1:
            continue
        if S.is_copy(y, x, x.t + 2):
            continue
        if not any(o.focal == y.focal for o in rec.between(x.t - 15, x.t - S.MS10)):
            continue
        out.append(S.make_case(rec, x, 0.5 if y.focal == 0 else -0.5, joiner=y, after=2))
    return out


def real_companion(k):
    x = k.pair[0]
    other = next(c for c in k.pair if c.focal == 0)
    return sum(x.t - 30 <= c.t < x.t for c in k.home.voices[other.voice]) >= 2


def pulse_gap(k):
    a, b = k.pair
    return a.ipi is not None and b.ipi is not None and abs(a.ipi - b.ipi) >= .15


def analyse(codas, draws):
    s = SharpStudy(codas)
    later = [k for r in s.recs for k in second_not_overlap(r)]
    scores = {w: interval_score(s, w) for w in (None, *WIDTHS)}
    best = max(scores, key=scores.get)
    s.use(best, *later)
    later = [k for k in later if k.y is not None]
    return {"study": s, "scores": scores, "best": best, "later": later,
            "beta": s.beta(draws), "rho": s.rho(draws),
            "time": timing_test(s, s.pairs, draws),
            "rho_later": S.estimate(later, s.offset, draws)}


def reading(r):
    if not (r["beta"]["hi"] < 0 and r["rho"]["hi"] < 0):
        return "A not robust to sharper clocks"
    both, wearer, _ = r["time"][0]
    if not (both[2] < 0 and wearer[0] < 0):
        return "B fails: something left, no turn rule shown"
    if not r["rho_later"]["slope"] > r["rho"]["slope"]:
        return "C fails: something left, no turn rule shown"
    return "a turn rule stays possible"


def one_world(job):
    seed, held, joining, steady = job
    codas = S.invent(seed, held, joining, steady)
    first = S.Study(codas)
    r = analyse(codas, 200)
    return (r["best"], r["beta"]["slope"], r["rho"]["slope"], r["time"][0][0][0],
            r["time"][0][1][0], r["rho_later"]["slope"], reading(r), first.beta(200)["hi"] < 0, first.rho(200)["hi"] < 0)


def synthetic(sets):
    with multiprocessing.Pool() as pool:
        for name, held, joining, steady in (
                ("independent clocks", 1.0, 0, False),
                ("joiner held back, rate x 0.35", .35, 0, False),
                ("independent clocks, each whale with its own steady pace", 1.0, 0, True),
                ("the same with a taste for joint starts", 1.0, .15, True),
                ("steady paces, joiner held back, rate x 0.35", .35, 0, True)):
            res = pool.map(one_world, [(7000 + i, held, joining, steady) for i in range(sets)])
            med = [statistics.median(x[j] for x in res) for j in range(1, 6)]
            print(f"\n{name}, {sets} data sets")
            print("  clocks chosen:", dict(Counter(str(x[0]) for x in res)))
            print("  median beta {:+.2f}, rho {:+.2f}, joiner/opener rate x {:.2f} (wearers "
                  "x {:.2f}), rho 1-2 s {:+.2f}".format(med[0], med[1], math.exp(med[2]),
                                                       math.exp(med[3]), med[4]))
            print(f"  planned clocks: beta below 0 in {sum(x[7] for x in res)}, rho in {sum(x[8] for x in res)}")
            for v, n in sorted(Counter(x[6] for x in res).items()):
                print(f"  {v}: {n}")


def report(root, draws):
    codas, _ = S.read_s19a(root)
    S.mark_disputed(codas)
    r = analyse([c for c in codas if c.tag in S.FIRST], draws)
    s = r["study"]
    print("A. Held-out log likelihood per clean interval:",
          ", ".join(f"{'planned' if w is None else w} {v:.4f}" for w, v in r["scores"].items()))
    print("   chosen:", r["best"])
    S.table(s.cases, S.ARMS)
    S.show("   beta", r["beta"])
    S.table(s.pairs, S.SIDES)
    S.show("   rho ", r["rho"])
    print("\nB. Starts of one's own before anyone else calls, observed / expected")
    spans, o, e = r["time"]
    for f, name in ((1, "wearer"), (0, "non-wearer")):
        print(f"   {name}: opener {o[f, 0]}/{e[f, 0]:.1f} = {o[f, 0] / e[f, 0]:.2f}, "
              f"joiner {o[f, 1]}/{e[f, 1]:.1f} = {o[f, 1] / e[f, 1]:.2f}")
    for name, (x, lo, hi) in zip(("both classes", "wearer", "non-wearer"), spans):
        print(f"   joiner/opener, {name}: x {math.exp(x):.2f} (95% {math.exp(lo):.2f} to {math.exp(hi):.2f})")
    print("\nC. Second whale 1 to 2 s after the first")
    S.table(r["later"], [(.5, "companion second"), (-.5, "wearer second")])
    S.show("   rho", r["rho_later"])
    print("\nD. Real companions")
    for name, keep in (("pulse intervals differ", pulse_gap), ("voice heard twice before", real_companion)):
        mine = [k for k in s.pairs if keep(k)]
        S.table(mine, S.SIDES)
        S.show(f"   rho, {name}", S.estimate(mine, s.offset, draws))
    print("\nREADING:", reading(r))
    print("\nEvery width, for comparison")
    for w in (None, *WIDTHS):
        s.use(w, *r["later"])
        S.show(f"   {'planned' if w is None else w}: beta", s.beta(draws))
        S.show(f"   {'planned' if w is None else w}: rho ", s.rho(draws))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("root", nargs="?", type=Path)
    ap.add_argument("--synthetic", action="store_true")
    ap.add_argument("--sets", type=int, default=50)
    ap.add_argument("--draws", type=int, default=2000)
    a = ap.parse_args()
    if a.synthetic:
        synthetic(a.sets)
    elif a.root:
        report(a.root, a.draws)
    else:
        ap.error("give the input directory or --synthetic")
