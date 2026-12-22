#!/usr/bin/env python3
"""Wearer-grouped test of whether a heard coda type predicts the wearer's next type.

Plan: experiments/wearer-heard-type-plan.md. Standard library only.
Usage: python3 -I experiments/wearer_heard_type.py retagged.csv [--counts]
"""
import csv, hashlib, sys

SHA = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
CLASSES = ["1+1+3", "5R1", "4R2", "10i", "5R2", "other"]
EXCLUDE_TAGS = {"sw133b", "sw114a"}


MONTHS = {"מרץ": "03", "מאי": "05"}


def norm_date(d):
    """The table mixes numeric and Hebrew month names for one date."""
    dd, mm, yy = d.split("-")
    return "-".join((dd, MONTHS.get(mm, mm), yy))


def cls(t):
    if not t:
        return None
    return t if t in CLASSES[:-1] else "other"


def load(path):
    raw = open(path, "rb").read()
    if hashlib.sha256(raw).hexdigest() != SHA:
        sys.exit("input checksum mismatch")
    rows = []
    for r in csv.DictReader(raw.decode("utf-8-sig").splitlines()):
        if r["Tag"] in EXCLUDE_TAGS or r["Focal"] not in ("0.0", "1.0"):
            continue
        rows.append(dict(tag=r["Tag"], t0=float(r["TsTo"]), dur=float(r["Duration"]),
                         typ=cls(r["guy_coda_type"]), wear=r["Focal"] == "1.0",
                         idn=r["IDN"], date=norm_date(r["Date"])))
    return rows


def groups(rows):
    """Union tags that share a wearer IDN or a date."""
    parent = {}
    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(a, b):
        parent[find(a)] = find(b)
    for r in rows:
        find(r["tag"])
        union(r["tag"], "D" + r["date"])
        if r["wear"] and r["idn"] not in ("", "0", "9999"):
            union(r["tag"], "I" + r["idn"])
    return {r["tag"]: find(r["tag"]) for r in rows}


def opportunities(rows):
    gmap = groups(rows)
    out = []
    for tag in sorted({r["tag"] for r in rows}):
        rs = sorted((r for r in rows if r["tag"] == tag), key=lambda r: r["t0"])
        W = [r for r in rs if r["wear"]]
        O = [r for r in rs if not r["wear"]]
        for P, X in zip(W, W[1:]):
            endP, sX = P["t0"] + P["dur"], X["t0"]
            if not (1 <= sX - endP <= 20):
                continue
            heard = [o for o in O if o["t0"] > endP and o["t0"] + o["dur"] <= sX - 0.5]
            if not heard:
                continue
            if any(o["t0"] < sX and o["t0"] + o["dur"] > sX - 0.5 for o in O):
                continue
            H = heard[-1]
            plc = [o for o in O if sX < o["t0"] <= sX + 10]
            Pl = plc[0] if plc else None
            if None in (P["typ"], H["typ"], X["typ"]):
                continue
            out.append(dict(tag=tag, grp=gmap[tag], P=P["typ"], H=H["typ"], X=X["typ"],
                            PL=Pl["typ"] if Pl and Pl["typ"] else None))
    return out


def main():
    rows = load(sys.argv[1])
    opp = opportunities(rows)
    print("rows used", len(rows), "opportunities", len(opp))
    by = {}
    for o in opp:
        by.setdefault(o["grp"], []).append(o)
    for g, v in sorted(by.items(), key=lambda kv: -len(kv[1])):
        print("group", g, "tags", sorted({o["tag"] for o in v}), "n", len(v))
    print("placebo available", sum(o["PL"] is not None for o in opp))


if __name__ == "__main__":
    main()
