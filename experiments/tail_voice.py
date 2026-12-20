"""T03. Are the clicks after a W01 closing gap the caller's own? See tail-voice-plan.md.

Standard library only. Pass Assayag et al.'s retagged table (S19A) kept outside
the checkout. IPI values are milliseconds. No downloads.
"""
import argparse
import csv
import hashlib
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median, pstdev

sys.path.insert(0, str(Path(__file__).resolve().parent))  # Allow the sibling module in isolated mode.
from closing import opening

SHA = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
DEV = {"106a": "2014-04-16", "106b": "2014-04-16", "114a": "2014-04-24", "114b": "2014-04-24",
       "119a": "2014-04-29", "119b": "2014-04-29", "061b": "2015-03-02", "078a": "2015-03-19",
       "078b": "2015-03-19", "078c": "2015-03-19", "085a": "2015-03-26", "090a": "2015-03-31", "090b": "2015-03-31"}
LATER = {"091": "2015-04-01", "097": "2015-04-07", "100": "2015-04-10",
         "115": "2016-04-24", "133": "2016-05-12", "134": "2016-05-13"}
LIMIT = {"focal": .10, "other": .05}  # largest regular IPI spread accepted, in ms


class Coda:
    def __init__(self, row, line):
        self.line, self.rec = line, row["REC"]
        self.tag = self.rec[2:6]
        self.group, self.date = (("dev", DEV[self.tag]) if self.tag in DEV else
                                 ("transfer", "2016-04-12") if self.tag == "103a" else ("spent", LATER[self.tag[:3]]))
        self.role = row["Whale"]
        self.focal = {"1.0": "focal", "0.0": "other"}.get(row["Focal"], "other")
        self.name = row["Name"]
        self.n = int(row["nClicks"])
        self.start = float(row["TsTo"])
        self.gaps = [float(row[f"ICI{k}"] or 0) for k in range(1, min(self.n, 41))]
        self.ipi = []
        for k in range(1, self.n + 1):
            try:
                v = float(row.get(f"IPI{k}", ""))
            except ValueError:
                v = 0.0
            self.ipi.append(v if 0 < v < 20 else None)
        self.id = row["codaNUM2018"]

    @property
    def times(self):
        t, out = self.start, []
        for g in self.gaps:
            out.append(t)
            t += g
        return out + [t]

    def clean_median(self):
        """Median IPI when at least three valid IPIs agree within 0.05 ms; None otherwise."""
        v = [x for x in self.ipi if x is not None]
        return median(v) if len(v) >= 3 and pstdev(v) <= .05 else None


