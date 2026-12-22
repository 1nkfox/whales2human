"""W02 held test for data holders: the frozen W02 rule, run privately on unreleased tags.

Plan: experiments/w02-steward/plan.md. The rule is experiments/w02-later-plan.md as
implemented by experiments/w02_later.py at the #876 merge (26405685). The selection and
scoring functions below are copied from that file; only the input reading differs.

    python3 -I w02_steward.py --inventory INPUT_DIR   # outcome-blind trip counts, run as often as needed
    python3 -I w02_steward.py --score INPUT_DIR       # once: aggregate counts and the verdict

INPUT_DIR holds tags.csv, codas.csv and one depth file per tag (schema in README.md).
The script prints aggregates only. It writes no file and has no option to print trips,
times, depths, tag keys, coda keys, locations or identities. Python 3.9+, NumPy, SciPy;
no network.
"""
import argparse
import csv
import datetime
import hashlib
import math
import platform
import re
import sys
from collections import defaultdict, Counter
from itertools import product
from math import comb
from pathlib import Path
from statistics import mean

import numpy as np
import scipy
from scipy.ndimage import median_filter
from scipy.stats import beta, fisher_exact

RULE = "experiments/w02_later.py at the #876 merge (26405685)"
SUBSTITUTE = True  # amendment 1 of w02-later-plan.md (as in w02_later.py)
# Every date of S06 v2, S01 and S19A; all already scored for W02 or F04 (plan, "Which tags qualify").
SPENT_DATES = {"2014-04-16", "2014-04-24", "2014-04-29", "2015-03-02", "2015-03-19", "2015-03-26",
               "2015-03-31", "2015-04-01", "2015-04-07", "2015-04-10", "2016-04-12", "2016-04-24",
               "2016-05-12", "2016-05-13"}
# The 27 S06 v2 prh deployments.
S06_V2 = {"sw106a", "sw106b", "sw114a", "sw114b", "sw119a", "sw119b", "sw061a", "sw061b", "sw061c",
          "sw078a", "sw078b", "sw078c", "sw085a", "sw090a", "sw090b", "sw090c", "sw091a", "sw091b",
          "sw097a", "sw100a", "sw100b", "sw103a", "sw115a", "sw115b", "sw133a", "sw133b", "sw134a"}
REQUEST_TRIPS, REQUEST_DATES = 20, 3  # plan, "How large a run must be" (after G1)
SHARED_S = 120.0  # G1: fifth clicks within 120 s on a common clock (w02_later_review2.py, section 3)
ORDER = {"HELD": 3, "WEAKENED": 2, "FAILED": 1}


# ------------------------------------------------------------------ input reading (new)

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def num(x, what):
    x = x.strip()
    if x in ("", "nan", "NaN", "NA", "na"):
        return math.nan
    try:
        return float(x)
    except ValueError:
        raise SystemExit(f"{what}: not a number") from None


def s06_name(tag):
    m = re.fullmatch(r"sw(?:1[4-6]_?)?(\d{3}[a-z])", tag.strip().lower())
    return m is not None and "sw" + m.group(1) in S06_V2


