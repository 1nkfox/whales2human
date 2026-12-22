"""Follower age on reused S19A recordings. See follower-age-plan.md."""
import argparse
import csv
import hashlib
from collections import Counter, defaultdict
from dataclasses import dataclass
from decimal import Decimal
from fractions import Fraction
from itertools import combinations, groupby, pairwise
from pathlib import Path
from statistics import mean

SHA = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
DEV = "sw106a sw114b sw119a sw061b sw078a sw085a sw090a".split()
LATER = "sw091b sw097a sw100b sw103a sw115b sw133b sw134a".split()
S = 1_000_000


@dataclass(frozen=True)
class Mark:
    line: int
    tag: str
    role: int
    t: int
    dur: int
    pulse: Decimal | None


@dataclass(frozen=True)
class Case:
    x: Mark
    f: Mark
    a: Mark
    y: Mark | None
    k: int
    refresh: bool
    base: Fraction | None = None
    recent: int = 0
    frequent: int = 0
    order: int = 0
    reason: str = "scored"

    @property
    def age(self):
        return self.a.t-self.f.t

    @property
    def gap(self):
        return self.age-self.f.dur

    @property
    def day(self):
        return self.a.tag

    @property
    def hit(self):
        return int(self.y.role == self.f.role)

    @property
    def marks(self):
        return (self.x, self.f, self.a, self.y)

    def pulses_ok(self):
        if any(m.pulse is None for m in self.marks):
            return False
        return all(abs(l.pulse-r.pulse) <= Decimal(".10") if l.role == r.role
                   else abs(l.pulse-r.pulse) >= Decimal(".25")
                   for l, r in combinations(self.marks, 2))

    def export(self, panel):
        return (panel, *(m.line for m in self.marks), self.age, self.k,
                self.hit, int(self.refresh), str(self.base) if self.base is not None else "-")