def read(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        raise SystemExit(f"{path.name} differs from the release in SOURCES.md")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return [Coda(row, i + 2) for i, row in enumerate(csv.DictReader(stream))]


def dedupe(events):
    """One view per coda and day: equal length, every gap within 2 ms on another tag.
    Keep the focal view, else the first in file order."""
    seen, kept, dropped = defaultdict(list), [], Counter()
    for e in sorted(events, key=lambda e: (e.focal != "focal", e.line)):
        if any(e.tag != o.tag and max(abs(x - y) for x, y in zip(e.gaps, o.gaps)) < .002
               for o in seen[e.date, e.n]):
            dropped[e.group] += 1
            continue
        seen[e.date, e.n].append(e)
        kept.append(e)
    return kept, dropped


def assay(c, k, m, floor, mult, limit, robust=0):
    """Voice statistics of the tail k+1..n against the regular clicks 1..k.
    robust (post hoc sensitivity): drop up to that many regular clicks whose IPI is
    more than 15% from the regular median instead of excluding the whole coda."""
    reg = c.ipi[:k]
    if any(x is None for x in c.ipi):
        return dict(why="missing IPI")
    med_all = median(reg)
    odd = [i for i, x in enumerate(reg) if abs(x / med_all - 1) > .15]
    if len(odd) > robust:
        return dict(why="regular IPI spread > 15%")
    keep = [i for i in range(k) if i not in odd]
    reg = [c.ipi[i] for i in keep]
    sd = pstdev(reg)
    if sd > limit[c.focal]:
        return dict(why=f"regular IPI sd > {limit[c.focal]}")
    mp = min(m, 3)
    core, last = reg[:len(reg) - mp], reg[len(reg) - mp:]
    tail = c.ipi[k:]
    med_core, med_tail = median(core), median(tail)
    d1, d0 = abs(med_tail - med_core), abs(median(last) - med_core)
    t = max(floor, mult * max(sd, .02))
    return dict(sd=sd, d1=d1, d0=d0, t=t, far1=d1 > t, far0=d0 > t, m=m, below=med_tail < med_core,
                drift=median(reg[-3:]) - median(reg[:3]),
                plausible=abs(med_tail / med_core - 1) <= .25, med_core=med_core, med_tail=med_tail,
                tail_gaps=[round(g * 1000) for g in c.gaps[k:]], trigger=round(c.gaps[k - 1] * 1000))


def power(valid, by_rec):
    """Post hoc (plan challenge 2): can IPI tell this caller from the other labeled
    voices in the same recording? A voice is a role with at least five clean codas."""
    present = detectable = far_detectable = 0
    for c, x in valid:
        voices = defaultdict(list)
        for o in by_rec[c.rec]:
            if o.role != c.role and o.clean_median() is not None:
                voices[o.role].append(o.clean_median())
        seps = [abs(median(v) - x["med_core"]) for v in voices.values() if len(v) >= 5]
        if seps:
            present += 1
            if min(seps) > .10:
                detectable += 1
                far_detectable += x["far1"]
    return present, detectable, far_detectable


def population_a(codas):
    """W01's closing gap, verbatim: returns events and the flow of exclusions."""
    out, flow = [], Counter()
    for c in codas:
        flow["codas"] += 1
        if c.n < 9:
            flow["fewer than 9 clicks"] += 1
        elif len(c.gaps) != c.n - 1:
            flow["more than 40 clicks"] += 1
        elif opening(c.gaps) is None:
            flow["opening not eligible"] += 1
        else:
            # Reproduce the export step of closing.py before the second check.
            c.gaps = [round(x, 7) for x in c.gaps]
            if opening(c.gaps) is None or max(c.gaps[:2]) > .23 + 1e-10:
                flow["opening not eligible"] += 1
            else:
                k = next((i + 1 for i in range(7, len(c.gaps)) if c.gaps[i] >= .100), None)
                if k is None:
                    flow["no closing gap"] += 1
                else:
                    c.k, c.m = k, c.n - k
                    out.append(c)
    return out, flow


def population_b(codas):
    """Extension: every coda whose final gap is >= 1.5 times the median earlier gap and >= 60 ms."""
    out = []
    for c in codas:
        if 4 <= c.n <= 40 and len(c.gaps) == c.n - 1 and min(c.gaps) > 0 and c.gaps[-1] >= max(1.5 * median(c.gaps[:-1]), .060):
            c.k, c.m = c.n - 1, 1
            out.append(c)
    return out, Counter()


def binom(up, down):
    """Two-sided exact binomial probability of a split at least as lopsided."""
    n = up + down
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(min(up, down) + 1)) / 2 ** n) if n else 1.0