def read_inputs(folder):
    folder = Path(folder)
    files = {"tags.csv": folder / "tags.csv", "codas.csv": folder / "codas.csv"}
    meta = []
    with open(files["tags.csv"], newline="", encoding="utf-8-sig") as fh:
        rd = csv.DictReader(fh)
        miss = {"tag", "date", "depth_file", "fs_hz"} - set(rd.fieldnames or [])
        if miss:
            raise SystemExit(f"tags.csv: missing columns {sorted(miss)}")
        for k, r in enumerate(rd, start=2):
            try:
                date = datetime.date.fromisoformat(r["date"].strip()).isoformat()
            except ValueError:
                raise SystemExit(f"tags.csv line {k}: date must be YYYY-MM-DD") from None
            fs = num(r["fs_hz"], f"tags.csv line {k} fs_hz")
            if not fs > 0:
                raise SystemExit(f"tags.csv line {k}: fs_hz must be positive")
            t0 = num(r.get("t0_s") or "0", f"tags.csv line {k} t0_s")
            rel = num(r.get("release_s") or "", f"tags.csv line {k} release_s")
            off = num(r.get("clock_offset_s") or "", f"tags.csv line {k} clock_offset_s")
            meta.append({"tag": r["tag"].strip(), "date": date, "fs": fs, "t0": 0.0 if math.isnan(t0) else t0,
                         "release": None if math.isnan(rel) else rel, "offset": None if math.isnan(off) else off,
                         "path": folder / r["depth_file"].strip()})
    keys = [m["tag"] for m in meta]
    if len(set(keys)) != len(keys) or "" in keys:
        raise SystemExit("tags.csv: tag keys must be unique and non-empty")
    for m in meta:
        files[f"depth:{m['tag']}"] = m["path"]
    calls, seen = defaultdict(list), set()
    with open(files["codas.csv"], newline="", encoding="utf-8-sig") as fh:
        rd = csv.DictReader(fh)
        miss = {"tag", "coda_id", "wearer", "start_s", "ici_s"} - set(rd.fieldnames or [])
        if miss:
            raise SystemExit(f"codas.csv: missing columns {sorted(miss)}")
        for k, r in enumerate(rd, start=2):
            tag = r["tag"].strip()
            if tag not in keys:
                raise SystemExit(f"codas.csv line {k}: tag not in tags.csv")
            cid = r["coda_id"].strip()
            if not cid or cid in seen:
                raise SystemExit(f"codas.csv line {k}: coda_id must be unique and non-empty")
            seen.add(cid)
            w = r["wearer"].strip()
            if w not in ("1", "0", ""):
                raise SystemExit(f"codas.csv line {k}: wearer must be 1, 0 or blank")
            ici = [num(x, f"codas.csv line {k} ici_s") for x in r["ici_s"].split()]
            n = int(r["n_clicks"]) if (r.get("n_clicks") or "").strip() else len(ici) + 1
            t = num(r["start_s"], f"codas.csv line {k} start_s")
            if math.isnan(t):
                raise SystemExit(f"codas.csv line {k}: start_s missing")
            calls[tag].append({"row": cid, "ord": k, "tag": tag, "t": t, "n": n, "ici": ici,
                               "whale": "1" if w == "1" else "0", "end": t + sum(ici)})
    for v in calls.values():
        v.sort(key=lambda c: (c["t"], c["ord"]))
    return meta, calls, files


def read_depth(path):
    vals = []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rd = csv.reader(fh)
        head = next(rd, None)
        if not head or head[0].strip() != "depth_m":
            raise SystemExit("depth file: first line must be the header depth_m")
        for k, r in enumerate(rd, start=2):
            vals.append(num(r[0] if r else "", f"depth file line {k}"))
    if len(vals) < 2:
        raise SystemExit("depth file: too few samples")
    return np.array(vals, float)


# ------------------------------------------------------------------ frozen rule (copied from w02_later.py)

