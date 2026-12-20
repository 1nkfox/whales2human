"""T-339 · Independent recount of the primary buzz copy score.

Written from experiments/buzz-copy-plan.md without reusing buzz_copy.py.
Rows are found by searching start times, strata are tuples and every sum is
an explicit loop over minutes.

    python3 -I experiments/buzz_copy_check.py D [--compare OUTPUT]

D holds the two unchanged source files. OUTPUT is the saved text of
buzz_copy.py, whose primary table is then compared number by number.
"""
import bisect
import math
import sys
import warnings
from collections import defaultdict
from pathlib import Path

GROUPS = {
    "2005-07-18": (["sw05_199a", "sw05_199b", "sw05_199c"], []),
    "2017-07-01": (["sw17_182a", "sw17_182b"], []),
    "2017-07-05": (["sw17_186a", "sw17_186b"], []),
    "2019-08-29": (["sw19_241a", "sw19_241b"], []),
    "2019-09-02": (["sw19_244a", "sw19_245a"], []),
    "2019-09-12": (["sw19_254a", "sw19_255b", "sw19_255c"], ["sw19_255d"]),
    "2019-09-16": (["sw19_259a", "sw19_259b"], []),
}


def known(value):
    return value is not None and not (isinstance(value, float) and math.isnan(value))


def read(folder):
    """{tag: sorted list of (start, buzz or None, depth or None, baseline)}"""
    import rdata
    rows = defaultdict(list)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        old = rdata.conversion.convert(rdata.parser.parse_file(folder / "Manuscript_mtab_etab.Rd"))
        new = rdata.conversion.convert(rdata.parser.parse_file(folder / "Supplementary_data.Rdata"))
    m = old["mtab"]
    for tag, start, n, depth, session in zip(m["Tag_ID"], m["Start_UTC"], m["nBUZZ"],
                                             m["depth_first"], m["Session"]):
        buzz = (1 if float(n) > 0 else 0) if known(float(n)) else None
        rows[str(tag)].append((float(start), buzz, float(depth) if known(float(depth)) else None,
                               str(session) == "Baseline"))
    m = new["mtab"]
    for tag, start, b, depth, base in zip(m["ind"], m["datetime"], m["BUZZ_pres"],
                                          m["depth_first"], list(new["fitBool_baseline"])):
        buzz = int(float(b)) if known(float(b)) else None
        rows[str(tag)].append((float(start), buzz, float(depth) if known(float(depth)) else None,
                               bool(base)))
    return {tag: sorted(r) for tag, r in rows.items()}


def at(rows, starts, when):
    """The row that starts at `when`, within half a second."""
    i = bisect.bisect_left(starts, when - 0.5)
    if i < len(rows) and abs(starts[i] - when) <= 0.5:
        return rows[i]
    return None


def cue_row(rows, starts, lo, hi, left_open):
    """The single row whose start is in (lo, hi] or [lo, hi)."""
    found = []
    i = bisect.bisect_left(starts, lo - 1.0)
    while i < len(rows) and starts[i] <= hi + 1.0:
        s = starts[i]
        inside = (lo + 1e-6 < s <= hi + 1e-6) if left_open else (lo - 1e-6 <= s < hi - 1e-6)
        if inside:
            found.append(rows[i])
        i += 1
    return found[0] if len(found) == 1 else None