def read(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Wrong S19A checksum")
    groups = defaultdict(list)
    with path.open(encoding="utf-8-sig", newline="") as src:
        for i, r in enumerate(csv.DictReader(src), 2):
            tag = r["Tag"]
            if tag not in DEV + LATER:
                continue
            t, d = (round(Decimal(r[k])*S) for k in ("TsTo", "Duration"))
            lo, mid, hi = sorted(Decimal(r[f"IPI{j}"]) for j in (1, 2, 3))
            good = lo > 0 and hi < 65535 and hi-lo <= Decimal(".10")
            groups[tag, r["REC"], r["Bout"]].append(
                Mark(i, tag, int(r["Whale"]), t, d, mid if good else None))
    return groups


def runs(group, bounded):
    part = []
    for t, batch in groupby(sorted(group, key=lambda x: x.t), key=lambda x: x.t):
        same = list(batch)
        if len(same) > 1 or (bounded and part and t-part[-1].t > 4*S):
            if part:
                yield part
            part = []
        if len(same) == 1:
            part.append(same[0])
    if part:
        yield part


def closed(v, flow):
    """An excursion starts and ends with A and contains other roles."""
    for role in sorted({m.role for m in v}):
        at = [i for i, m in enumerate(v) if m.role == role]
        for valid, blocks in groupby(pairwise(at), lambda ab: ab[1]-ab[0] > 1):
            pairs = list(blocks)
            if not valid or len(pairs) < 3:
                continue
            followers = Counter(v[i+1].role for i, _ in pairs)
            if len(followers) == 1:
                flow["fixed chains"] += 1
                flow["fixed pairs"] += len(pairs)-1
                continue
            flow["mixed chains"] += 1
            n = len(pairs)
            flow["unconditional"] += Fraction(sum(c*(c-1) for c in followers.values()), n)
            for i, j in pairs[:-1]:
                f = v[i+1]
                updated = any(m.role == f.role for m in v[i+2:j])
                yield Case(v[i], f, v[j], v[j+1], j-i-2, updated,
                           Fraction(followers[f.role]-1, n-1))


def issue(v, j):
    """Use only the onset of the current role and strictly earlier marks."""
    a = v[j]
    history = v[:j]
    i = next((idx for idx in reversed(range(j)) if v[idx].role == a.role), -1)
    if i < 0:
        return "no X"
    if i+1 == j:
        return "same role followed X"
    x, f = v[i], v[i+1]
    if not 100_000 <= f.t-x.t <= 4*S:
        return "prior timing"
    if any(m.role == f.role for m in v[i+2:j]):
        return "refresh"
    roles = [m.role for m in reversed(history) if m.role != a.role]
    ordered = list(dict.fromkeys(roles))
    frequent = Counter(roles).most_common(1)[0][0]  # most recent wins ties
    k = j-i-2
    alt = ordered[1] if k else ordered[0]
    return (x, f, a, k, ordered[0], frequent, alt, len(ordered))


def opportunities(v, flow):
    for j in range(len(v)):
        d = issue(v, j)
        assert d == issue(v[:j+1], j)
        if isinstance(d, str):
            flow[d] += 1
            continue
        x, f, a, k, last, frequent, order, choices = d
        y = v[j+1] if j+1 < len(v) else None
        if not y or y.t-a.t > 4*S:
            status = "no timely observation"
        elif y.t-a.t < 100_000:
            status = "too early"
        elif y.role == a.role:
            status = "same role"
        else:
            status = "scored"
        flow["two+" if choices >= 2 else "only one", status] += 1
        yield choices, Case(x, f, a, y, k, False, None, last, frequent, order, status)


def bins(rows, end=False):
    for lo, hi in zip((0, 1, 2, 4, 8), (1, 2, 4, 8, float("inf"))):
        yield str(lo), [r for r in rows if lo*S <= (r.gap if end else r.age) < hi*S
                        and (not end or (r.f.dur > 0 and r.gap > 0))]


def p(x):
    return round(float(x), 4)


def summary(rows, panel):
    if not rows:
        return "N=0"
    n = len(rows)
    h = sum(r.hit for r in rows)
    tag = Counter(r.day for r in rows)
    out = f"{h}/{n} ({p(100*h/n)}%) days={len(tag)} sw061b={tag['sw061b']} max_s={max(r.age for r in rows)/S:.6f}"
    if panel == "A":
        b = sum(r.base for r in rows)
        return out+f" expected={p(b)} excess_pp={p(100*(h-b)/n)}"
    results = [sum(getattr(r, m) == r.y.role for r in rows) for m in ("recent", "frequent", "order")]
    disagreements = [(sum(r.hit for r in rows if r.f.role != getattr(r, m)),
                      sum(getattr(r, m) == r.y.role for r in rows if r.f.role != getattr(r, m)),
                      sum(r.f.role != getattr(r, m) for r in rows)) for m in ("recent", "frequent", "order")]
    return out+f" recent/freq/order={results} disagreements(F wins,control wins,N)={disagreements}"


def contrast(rows, exact=False):
    parts = defaultdict(list)
    for r in rows:
        parts[r.day, r.k if exact else None].append(r)
    diffs = defaultdict(list)
    for (day, k), v in sorted(parts.items()):
        arms = [[r for r in v if (r.age < 2*S) == short] for short in (True, False)]
        if all(arms):
            def rate(a, adj):
                return mean(Fraction(r.hit)-(r.base if adj else 0) for r in a)
            contrasts = [100*(rate(arms[0], adj)-rate(arms[1], adj)) for adj in (True, False)]
            diffs[day].append(contrasts)
            print("  tag, k", day, k, "Ns", list(map(len, arms)), "adjusted, raw pp", list(map(p, contrasts)))
    if not diffs:
        print("  no paired strata")
        return
    estimates = {d: [mean(z) for z in zip(*vv)] for d, vv in diffs.items()}
    avg = [mean(z) for z in zip(*estimates.values())]
    print("  equal-day mean adjusted, raw pp", list(map(p, avg)))
    if len(estimates) > 1:
        print("  adjusted omit", {d: p((len(estimates)*avg[0]-v[0])/(len(estimates)-1))
                                  for d, v in estimates.items()})


def disjoint(rows):
    used = set()
    for r in sorted(rows, key=lambda r: (r.day, r.a.t, r.a.line)):
        ids = {m.line for m in r.marks}
        if not ids & used:
            used.update(ids)
            yield r


def table(title, rows, panel, details=True):
    print("\n"+title, summary(rows, panel))
    for label, v in bins(rows):
        print("  age from", label, summary(v, panel))
    if not details:
        return
    print("  maximum age of a hit (s)", max((r.age/S for r in rows if r.hit), default=None))
    for day in sorted({r.day for r in rows}):
        print("  day", day, summary([r for r in rows if r.day == day], panel))
    for k in range(3):
        print("  k capped at", k, summary([r for r in rows if min(2, r.k) == k], panel))
    for flag in (True, False):
        print("  short", flag, summary([r for r in rows if (r.age < 2*S) == flag], panel))
    print("  duration missing", sum(r.f.dur <= 0 for r in rows))
    print("  overlap/touch", summary([r for r in rows if r.f.dur > 0 and r.gap <= 0], panel))
    for label, v in bins(rows, end=True):
        print("  end gap from", label, summary(v, panel))
    print("  IPI", summary([r for r in rows if r.pulses_ok()], panel))
    print("  disjoint", summary(list(disjoint(rows)), panel))


def analysis(groups):
    flow_a, flow_b = Counter(), Counter()
    full = [r for g in groups.values() for v in runs(g, True) for r in closed(v, flow_a)]
    pool = [(n, r) for g in groups.values() for v in runs(g, False)
            for n, r in opportunities(v, flow_b)]
    prev = [r for r in full if not r.refresh]
    options = [r for n, r in pool if n >= 2]
    choices = [r for r in options if r.reason == "scored"]
    print("Tags, groups, marks", len({g[0] for g in groups}), len(groups), sum(map(len, groups.values())))
    print("A flow", dict(flow_a), "unconditional", p(flow_a["unconditional"]))
    table("A mixed", full, "A", False)
    table("A no refresh", prev, "A")
    print("Short minus long")
    contrast(prev)
    print("Same count")
    contrast(prev, True)
    print("Disjoint")
    contrast(list(disjoint(prev)))
    table("A without 2 March", [r for r in prev if r.day != "sw061b"], "A", False)
    table("A separate", [r for r in prev if r.day in LATER], "A", False)

    print("\nB flow", dict(flow_b))
    for title, v in [("all", [r for _, r in pool]), ("two+", options)]:
        print(title, len(v), "max age s", max(r.age for r in v)/S)
        for label, vv in bins(v):
            print("  age from", label, len(vv), dict(Counter(r.reason for r in vv)))
    table("B scored two+", choices, "B")
    table("B without 2 March", [r for r in choices if r.day != "sw061b"], "B", False)
    table("B separate", [r for r in choices if r.day in LATER], "B", False)
    clean = [r for r in choices if all(u.dur > 0 and 100_000 <= w.t-u.t-u.dur <= 4*S
                                       for u, w in [(r.x, r.f), (r.a, r.y)])]
    table("B additionally require X to F and A to Y end gaps 0.1 to 4 s", clean, "B", False)
    print("B same plus F ends before A", summary([r for r in clean if r.f.dur > 0 and r.gap > 0], "B"))
    print("B order disagreements by date", dict(Counter(r.day for r in choices if r.order != r.f.role)))
    print("A and B common line quartets", len({r.marks for r in prev} & {r.marks for r in choices}))
    return full, choices


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--cases", action="store_true", help="append TSV of all scored comparisons")
    args = parser.parse_args()
    a, b = analysis(read(args.csv))
    if args.cases:
        print("panel\tx\tf\ta\ty\tage_us\tk\thit\trefresh\tbaseline")
        for panel, rows in [("A", a), ("B", b)]:
            for r in sorted(rows, key=lambda x: x.export(panel)):
                print(*r.export(panel), sep="\t")


if __name__ == "__main__":
    main()
