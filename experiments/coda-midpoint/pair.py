"""T-1704 on 091a/b. Issue on the focal tag, then audit on the pair."""

import csv
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from pathlib import Path
from statistics import median

import numpy as np
from scipy.io import loadmat

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here), str(here.parent)]
import check
import pair_voice as voice
import score

pr = voice.pr
TAGS = ("091a", "091b")
ID = {"091a": 5759, "091b": 5726}
DAY = "2015-04-01"


def windows(root):
    spans = {}
    for tag in TAGS:
        path = pr.checked(root, f"S06/sw15_{tag}prh10.mat")
        mat = loadmat(path, variable_names=["p", "fs"], squeeze_me=True)
        fs = float(mat["fs"])
        inds = np.flatnonzero(mat["p"] > 20)
        lo = max(5865 if tag == "091b" else 0, inds[0] / fs)
        hi = inds[-1] / fs
        print(tag, "depth Hz, endpoints, effective start", fs, inds[0] / fs, hi, lo)
        spans[tag] = round(lo * score.S), round(hi * score.S)
    return spans


@dataclass(frozen=True)
class Link:
    ref: int
    other: int
    lag: float
    bout: int
    attached: bool
    nearer: bool


def crosswalk(rows, index):
    # Same unique join as T-747. Preserve line IDs even with no pulse estimate.
    lines = {}
    for r in rows:
        key = r["rec"], round(r["t"], 3), r["n"]
        ids = [
            c["line"]
            for c in index[key]
            if len(c["gaps"]) >= len(r["gaps"])
            and all(abs(x - y) <= voice.JOIN_TOL for x, y in zip(c["gaps"], r["gaps"]))
        ]
        if len(ids) == 1:
            lines[r["row"]] = ids[0]
    return lines


def paired_links(root, lookup, mismatch):
    spans = windows(root)
    rows = [r for r in pr.read(root) if r["tag"] in TAGS]
    by_tag = {t: [r for r in rows if r["tag"] == t] for t in TAGS}
    source = {r["row"]: r for r in rows}
    pairs, report, marks = pr.link(rows)
    links, counts = pr.direct(pairs, marks)
    print("S01", len(rows), report, counts[TAGS])
    freq = {t: Counter(marks[t]) for t in TAGS}
    index = voice.load_s19a(root)
    lines = crosswalk(rows, index)
    ipi, why = voice.join(rows, index)
    print("S19A unique joins", len(lines), why)
    candidates = voice.any_candidate(by_tag, *TAGS)
    signatures = []
    for t in TAGS:
        pulses = [
            ipi[r["row"]]
            for r in by_tag[t]
            if r["wearer"] and r["row"] not in candidates and ipi[r["row"]] is not None
        ]
        if len(pulses) < 10:
            raise ValueError("too few reference series")
        signatures.append(median(pulses))
        print(t, "signature n, ms", len(pulses), signatures[-1])
    if abs(signatures[1] - signatures[0]) < 0.1:
        raise ValueError("no pulse contrast")

    refs, mapping, tally = {}, {}, Counter()
    directed = links[TAGS]
    used = Counter(lines[i] for d in directed for i in (d["ra"], d["rb"]) if i in lines)
    for k, bout in enumerate(pr.bouts(directed), 1):
        lags = [d["d"] for d in bout]
        print(
            "bout",
            k,
            len(bout),
            "s, b-a range",
            min(lags),
            max(lags),
            "a credited",
            sum(d["s"] == 1 for d in bout),
        )
        for d in bout:
            ids = d["ra"], d["rb"]
            if any(freq[t][c] > 1 for t, i in zip(TAGS, ids) for c in source[i]["clicks"]):
                tally["shared"] += 1
                continue
            refs[ids[0]] = d["d"]
            if any(i not in lines or used[lines[i]] != 1 for i in ids):
                tally["join"] += 1
                continue
            pair = [lines[i] for i in ids]
            if any(j in mismatch or lookup[j].b != source[i]["wearer"] for i, j in zip(ids, pair)):
                tally["role"] += 1
                continue
            attached = all(
                len(lookup[j].marks) >= 5
                and spans[t][0] <= lookup[j].t
                and lookup[j].marks[4] <= spans[t][1]
                for t, j in zip(TAGS, pair)
            )
            credited = int(d["s"] < 0)
            nearer = all(ipi[i] is not None for i in ids) and voice.nearer(
                (ipi[ids[0]] + ipi[ids[1]]) / 2, signatures[credited], signatures[1 - credited]
            )
            tally["linked"] += 1
            tally["nearer"] += nearer
            tally["within spans with five each"] += attached
            for j, other in (pair, pair[::-1]):
                mapping[j] = Link(ids[0], other, d["d"], k, attached, nearer)
    print("cross-check", tally)
    return mapping, refs