def load_depth(raw, fs, release):
    """w02_later.load_depth: dev path (release flag, stop 30 s before) or the 60 s rule."""
    raw = np.asarray(raw, float).copy()
    if release is not None:
        raw = raw[:round(fs * (release - 30))]
    raw[0] = raw[1]
    w = 2 * round(0.25 * fs) + 1  # 5 samples at 10 Hz, as in dive.py
    good = np.isfinite(raw)
    filled = np.where(good, raw, np.interp(np.arange(len(raw)), np.flatnonzero(good), raw[good]))
    depth = np.roll(median_filter(filled, w, mode="nearest"), w // 2)
    depth[:w - 1] = np.nan
    depth[~good] = np.nan
    end = len(depth)
    if release is None:  # attachment window: 60 s after the last sample deeper than 10 m
        deep = np.flatnonzero(depth > 10)
        end = min(end, int(deep[-1]) + round(60 * fs) + 1) if len(deep) else 0
    return {"fs": fs, "depth": depth, "end": end}


def same(a, b, tol=0.003):
    return a["n"] == b["n"] and all(abs(x - y) <= tol for x, y in zip(a["ici"][:4], b["ici"][:4]))


def duplicates(calls, tags, dates):
    dup = set()
    for x in tags:
        for y in tags:
            if x >= y or dates.get(x) != dates.get(y) or not calls.get(x) or not calls.get(y):
                continue
            dts = np.array([b["t"] - a["t"] for a in calls[x] for b in calls[y]
                            if a["n"] >= 5 and same(a, b)])
            if len(dts) < 5:
                continue
            bins = np.floor(dts / 2.0)
            vals, cnt = np.unique(bins, return_counts=True)
            centre = (vals[np.argmax(cnt)] + 0.5) * 2.0
            near = dts[np.abs(dts - centre) <= 1.0]
            if len(near) < 5:
                continue
            off = float(np.median(near))
            for a in calls[x]:
                if a["whale"] != "1" or a["n"] < 5:
                    continue
                for b in calls[y]:
                    if b["whale"] == "1" and abs(b["t"] - a["t"] - off) <= 2 and same(a, b):
                        dup.add(a["row"])
                        dup.add(b["row"])
    return dup


def conflicts(calls):
    """Amendment 2: a wearer row with a click within 1 ms of a click of ANY other row on its tag."""
    def clicks(c):
        return c["t"] + np.concatenate([[0.0], np.cumsum(c["ici"])])

    bad = set()
    for v in calls.values():
        for c in v:
            if c["whale"] != "1":
                continue
            kc = clicks(c)
            for o in v:
                if o is c or abs(o["t"] - c["t"]) > 30:
                    continue
                if np.min(np.abs(kc[:, None] - clicks(o)[None, :])) <= 0.001:
                    bad.add(c["row"])
                    break
    return bad


def events(calls, deps, tags, dates, excluded, outcomes=True):
    """w02_later.events. With outcomes=False the 1,200 s outcome is not computed (inventory)."""
    out, log = [], defaultdict(int)
    for tag in tags:
        rec = deps[tag]
        fs, depth, end, t0 = rec["fs"], rec["depth"], rec["end"], rec["t0"]
        L5, H, cov = round(5 * fs), round(1200 * fs), round(1205 * fs)
        near = np.nan_to_num(depth[:end], nan=99.0) <= 10
        vis = np.convolve(near.astype(int), np.ones(L5, int), "valid") == L5
        vstart = np.flatnonzero(vis)
        taken_excursion = set()
        for c in calls.get(tag, []):
            if c["whale"] != "1" or c["n"] < 5:
                continue
            span = sum(c["ici"][:4])
            if len(c["ici"]) < 4 or not math.isfinite(span):  # plan step 3: four first gaps finite
                log["wearer row without four finite gaps"] += 1
                continue
            fifth = math.floor(fs * (c["t"] + span - t0))
            if fifth < 0 or fifth >= end or not np.isfinite(depth[fifth]) or depth[fifth] <= 10:
                continue
            exc = int(np.searchsorted(vstart, fifth))  # number of visit starts before the fifth click
            if exc in taken_excursion:
                continue
            if c["row"] in excluded:
                log["eligible call excluded (duplicate or conflict)"] += 1
                if not SUBSTITUTE:
                    taken_excursion.add(exc)
                continue
            taken_excursion.add(exc)
            if fifth + cov > end:
                log["first call without 1205 s coverage"] += 1
                continue
            i6, i1 = round((c["t"] - 6 - t0) * fs), round((c["t"] - 1 - t0) * fs)
            speed = (depth[i1] - depth[i6]) / 5 if i6 >= 0 else math.nan
            e = {"date": dates.get(tag, "?"), "tag": tag, "row": c["row"], "span": span,
                 "z5": float(depth[fifth]), "speed": speed, "fast": int(span < 0.5),
                 "descending": int(speed >= 0.9), "t5": c["t"] + span}
            if outcomes:
                ahead = vstart[(vstart >= fifth) & (vstart < fifth + H)]
                nxt = vstart[vstart >= fifth]
                e["away"] = int(len(ahead) == 0)
                e["return_min"] = (nxt[0] - fifth) / fs / 60 if len(nxt) else math.nan
            out.append(e)
    return out, log


def summary(ev):
    fa = sum(e["away"] for e in ev if e["fast"])
    fn = sum(e["fast"] for e in ev)
    sa = sum(e["away"] for e in ev if not e["fast"])
    sn = len(ev) - fn
    correct = sum(e["fast"] == e["away"] for e in ev)
    p = fisher_exact([[fa, fn - fa], [sa, sn - sa]], alternative="greater")[1] if fn and sn else math.nan
    diff = (fa / fn if fn else math.nan) - (sa / sn if sn else math.nan)
    return fa, fn, sa, sn, correct, p, diff


def verdict(ev):
    fa, fn, sa, sn, correct, p, diff = summary(ev)
    if len(ev) < 10 or fn < 3 or sn < 3 or len({e["date"] for e in ev}) < 3:
        return "INSUFFICIENT"
    if diff >= 0.5 and correct >= 0.8 * len(ev) and p <= 0.05:
        return "HELD"
    if diff < 0.25 or p > 0.20:
        return "FAILED"
    return "WEAKENED"


def exchange(rows):
    """dive.report: exact within-tag exchange distribution of correct sound forecasts."""
    distribution = Counter({0: 1})
    for tag in sorted({r["tag"] for r in rows}):
        group = [r for r in rows if r["tag"] == tag]
        n = len(group)
        fast = sum(r["fast"] for r in group)
        away = sum(r["away"] for r in group)
        ways = Counter()
        for both in range(max(0, away + fast - n), min(fast, away) + 1):
            ways[n - fast - away + 2 * both] = comb(away, both) * comb(n - away, fast - both)
        updated = Counter()
        for a, x in distribution.items():
            for b, y in ways.items():
                updated[a + b] += x * y
        distribution = updated
    total = sum(distribution.values())
    expected = sum(k * v for k, v in distribution.items()) / total
    sound = sum(r["fast"] == r["away"] for r in rows)
    reach = sum(v for k, v in distribution.items() if k >= sound)
    return expected, reach, total


# ------------------------------------------------------------------ guard G1 (fixed in the plan)

def pair_offsets(calls, tags, dates):
    """Clock offset t_y - t_x per same-date tag pair, estimated exactly as in duplicates()."""
    offs = {}
    for x in tags:
        for y in tags:
            if x >= y or dates.get(x) != dates.get(y) or not calls.get(x) or not calls.get(y):
                continue
            dts = np.array([b["t"] - a["t"] for a in calls[x] for b in calls[y]
                            if a["n"] >= 5 and same(a, b)])
            if len(dts) < 5:
                continue
            bins = np.floor(dts / 2.0)
            vals, cnt = np.unique(bins, return_counts=True)
            centre = (vals[np.argmax(cnt)] + 0.5) * 2.0
            near = dts[np.abs(dts - centre) <= 1.0]
            if len(near) >= 5:
                offs[(x, y)] = float(np.median(near))
    return offs


def g1_keep(ev, meta, offs):
    """Trips kept by G1: one per shared descent (keep the earlier); unaligned tag pairs keep one tag."""
    order = {m["tag"]: i for i, m in enumerate(meta)}
    hold = {m["tag"]: m["offset"] for m in meta}
    by_tag = defaultdict(list)
    for i, e in enumerate(ev):
        by_tag[e["tag"]].append(i)
    dropped_tags, drop, merged, unaligned = set(), set(), 0, 0
    tags = sorted(by_tag, key=lambda t: order[t])
    pairs = [(x, y) for i, x in enumerate(tags) for y in tags[i + 1:] if ev[by_tag[x][0]]["date"] == ev[by_tag[y][0]]["date"]]
    aligned = []
    for x, y in pairs:
        if hold[x] is not None and hold[y] is not None:
            off = hold[x] - hold[y]  # common = t + offset, so t_y - t_x = offset_x - offset_y
        elif (x, y) in offs:
            off = offs[(x, y)]
        elif (y, x) in offs:
            off = -offs[(y, x)]
        else:
            off = None
        if off is None:
            if x in dropped_tags or y in dropped_tags:  # plan amendment 1: a dropped tag no longer competes
                continue
            unaligned += 1
            nx, ny = len(by_tag[x]), len(by_tag[y])
            dropped_tags.add(y if nx >= ny else x)
        else:
            aligned.append((x, y, off))
    for x, y, off in aligned:
        if x in dropped_tags or y in dropped_tags:
            continue
        for i in by_tag[x]:
            for j in by_tag[y]:
                sep = (ev[j]["t5"] - off) - ev[i]["t5"]
                if abs(sep) <= SHARED_S:
                    merged += 1
                    drop.add(j if sep > 0 else i)
    keep = [e for i, e in enumerate(ev) if i not in drop and e["tag"] not in dropped_tags]
    return keep, {"linked pairs": merged, "unaligned tag pairs with trips": unaligned,
                  "tags dropped as unaligned": len(dropped_tags)}


def outcome(v_all, v_g1):
    if "INSUFFICIENT" in (v_all, v_g1):
        return "INSUFFICIENT"
    return min((v_all, v_g1), key=lambda v: ORDER[v])


# ------------------------------------------------------------------ run

def run(folder, allow_spent=False, outcomes=True):
    meta, calls, files = read_inputs(folder)
    spent = [m for m in meta if m["date"] in SPENT_DATES or s06_name(m["tag"])]
    if spent and not allow_spent:
        raise SystemExit(f"refused: {len(spent)} tag(s) on a spent date or named like an S06 v2 deployment "
                         "(plan, 'Which tags qualify'). Remove them; nothing was computed.")
    tags = [m["tag"] for m in meta]
    dates = {m["tag"]: m["date"] for m in meta}
    deps = {}
    for m in meta:
        d = load_depth(read_depth(m["path"]), m["fs"], None if m["release"] is None else m["release"] - m["t0"])
        d["t0"] = m["t0"]
        deps[m["tag"]] = d
    excluded = duplicates(calls, tags, dates) | conflicts(calls)
    ev, log = events(calls, deps, tags, dates, excluded, outcomes)
    offs = pair_offsets(calls, tags, dates)
    kept, g1 = g1_keep(ev, meta, offs)
    hashes = {k: sha(p) for k, p in files.items()}
    return {"meta": meta, "events": ev, "kept": kept, "log": log, "g1": g1, "hashes": hashes,
            "spent": len(spent), "calls": calls, "excluded": excluded}


def labels(ev, meta):
    ds = sorted({m["date"] for m in meta})
    return {d: f"D{i + 1} ({d[:4]})" for i, d in enumerate(ds)}


def header(res, mode):
    me = Path(__file__).resolve()
    print(f"W02 holder run · {mode} · rule {RULE}")
    print(f"runner sha256 {sha(me)} · Python {platform.python_version()}, NumPy {np.__version__}, SciPy {scipy.__version__}")
    meta = res["meta"]
    print(f"inputs: {len(meta)} tags on {len({m['date'] for m in meta})} dates; "
          f"years {', '.join(sorted({m['date'][:4] for m in meta}))}")
    hs = res["hashes"]
    print(f"  tags.csv  {hs['tags.csv']}")
    print(f"  codas.csv {hs['codas.csv']}")
    for i, h in enumerate(sorted(v for k, v in hs.items() if k.startswith("depth:"))):
        print(f"  depth file {i + 1}: {h}")
    digest = hashlib.sha256("\n".join(sorted(hs.values())).encode()).hexdigest()
    print(f"  inputs digest {digest}")
    if res["spent"]:
        print(f"SPENT DATES: {res['spent']} tag(s) are on already-scored dates. This is a replay, NOT a held test.")
    else:
        print("fresh-date check: 0 tags on the 14 spent dates or named like an S06 v2 deployment")
    nwear = sum(c["whale"] == "1" for v in res["calls"].values() for c in v)
    nother = sum(c["whale"] != "1" for v in res["calls"].values() for c in v)
    print(f"codas: {nwear} wearer rows, {nother} other or unattributed rows; "
          f"{len(res['excluded'])} rows excluded by the duplicate and click-conflict screens")
    print("selection: " + ("; ".join(f"{k} {v}" for k, v in sorted(res["log"].items())) or "no exclusions"))
    g = res["g1"]
    print(f"G1 shared descents: {g['linked pairs']} linked trip pairs, {g['unaligned tag pairs with trips']} "
          f"unaligned same-date tag pairs with trips, {g['tags dropped as unaligned']} tags dropped")


def inventory(res):
    header(res, "INVENTORY (outcome-blind)")
    lab = labels(res["events"], res["meta"])
    ev, kept = res["events"], res["kept"]
    print("\nper date: trips (fast, slower) · after G1")
    for d, name in sorted(lab.items()):
        x = [e for e in ev if e["date"] == d]
        k = [e for e in kept if e["date"] == d]
        print(f"  {name}: {len(x)} ({sum(e['fast'] for e in x)}, {len(x) - sum(e['fast'] for e in x)}) · "
              f"{len(k)} ({sum(e['fast'] for e in k)}, {len(k) - sum(e['fast'] for e in k)})")
    for name, v in (("all trips", ev), ("after G1", kept)):
        nf = sum(e["fast"] for e in v)
        nd = len({e["date"] for e in v})
        floor = len(v) >= 10 and nf >= 3 and len(v) - nf >= 3 and nd >= 3
        print(f"{name}: {len(v)} trips ({nf} fast, {len(v) - nf} slower) on {nd} dates; "
              f"frozen floor (10 trips, 3 fast, 3 slower, 3 dates) {'met' if floor else 'NOT met'}")
    nd = len({e["date"] for e in kept})
    ok = len(kept) >= REQUEST_TRIPS and nd >= REQUEST_DATES
    print(f"plan request ({REQUEST_TRIPS} trips after G1 on {REQUEST_DATES} or more dates): {'met' if ok else 'NOT met'}")
    trips = "\n".join(sorted(f"{e['tag']},{e['row']},{e['fast']}" for e in ev))
    print(f"trip-list commitment sha256 {hashlib.sha256(trips.encode()).hexdigest()}")


def line(v):
    if not v:
        return "0 trips"
    fa, fn, sa, sn, ok, p, diff = summary(v)
    mv = sum(e["descending"] == e["away"] for e in v)
    return (f"{len(v)} trips on {len({e['date'] for e in v})} dates; fast {fa}/{fn} away, slower {sa}/{sn} away; "
            f"difference {diff:+.3f}; sound {ok}/{len(v)}; movement {mv}/{len(v)}; Fisher one-sided p {p:.4g}; "
            f"{verdict(v)}")


def score(res):
    header(res, "SCORE (run once)")
    ev, kept = res["events"], res["kept"]
    lab = labels(ev, res["meta"])
    print("\nper date: trips · fast away/fast · slower away/slower · sound correct · movement correct")
    for d, name in sorted(lab.items()):
        x = [e for e in ev if e["date"] == d]
        if not x:
            print(f"  {name}: 0 trips")
            continue
        fa, fn, sa, sn, ok, _, _ = summary(x)
        print(f"  {name}: {len(x)} · {fa}/{fn} · {sa}/{sn} · {ok} · {sum(e['descending'] == e['away'] for e in x)}")
    v_all, v_g1 = verdict(ev), verdict(kept)
    print(f"\nFROZEN RULE, all trips: {line(ev)}")
    print(f"FROZEN RULE, after G1:  {line(kept)}")
    print(f"CALLER OUTCOME (weaker of the two): {outcome(v_all, v_g1)}")
    if res["spent"]:
        print("  (spent dates: a replay, not a held test)")
    print("\nreported, not deciding:")
    if ev:
        ok = sum(e["fast"] == e["away"] for e in ev)
        lo = beta.ppf(0.025, ok, len(ev) - ok + 1) if ok else 0.0
        hi = beta.ppf(0.975, ok + 1, len(ev) - ok) if ok < len(ev) else 1.0
        big = max(Counter(e["date"] for e in ev).values())
        print(f"  sound {ok}/{len(ev)}, Clopper-Pearson 95% {lo:.1%} to {hi:.1%}; always 'away' {sum(e['away'] for e in ev)}/{len(ev)}")
        print(f"  largest date {big}/{len(ev)} trips")
        for d, name in sorted(lab.items()):
            rest = [e for e in ev if e["date"] != d]
            if len(rest) != len(ev):
                print(f"  without {name}: {verdict(rest)}")
        exp, reach, total = exchange(ev)
        print(f"  within-tag exchange: expected correct {exp:.2f}; assignments reaching {ok}: {reach}/{total}")
        dis = [e for e in ev if e["fast"] != e["descending"]]
        win = sum(e["fast"] == e["away"] for e in dis)
        print(f"  movement (descending >= 0.9 m/s): correct {sum(e['descending'] == e['away'] for e in ev)}/{len(ev)}; "
              f"disagreements {len(dis)}, sound right {win}, movement right {len(dis) - win}")
        for name, sub in (("not descending", [e for e in ev if not e["descending"]]),
                          ("descending", [e for e in ev if e["descending"]])):
            fa = sum(e["away"] for e in sub if e["fast"])
            fn = sum(e["fast"] for e in sub)
            sa = sum(e["away"] for e in sub if not e["fast"])
            print(f"  {name}: fast {fa}/{fn} away, slower {sa}/{len(sub) - fn} away")
    rows = "\n".join(sorted(f"{e['tag']},{e['row']},{e['fast']},{e['descending']},{e['away']}" for e in ev))
    print(f"\ntrip-table commitment sha256 {hashlib.sha256(rows.encode()).hexdigest()}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--inventory", metavar="INPUT_DIR")
    g.add_argument("--score", metavar="INPUT_DIR")
    ap.add_argument("--allow-spent", action="store_true",
                    help="replay on already-scored public dates (self-test only; never a held test)")
    a = ap.parse_args()
    if a.inventory:
        inventory(run(a.inventory, a.allow_spent, outcomes=False))
    else:
        score(run(a.score, a.allow_spent))


if __name__ == "__main__":
    main()
