"""Self-test of the W02 holder package (experiments/w02-steward/plan.md, "Self-test").

    python3 -I experiments/w02-steward/self_test.py --dialogues S01.csv --retag S19A.csv \
        --tags S06_DIR --work WORK_DIR

1. Converts the public inputs of #876 (development tags, the nine later tags, and the later
   tags plus sw103a) with convert_public.py and runs the holder runner on them.
2. Checks every published count (experiments/README.md#w02-on-the-later-dates, dive.md).
3. Compares the runner trip by trip with experiments/w02_later.py on the same source files,
   and the development selection with experiments/dive-events.csv.
4. Checks that the printed output holds no keys, times or dates, that the runner writes no
   file, that spent dates are refused without --allow-spent, and runs a synthetic fresh data
   set (inventory, then score, with holder clock offsets and a shared descent).

WORK_DIR must be outside the checkout. Prints PASS or FAIL per check and exits 1 on any FAIL.
Public data only: the source row numbers it prints are locators into public files.
"""
import argparse
import csv
import math
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import w02_steward as R  # noqa: E402
import convert_public as C  # noqa: E402

FAILS = []


def check(name, got, want):
    ok = got == want
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {got}" + ("" if ok else f" (expected {want})"))
    if not ok:
        FAILS.append(name)


def counts(ev):
    fa, fn, sa, sn, ok, p, diff = R.summary(ev)
    return {"trips": len(ev), "dates": len({e["date"] for e in ev}), "fast": f"{fa}/{fn}", "slower": f"{sa}/{sn}",
            "sound": ok, "movement": sum(e["descending"] == e["away"] for e in ev), "p": f"{p:.4g}",
            "diff": f"{diff:+.3f}", "verdict": R.verdict(ev)}


def convert(a, which):
    out = Path(a.work) / which
    subprocess.run([sys.executable, "-I", str(HERE / "convert_public.py"), "--dialogues", a.dialogues,
                    "--retag", a.retag, "--tags", a.tags, "--set", which, "--out", str(out)], check=True)
    return out


def original(a, which):
    """Trips from experiments/w02_later.py itself, on the same source files."""
    import w02_later as W
    dates = W.tag_dates(a.retag)
    dev = which == "dev"
    tags = W.DEV_TAGS if dev else W.LATER_TAGS
    calls = W.load_calls(a.dialogues, set(tags))
    deps = {t: W.load_depth(a.tags, t, dev) for t in tags}
    ex = W.duplicates(calls, tags, dates) | W.conflicts(calls)
    ev, _ = W.events(calls, deps, tags, dates, ex)
    ev = [dict(e, key=f"d{e['dialogue_row']}") for e in ev]
    if which == "a1":
        c103 = W.load_s19a_calls(a.retag, "sw103a")
        d103 = {"sw103a": W.load_depth(a.tags, "sw103a", False)}
        e103, _ = W.events(c103, d103, ["sw103a"], dates, W.conflicts(c103))
        ev += [dict(e, key=f"r{e['dialogue_row']}") for e in e103]
    return ev


def same_trips(mine, theirs):
    def k(e, key):
        return (e[key], e["fast"], e["descending"], e["away"], repr(e["span"]), repr(e["z5"]), repr(e["speed"]))
    a = sorted(k(e, "row") for e in mine)
    b = sorted(k(e, "key") for e in theirs)
    return a == b, len(a), len(b)