def compare(label, cases, controls=False):
    v = score.score(label, cases)
    if not cases:
        return
    for j in (0, 1):
        diffs = [c.losses()[j] - c.losses()[2] for c in cases]
        print(
            "  vs",
            "PQ"[j],
            "wins/ties/misses",
            sum(x > 0 for x in diffs),
            diffs.count(0),
            sum(x < 0 for x in diffs),
        )
    if controls:
        score.challenge(cases, v[2])


def audit(cases, lookup, mapping, refs):
    groups = defaultdict(list)
    for c in cases:
        missing = [k for k, i in zip("QPAX", c.lines) if i not in mapping]
        if missing:
            print("not paired", c.lines, "".join(missing))
            continue
        links = [mapping[i] for i in c.lines]
        groups["linked"].append(c)
        print(
            "links",
            c.lines,
            "other",
            [l.other for l in links],
            "bouts",
            [l.bout for l in links],
            "nearer",
            [l.nearer for l in links],
        )
        if not all(l.attached for l in links):
            continue
        groups["spans"].append(c)
        rest = [v for i, v in refs.items() if i not in {l.ref for l in links}]
        if len(rest) < 5:
            continue
        centre = median(rest)
        err = max(abs(l.lag - centre) for l in links)
        first = [lookup[i] for i in c.lines]
        second = [lookup[l.other] for l in links]
        leads = [x.t - a.marks[4] for q, p, a, x in (first, second)]
        print("  lag n, centre, max deviation, lead us", len(rest), centre, err, leads)
        if err > 0.020:
            continue
        groups["lag"].append(c)
        if min(leads) < 100_000 or not all(q.t < p.t < a.t < x.t for q, p, a, x in (first, second)):
            continue
        groups["order"].append(c)
        alt = [score.share(r.marks) for r in second]
        groups["other recorder"].append(replace(c, q=alt[0], p=alt[1], a=alt[2], x=alt[3]))
        if min(leads) >= 120_000:
            groups["extra lead"].append(c)
        if not all(l.nearer for l in links):
            continue
        groups["pulse"].append(c)
        if all(p.marks[4] < a.t for q, p, a, x in (first, second)):
            groups["strict"].append(c)
            groups["strict other"].append(groups["other recorder"][-1])
            if min(leads) >= 120_000:
                groups["strict extra lead"].append(c)
    for k in (
        "linked",
        "spans",
        "lag",
        "order",
        "other recorder",
        "extra lead",
        "pulse",
        "strict",
        "strict other",
        "strict extra lead",
    ):
        compare(k, groups[k], k in ("order", "pulse", "strict"))
    for b in sorted({l.bout for l in mapping.values()}):
        score.score(
            f"strict omit bout {b}",
            [c for c in groups["strict"] if all(mapping[i].bout != b for i in c.lines)],
        )


def main(root):
    path = pr.checked(root, voice.S19A)
    records = {k: v for k, v in score.retagged(path).items() if k[0] == DAY}
    if {k[1][2:] for k in records} != set(TAGS):
        raise ValueError("unexpected deployment")
    lookup = {r.line: r for rows in records.values() for r in rows}
    with path.open(encoding="utf-8-sig") as f:
        mismatch = {
            i
            for i, r in enumerate(csv.DictReader(f), 2)
            if i in lookup and lookup[i].b and int(r["IDN"]) != ID[r["Tag"][2:]]
        }
    print("focal IDN mismatches", sorted(mismatch))
    mapping, refs = paired_links(root, lookup, mismatch)
    flags = score.disputed(records)
    expected = dict(check.recount(check.read_files(path, None), lambda tag, rec: tag[2:] in TAGS))
    seen = set()
    for tag in TAGS:
        counts, raw, cases = Counter(), [], []
        subset = {k: v for k, v in records.items() if k[1] == "sw" + tag}
        rows = [r for rs in subset.values() for r in rs]
        print(
            tag,
            "records, series, marks, focal",
            len(subset),
            len(rows),
            sum(len(r.marks) for r in rows),
            sum(r.b for r in rows),
        )
        for key, rs in sorted(subset.items()):
            for c, keep in score.issue(key, rs, flags, counts, True):
                raw.append(c)
                if keep:
                    ids = (*key, *c.lines)
                    vals = (c.q, c.p, c.a, c.x, *c.losses())
                    if ids in seen or max(abs(x - y) for x, y in zip(expected[ids], vals)) > 1e-8:
                        raise ValueError(ids)
                    seen.add(ids)
                    cases.append(c)
        print("decisions", counts)
        compare("observable", raw)
        compare("screened", cases, True)
        print("already nearer", sum(abs(c.p - c.a) < abs(c.q - c.a) for c in cases))
        score.score("prior fifth before A", [c for c in cases if c.before])
        score.score("complete runs", [c for c in cases if c.complete_run])
        score.score("15 ms floor", [c for c in cases if c.gap_floor])
        audit(cases, lookup, mapping, refs)
    if seen != expected.keys():
        raise ValueError("recount mismatch")
    print("independent recount within 1e-8", len(seen))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