def summarize(label, rows, by_rec, details):
    """Apply the frozen rule to (event, assay) pairs and print the misses."""
    valid = [(c, x) for c, x in rows if "why" not in x]
    excluded = Counter(x["why"] for _, x in rows if "why" in x)
    print(f"[{label}] events {len(rows)} = valid {len(valid)} + excluded {sum(excluded.values())} {dict(excluded)}")
    far = [(c, x) for c, x in valid if x["far1"]]
    plausible = [(c, x) for c, x in far if x["plausible"]]
    place = sum(x["far0"] for _, x in valid)
    up, down = sum(x["d1"] > x["d0"] for _, x in valid), sum(x["d1"] < x["d0"] for _, x in valid)
    p = binom(up, down)
    if valid:
        print(f"[{label}] valid by date {dict(sorted(Counter(c.date for c, _ in valid).items()))}; "
              f"W01 within two {sum(c.m - 1 <= 2 for c, _ in valid)}/{len(valid)}; "
              f"tail size {dict(sorted(Counter(min(x['m'], 3) for _, x in valid).items()))}")
        print(f"[{label}] far {len(far)} ({len(far) / len(valid):.1%}), plausible {len(plausible)} ({len(plausible) / len(valid):.1%}); "
              f"placebo far {place} ({place / len(valid):.1%}); paired up {up} down {down} exact p {p:.4f}")
        present, detectable, far_d = power(valid, by_rec)
        drifts = sorted(x["drift"] for _, x in valid)
        print(f"[{label}] post hoc: tail IPI below core {sum(x['below'] for _, x in valid)}/{len(valid)}; within-coda IPI change "
              f"(last three regular minus first three) median {median(drifts):+.4f} ms, negative {sum(d < 0 for d in drifts)}/{len(drifts)}; "
              f"another labeled voice present in {present}, more than 0.10 ms from the caller in {detectable}, far among those {far_d}")
    if details:
        for c, x in valid:
            t = c.times[c.k]
            partners = [o.clean_median() for o in by_rec[c.rec]
                        if o.role != c.role and o.clean_median() is not None and any(abs(u - t) <= .5 for u in o.times)]
            near = " ".join(f"{v:.3f}" for v in partners if abs(v - x["med_tail"]) <= .05)
            own = [v for o in by_rec[c.rec] if o is not c and o.role == c.role for v in [o.clean_median()] if v is not None]
            voices = defaultdict(list)
            for o in by_rec[c.rec]:
                if o.role != c.role and o.clean_median() is not None:
                    voices[o.role].append(o.clean_median())
            seps = sorted(abs(median(v) - x["med_core"]) for v in voices.values() if len(v) >= 5)
            print(f"  event {c.group} {c.date} {c.rec} line {c.line} id {c.id} {c.focal} role {c.role} {c.name} n={c.n} k={c.k} m={x['m']} "
                  f"sd={x['sd']:.4f} core={x['med_core']:.4f} tail={x['med_tail']:.4f} d0={x['d0']:.4f} d1={x['d1']:.4f} T={x['t']:.3f} "
                  f"far={int(x['far1'])} placebo={int(x['far0'])} plausible={int(x['plausible'])} "
                  f"partner<=.05:[{near}] self<=.05:{int(any(abs(v - x['med_tail']) <= .05 for v in own))} "
                  f"voices' separation from core {[round(s, 3) for s in seps]} "
                  f"trigger={x['trigger']}ms tailgaps={x['tail_gaps']}")
    return dict(valid=len(valid), plausible=len(plausible), placebo=place, p=p, rows=valid)


def controls(codas):
    """Assay checks: per-click estimates exist, and IPI separates labeled voices."""
    spread, zero, outlier = defaultdict(list), Counter(), Counter()
    clean, named = defaultdict(list), defaultdict(list)
    for c in codas:
        v = [x for x in c.ipi if x is not None]
        if len(v) >= 5 and len(v) == c.n:
            sd, med = pstdev(v), median(v)
            spread[c.focal].append(sd)
            zero[c.focal] += sd == 0
            outlier[c.focal] += any(abs(x - med) > max(.10, 3 * max(sd, .02)) for x in v)
        if c.clean_median() is not None:
            clean[c.rec, c.role].append(c.clean_median())
            if c.focal == "focal":
                named[c.name].append(c.clean_median())
    for kind in ("focal", "other"):
        s = sorted(spread[kind])
        print(f"[assay] {kind}: codas {len(s)}, within-coda IPI sd median {median(s):.4f} ms, 90% {s[int(.9 * len(s))]:.4f} ms; "
              f"exactly zero spread {zero[kind]}; one click beyond T {outlier[kind]}")
    recs = defaultdict(dict)
    for (rec, role), v in clean.items():
        if len(v) >= 5:
            recs[rec][role] = median(v)
    gaps = [abs(x - y) for roles in recs.values() for r in roles for s in roles if r < s for x, y in [(roles[r], roles[s])]]
    print(f"[assay] role pairs with >= 5 clean codas each in a recording: {len(gaps)}; median separation {median(gaps):.3f} ms; "
          f"closer than 0.10 ms {sum(g < .10 for g in gaps) / len(gaps):.1%}; closer than 0.05 ms {sum(g < .05 for g in gaps) / len(gaps):.1%}")
    names = {k: median(v) for k, v in named.items() if len(v) >= 20}
    ng = sorted(abs(names[a] - names[b]) for a in names for b in names if a < b)
    print(f"[assay] named wearers with >= 20 clean focal codas: {sorted((k, round(v, 3)) for k, v in names.items())}; "
          f"pairwise separations {len(ng)}: closer than 0.10 ms {sum(g < .10 for g in ng)}, median {median(ng):.3f} ms")