def pair_cells(caller, recipient, reverse=False):
    """{stratum: [n1, y1, n0, y0]} and the first failed reason per recipient row."""
    cs = [r[0] for r in caller]
    rs = [r[0] for r in recipient]
    cells = defaultdict(lambda: [0, 0, 0, 0])
    reasons = defaultdict(int)
    for k, (u, y, depth, base) in enumerate(recipient):
        if k < 2:
            reasons["no own history"] += 1
            continue
        one, two = at(recipient, rs, u - 60.0), at(recipient, rs, u - 120.0)
        if (one is None or two is None or y is None or one[1] is None or two[1] is None
                or depth is None or one[2] is None):
            reasons["own buzz or depth unknown"] += 1
            continue
        if reverse:
            cue = cue_row(caller, cs, u + 60.0, u + 120.0, left_open=False)
        else:
            cue = cue_row(caller, cs, u - 120.0, u - 60.0, left_open=True)
        if cue is None:
            reasons["no cue row"] += 1
            continue
        if cue[1] is None:
            reasons["cue buzz unknown"] += 1
            continue
        if not (base and one[3] and two[3] and cue[3]):
            reasons["not baseline"] += 1
            continue
        reasons["eligible"] += 1
        step = depth - one[2]
        trend = "deeper" if step > 10 else ("shallower" if step < -10 else "level")
        cell = cells[(one[1], two[1], depth >= 20, trend)]
        if cue[1] == 1:
            cell[0] += 1
            cell[1] += y
        else:
            cell[2] += 1
            cell[3] += y
    return cells, reasons


def mantel_haenszel(cell_sets):
    num = den = 0.0
    table = [0, 0, 0, 0]
    for cells in cell_sets:
        for n1, y1, n0, y0 in cells.values():
            table[0] += y1
            table[1] += n1 - y1
            table[2] += y0
            table[3] += n0 - y0
            if n1 and n0:
                w = n1 * n0 / (n1 + n0)
                num += w * (y1 / n1 - y0 / n0)
                den += w
    return num, den, table


def main():
    args = sys.argv[1:]
    compare = None
    if "--compare" in args:
        i = args.index("--compare")
        compare = Path(args[i + 1])
        del args[i:i + 2]
    data = read(Path(args[0]))
    order = ["no own history", "own buzz or depth unknown", "no cue row",
             "cue buzz unknown", "not baseline", "eligible"]
    lines = []
    all_cells = []
    all_rev = []
    for date, (both, callers) in GROUPS.items():
        cell_sets, rev_sets = [], []
        reasons = defaultdict(int)
        for b in both:
            for a in both + callers:
                if a == b:
                    continue
                cells, why = pair_cells(data[a], data[b])
                cell_sets.append(cells)
                rev_sets.append(pair_cells(data[a], data[b], reverse=True)[0])
                for key, value in why.items():
                    reasons[key] += value
        num, den, table = mantel_haenszel(cell_sets)
        all_cells += cell_sets
        all_rev += rev_sets
        lines.append((date, [reasons[k] for k in order], table, num / den))
        print(date, "reasons", *[reasons[k] for k in order], "table", *table, f"RD {num / den:+.4f}")
    num, den, table = mantel_haenszel(all_cells)
    rnum, rden, _ = mantel_haenszel(all_rev)
    pooled, reverse = num / den, rnum / rden
    print("pooled table", *table, f"RD {pooled:+.4f}", f"reversed RD {reverse:+.4f}")
    if compare is None:
        return 0
    text = compare.read_text().splitlines()
    bad = 0
    for date, reasons, day_table, rd in lines:
        inv = next(line.split() for line in text if line.startswith(date + " ") and len(line.split()) == 7)
        prim = next(line.split() for line in text if line.startswith(date + " ") and line.endswith("scored"))
        if [int(v) for v in inv[1:]] != reasons:
            bad += 1
            print("inventory differs", date)
        if [int(v) for v in prim[2:6]] != day_table or abs(float(prim[6]) - rd) > 5e-5:
            bad += 1
            print("primary differs", date)
    pool = next(line.split() for line in text if line.startswith("pooled "))
    back = next(line for line in text if line.startswith("reversed RD"))
    if [int(v) for v in pool[2:6]] != table or abs(float(pool[6]) - pooled) > 5e-5:
        bad += 1
        print("pooled differs")
    if abs(float(back.split()[2]) - reverse) > 5e-5:
        bad += 1
        print("reversed differs")
    print("OK: independent recount agrees on every count and score" if not bad
          else f"{bad} disagreements")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