def synthetic(work):
    """A fresh-looking data set: 4 tags on 3 dates in 2019. Tags t1 and t2 ride two whales of one
    group (t2's clock runs 100 s behind; the holder gives the offsets). Each tag hears both whales."""
    import numpy as np
    root = Path(work) / "synthetic"
    (root / "depth").mkdir(parents=True, exist_ok=True)
    fs = 5.0
    z, starts = [], []
    for dur in [45, 8, 45, 8, 45, 8, 45]:  # minutes per excursion: long, short, ...
        z += [2.0] * int(600 * fs)  # 10 min at the surface
        starts.append((len(z) / fs, dur > 20))
        n = int(dur * 60 * fs)
        ramp = np.minimum(np.arange(n) / fs * 1.5 + 2.0, 400.0)
        z += list(np.minimum(ramp, ramp[::-1]))
    z += [2.0] * int(1800 * fs)
    plan = {"t1": ("2019-06-01", 0.0), "t2": ("2019-06-01", 100.0), "t3": ("2019-06-04", None),
            "t4": ("2019-06-09", None)}
    tags, codas, cid = [], [], 0
    for tag, (date, off) in plan.items():
        lag = off or 0.0  # tag time = common time - offset
        with open(root / "depth" / f"{tag}.csv", "w") as fh:
            fh.write("depth_m\n" + "".join(repr(float(v)) + "\n" for v in z[int(lag * fs):]))
        tags.append([tag, date, f"depth/{tag}.csv", repr(fs), "0", "", "" if off is None else repr(off)])
        for start, long in starts:
            gaps = " ".join(map(repr, [0.1] * 4 if long else [0.2] * 4))
            for who, t in (("A", start + 40.0), ("B", start + 43.0)):  # whale A wears t1 (and t3, t4); B wears t2
                mine = (who == "B") if tag == "t2" else (who == "A")
                cid += 1
                codas.append([tag, f"c{cid}", "1" if mine else "0", repr(t - lag), gaps, ""])
    with open(root / "tags.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["tag", "date", "depth_file", "fs_hz", "t0_s", "release_s", "clock_offset_s"])
        w.writerows(tags)
    with open(root / "codas.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["tag", "coda_id", "wearer", "start_s", "ici_s", "n_clicks"])
        w.writerows(codas)
    return root


def leaks(text, res):
    """Tokens that look like keys, clock times, depths or dates in the printed output."""
    body = re.sub(r"\b[0-9a-f]{64}\b", "", text.replace(R.RULE, ""))
    body = re.sub(r"\d+\.\d+%|assignments reaching \d+: \d+/\d+", "", body)  # percentages, exchange counts
    bad = []
    keys = {c["row"] for v in res["calls"].values() for c in v} | {m["tag"] for m in res["meta"]}
    for tok in re.findall(r"[A-Za-z0-9_.:+-]+", body):
        if tok in keys:
            bad.append(tok)
    bad += re.findall(r"\b\d{4}-\d{2}-\d{2}\b", body)
    for x in re.findall(r"(?<![\w.])\d+\.\d+(?![\w.])", body):
        if float(x) >= 100:
            bad.append(x)
    for x in re.findall(r"(?<![\w.])\d{5,}(?![\w.])", body):
        bad.append(x)
    return bad


def run_cli(*args):
    p = subprocess.run([sys.executable, "-I", str(HERE / "w02_steward.py"), *args], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def main():
    ap = argparse.ArgumentParser()
    for k in ("--dialogues", "--retag", "--tags", "--work"):
        ap.add_argument(k, required=True)
    a = ap.parse_args()
    if Path(a.work).resolve().is_relative_to(HERE.parent.parent.resolve()):
        raise SystemExit("WORK_DIR must be outside the checkout")

    expect = {
        "dev": {"trips": 45, "dates": 7, "fast": "19/20", "slower": "2/25", "sound": 42, "movement": 43},
        "later": {"trips": 14, "dates": 5, "fast": "9/9", "slower": "2/5", "sound": 12, "movement": 12,
                  "p": "0.02747", "verdict": "HELD"},
        "a1": {"trips": 18, "dates": 6, "fast": "9/9", "slower": "4/9", "sound": 14, "movement": 16,
               "p": "0.01471", "diff": "+0.556", "verdict": "WEAKENED"},
    }
    expect_g1 = {"dev": (40, "15/16", "2/24", 37, "HELD"), "later": (10, "5/5", "2/5", 8, "WEAKENED"),
                 "a1": (14, "5/5", "4/9", 10, "WEAKENED")}
    folders = {}
    for which in ("dev", "later", "a1"):
        print(f"\n== {which}")
        folders[which] = convert(a, which)
        res = R.run(folders[which], allow_spent=True)
        got = counts(res["events"])
        for k, v in expect[which].items():
            check(f"{which} {k}", got[k], v)
        g1 = counts(res["kept"])
        check(f"{which} after G1 (new, exploratory on spent dates)",
              (g1["trips"], g1["fast"], g1["slower"], g1["sound"], g1["verdict"]), expect_g1[which])
        ok, n1, n2 = same_trips(res["events"], original(a, which))
        check(f"{which} trip by trip identical to w02_later.py ({n1} vs {n2} trips)", ok, True)
        if which == "dev":
            exp, reach, total = R.exchange(res["events"])
            check("dev within-tag expectation", f"{exp:.2f}", "26.24")
            dis = [e for e in res["events"] if e["fast"] != e["descending"]]
            check("dev disagreements (sound right, movement right)",
                  (len(dis), sum(e["fast"] == e["away"] for e in dis)), (5, 2))
            with open(HERE.parent / "dive-events.csv", newline="", encoding="utf-8") as fh:
                man = {int(r["dialogue_row"]): r for r in csv.DictReader(fh)}
            mine = {int(e["row"][1:]): e for e in res["events"]}
            both = set(man) & set(mine)
            agree = sum(all(int(man[r][k]) == mine[r][k] for k in ("fast", "descending", "away")) for r in both)
            check("dev manifest rows (shared, identical decisions, only manifest, only selected)",
                  (len(both), agree, sorted(set(man) - set(mine)), sorted(set(mine) - set(man))),
                  (44, 44, [1553], [1550]))
        if which == "a1":
            sw103 = sorted(int(e["row"][1:]) for e in res["events"] if e["tag"] == "sw103a")
            check("a1 sw103a S19A lines", sw103, [3092, 3120, 3173, 3189])
            ev = res["events"]
            offs = R.pair_offsets(res["calls"], [m["tag"] for m in res["meta"]],
                                  {m["tag"]: m["date"] for m in res["meta"]})
            check("a1 sw091a/b clock offset (review2: -2000.202 s)", f"{offs.get(('sw091a', 'sw091b')):+.3f}", "-2000.202")
            off = offs[("sw091a", "sw091b")]
            a91 = [e for e in ev if e["tag"] == "sw091a"]
            b91 = [e for e in ev if e["tag"] == "sw091b"]
            linked = sorted((x["row"], y["row"]) for x in a91 for y in b91 if abs((y["t5"] - off) - x["t5"]) <= 120)
            check("a1 G1 links the two shared 1 April descents of review2 (2645-2740, 2702-2765)",
                  linked, [("d2645", "d2740"), ("d2702", "d2765")])
            dropped = [e for e in ev if e not in res["kept"] and e["date"] == "2015-04-01"]
            later = all(any((y["row"] == e["row"] and (y["t5"] - off) > x["t5"]) or
                            (x["row"] == e["row"] and x["t5"] > (y["t5"] - off)) for x in a91 for y in b91
                            if (x["row"], y["row"]) in linked) for e in dropped)
            check("a1 G1 drops the later trip of each 1 April pair", (len(dropped), later), (2, True))
            one = [e for e in ev if e not in dropped]
            c = counts(one)
            fa, fn, sa, sn, ok, p, diff = R.summary(one)
            check("a1 one trip per 1 April shared descent = review2 section 3 "
                  "(16 trips, 7/7, 4/9, sound 12, movement 14, p 0.0288, WEAKENED)",
                  (c["trips"], c["fast"], c["slower"], c["sound"], c["movement"], f"{p:.4f}", c["verdict"]),
                  (16, "7/7", "4/9", 12, 14, "0.0288", "WEAKENED"))

    print("\n== a clock shift (t0_s) changes nothing")
    import shutil
    sh = Path(a.work) / "a1-shifted"
    if sh.exists():
        shutil.rmtree(sh)
    shutil.copytree(folders["a1"], sh)
    for name, col in (("tags.csv", "t0_s"), ("codas.csv", "start_s")):
        with open(folders["a1"] / name, newline="") as fh:
            rows = list(csv.DictReader(fh))
        for r in rows:
            r[col] = repr(3600.0 if col == "t0_s" else float(r[col]) + 3600.0)
        with open(sh / name, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    k = [sorted((e["row"], e["fast"], e["descending"], e["away"]) for e in R.run(f, allow_spent=True)["events"])
         for f in (folders["a1"], sh)]
    check("a1 with every clock shifted by 3600 s and t0_s = 3600: same trips and decisions", k[0] == k[1], True)

    print("\n== privacy and refusals")
    for mode in ("--score", "--inventory"):
        code, out = run_cli(mode, str(folders["a1"]), "--allow-spent")
        check(f"{mode} exit code", code, 0)
        if mode == "--score":  # readouts published in #876 (dive.md, review 2)
            for txt in ("Clopper-Pearson 95% 52.4% to 93.6%; always 'away' 13/18",
                        "disagreements 6, sound right 2, movement right 4",
                        "not descending: fast 2/2 away, slower 0/5 away",
                        "  descending: fast 7/7 away, slower 4/4 away",
                        "without D1 (2015): FAILED", "largest date 7/18 trips"):
                check(f"a1 printed readout '{txt.strip()}'", txt in out, True)
        res = R.run(folders["a1"], allow_spent=True)
        check(f"{mode} output holds no keys, clock times, depths or dates", leaks(out, res), [])
    code, out = run_cli("--inventory", str(folders["a1"]))
    check("spent dates refused without --allow-spent", (code != 0, "refused" in out), (True, True))
    code, out = run_cli("--score", str(folders["a1"]))
    check("spent dates refused in --score", (code != 0, "refused" in out, "FROZEN" in out), (True, True, False))
    src = (HERE / "w02_steward.py").read_text()
    writes = re.findall(r"open\([^)]*['\"][wax]b?['\"]|write_text|write_bytes|savetxt|to_csv|\.write\(", src)
    check("runner source has no file-writing call", writes, [])
    inv = (HERE / "w02_steward.py").read_text()
    check("inventory prints no outcome field", "away" in inv.split("def inventory")[1].split("def line")[0], False)

    print("\n== synthetic fresh data (2019)")
    syn = synthetic(a.work)
    code, out = run_cli("--inventory", str(syn))
    check("synthetic inventory runs", code, 0)
    print("\n".join("      " + x for x in out.splitlines() if "per date" in x or x.startswith("  D") or "trips (" in x
                    or "request" in x or "G1" in x))
    code, out = run_cli("--score", str(syn))
    check("synthetic score runs", code, 0)
    res = R.run(syn)
    c = counts(res["events"])
    check("synthetic trips (4 tags x 7 excursions)", c["trips"], 28)
    check("synthetic fast/slower", (c["fast"], c["slower"]), ("16/16", "0/12"))
    check("synthetic G1 keeps one trip per shared descent (t1 and t2 share 7)", len(res["kept"]), 21)
    check("synthetic verdicts", (R.verdict(res["events"]), R.verdict(res["kept"])), ("HELD", "HELD"))
    check("synthetic output holds no keys, clock times, depths or dates", leaks(out, res), [])
    bad = Path(a.work) / "synthetic-s06"
    bad.mkdir(exist_ok=True)
    (bad / "depth").mkdir(exist_ok=True)
    rows = (syn / "tags.csv").read_text().replace("t3,", "sw16_115a,")
    (bad / "tags.csv").write_text(rows)
    (bad / "codas.csv").write_text((syn / "codas.csv").read_text().replace("t3,", "sw16_115a,"))
    for f in (syn / "depth").iterdir():
        (bad / "depth" / f.name).write_bytes(f.read_bytes())
    code, out = run_cli("--inventory", str(bad))
    check("a tag named like an S06 v2 deployment is refused", (code != 0, "refused" in out), (True, True))

    print(f"\n{'ALL PASS' if not FAILS else f'{len(FAILS)} FAIL: ' + '; '.join(FAILS)}")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