def decide(results):
    dev, dev2 = results["development focal"], results["development non-focal"]
    spent = [results["spent focal"], results["spent non-focal"]]
    share = lambda r: r["plausible"] / r["valid"] if r["valid"] else float("nan")
    share_sp = sum(r["plausible"] for r in spent) / max(1, sum(r["valid"] for r in spent))
    floor = dev["valid"] >= 30
    supported = floor and share(dev) >= .20 and dev["placebo"] / dev["valid"] <= .05 and dev["p"] <= .05 and share(dev2) >= .10 and share_sp >= .10
    refuted = floor and share(dev) <= .10 and dev["p"] > .05 and share(dev2) <= .10
    verdict = "partner reading supported" if supported else "partner reading refuted" if refuted else "inconclusive"
    print(f"[decision] support floor 30: {'met' if floor else 'NOT met'} ({dev['valid']} valid development focal events); "
          f"far-plausible share focal {share(dev):.1%}, non-focal {share(dev2):.1%}, spent {share_sp:.1%}; "
          f"placebo {dev['placebo'] / max(1, dev['valid']):.1%}; paired p {dev['p']:.4f} -> {verdict}")
    present, detectable, far_d = power(dev["rows"], BY_REC)
    print(f"[decision] post hoc resolving power: another labeled voice is present in {present} of {dev['valid']} development focal events "
          f"and more than 0.10 ms from the caller in {detectable}; far among those {far_d}. A partner's click could pass unnoticed "
          f"in {dev['valid'] - detectable} events.")
    return verdict


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("table", type=Path, help="dswp-2014-2016-retagged-maor-2025.csv outside the checkout")
    ap.add_argument("--details", action="store_true")
    ap.add_argument("--population", choices=("A", "B"), default="A")
    ap.add_argument("--keep-duplicates", action="store_true", help="sensitivity: keep every tag view")
    ap.add_argument("--focal-limit", type=float, default=.10, help="sensitivity: focal regular-SD limit in ms")
    ap.add_argument("--floor", type=float, default=.10, help="sensitivity: absolute floor in ms")
    ap.add_argument("--mult", type=float, default=3.0, help="sensitivity: SD multiplier")
    ap.add_argument("--robust", type=int, default=0,
                    help="post hoc sensitivity: regular clicks with pulse-count errors dropped from the reference, at most this many")
    a = ap.parse_args()
    global BY_REC
    codas = read(a.table)
    BY_REC = defaultdict(list)
    for c in codas:
        BY_REC[c.rec].append(c)
    events, flow = (population_a if a.population == "A" else population_b)(codas)
    print(f"[flow] {a.population}: {dict(flow) if flow else 'codas ' + str(len(codas))}; selected {len(events)} by group/focal "
          f"{dict(sorted(Counter((c.group, c.focal) for c in events).items()))}")
    kept, dropped = (events, Counter()) if a.keep_duplicates else dedupe(events)
    print(f"[flow] duplicate views dropped {dict(dropped)}; kept {len(kept)}")
    rows = [(c, assay(c, c.k, c.m, a.floor, a.mult, dict(LIMIT, focal=a.focal_limit), a.robust)) for c in kept]
    results = {}
    for label, pick in (("development focal", lambda c: c.group == "dev" and c.focal == "focal"),
                        ("development non-focal", lambda c: c.group == "dev" and c.focal != "focal"),
                        ("spent focal", lambda c: c.group == "spent" and c.focal == "focal"),
                        ("spent non-focal", lambda c: c.group == "spent" and c.focal != "focal"),
                        ("transfer", lambda c: c.group == "transfer")):
        results[label] = summarize(label, [(c, x) for c, x in rows if pick(c)], BY_REC, a.details)
    if a.population == "A":
        big = Counter(c.date for c, x in rows if c.group == "dev" and c.focal == "focal" and "why" not in x).most_common(1)
        if big:
            rest = [x for c, x in rows if c.group == "dev" and c.focal == "focal" and "why" not in x and c.date != big[0][0]]
            print(f"[decision] without {big[0][0]}: valid {len(rest)}, far-plausible {sum(x['far1'] and x['plausible'] for x in rest)}")
        decide(results)
        controls(codas)


if __name__ == "__main__":
    main()
