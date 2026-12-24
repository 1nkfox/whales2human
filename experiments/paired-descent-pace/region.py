"""Post hoc regional control for T-2126. See region-plan.md."""

import sys
from pathlib import Path
from statistics import fmean, median

sys.path.insert(0, str(Path(__file__).resolve().parent))
import movement as m

REGIONS = {
    "Azores": ("222", "228", "215"),
    "Dominica": ("119", "061", "078", "090", "091", "140", "106", "114", "100"),
    "US Atlantic": ("197", "206"),
    "Mediterranean": ("253",),
}
LINKS = {**m.LINKS, "2014-04-16": "2015-03-02"}  # S19A unit A


def errors(days, pool, *, center=fmean, earlier=False, unlink=False):
    """One score per held-out date. Pool dives, then weight test dates equally."""
    out = {}
    for day, cases in sorted(days.items()):
        values = [
            y
            for other, rows in pool.items()
            if other != day and (not earlier or other < day)
            if not unlink or LINKS.get(other, other) != LINKS.get(day, day)
            for _, y, _ in rows
        ]
        if not values:
            continue
        local = center(values)
        own = fmean(abs(p.own - y) for p, y, _ in cases)
        region = fmean(abs(p.own + (local - p.prior) / 4 - y) for p, y, _ in cases)
        history = fmean(abs(p.h - y) for p, y, _ in cases)
        out[day] = own, region, history, region - history
    return out


def report(days, pool):
    print("comparison, dives, dates, errors O R H, R minus H (metres)")

    def show(label, table):
        if table:
            n = sum(len(days[d]) for d in table)
            print(label, n, len(table), *(f"{fmean(col):.6f}" for col in zip(*table.values())))

    base = errors(days, days)
    if not base:
        print("no other scored date", {d: len(r) for d, r in days.items()})
        return
    for day, row in base.items():
        show(day, {day: row})
    show("mean", base)
    for drop in days:
        kept = {d: rows for d, rows in days.items() if d != drop}
        show("omit " + drop, errors(kept, kept))
    show("median", errors(days, days, center=median))
    show("earlier dates only", errors(days, days, earlier=True))
    show("both sets", errors(days, pool))
    show("both sets excluding linked dates", errors(days, pool, unlink=True))


def main(path):
    tracks = m.read(path)
    sets = {}
    for label, group in [("original", m.OLD), ("extra", m.NEW)]:
        issued = m.combine(tracks, m.screen(tracks, group))
        rows = [r for r in m.evaluate(tracks, issued) if r[1] is not None]
        sets[label] = m.by_day(rows)
        previous = {(p.b, p.j - 1) for p, _, _ in rows}
        histories = [(f.a, f.history) for p, _, _ in rows for f in p.legs if f.history is not None]
        print(label, "A depths also used as B prior", sum(h in previous for h in histories), "/", len(histories))
    for region, tags in REGIONS.items():
        pool = {d: rows for days in sets.values() for d, rows in days.items() if rows[0][0].b[-4:-1] in tags}
        for label, days in sets.items():
            subset = {d: rows for d, rows in days.items() if d in pool}
            if subset:
                print(label, region)
                report(subset, pool)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
