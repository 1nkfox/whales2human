"""Second count of the corrections in amendment.md, in plain Python. Shares no code with head_start.py or amended.py.

recount_amended.py clall.txt
"""
import os
import random
import sys
from bisect import bisect_left, bisect_right
from statistics import mean, pstdev

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import recount as rc

WORLDS = 500


def weights(whales, lengths):
    S = {w["tag"]: sum((v - mean(lengths[w["tag"]])) ** 2 for v in lengths[w["tag"]]) if lengths[w["tag"]] else 0 for w in whales}
    f = {t: max(len(lengths[t]) - 1, 0) for t in S}
    V = sum(S.values()) / sum(f.values())
    return {t: (f[t] + 4) * V / (S[t] + 4 * V) for t in S}


def fit(dates, rows, lengths):
    return rc.slope(dates, rows, lengths, weights([w for _, ws in dates for w in ws], lengths))


def forecast(dates, rows, lengths, every):
    a, b = [], []
    for k, (_, whales) in enumerate(dates):
        others, theirs = dates[:k] + dates[k + 1:], rows[:k] + rows[k + 1:]
        if not any(rows[k]):
            continue
        g = fit(others, theirs, lengths)
        known = [(x, lengths[w["tag"]][h]) for (_, ws), per in zip(others, theirs) for w, mine in zip(ws, per) for h, x in mine]
        for w, mine in zip(whales, rows[k]):
            past = []
            for h, x in mine:  # in the order of the day
                y = lengths[w["tag"]][h]
                use = past or (known if every else None)
                if use:
                    mx, my = mean(u[0] for u in use), mean(u[1] for u in use)
                    a.append((y - my) ** 2 / 3600)
                    b.append((y - my - g * (x - mx)) ** 2 / 3600)
                past.append((x, y))
    return f"own history {mean(a):.2f}, with the head start {mean(b):.2f}, {len(a)} hunts"


def world(dates, share, longer, rng):
    """New dates whose runs hold their own made-up clicks."""
    out = []
    for date, whales in dates:
        new = []
        for w in whales:
            trains = [w["t"][bisect_left(w["t"], r["start"]):bisect_right(w["t"], r["end"])] for r in w["runs"]]
            runs = [dict(r, clicks=c) for r, c in zip(w["runs"], trains)]
            hunts = [r for r in runs if r["hunt"]]
            for r, k in zip(hunts, dealt_order(hunts, rng)):
                source = w["hunts"][k]
                own = trains[w["runs"].index(source)]
                r["new"] = [r["start"] + c - source["start"] for c in own]
            for r in hunts:
                r["clicks"] = r.pop("new")
                r["length"] = r["clicks"][-1] - r["start"]
            new.append(dict(tag=w["tag"], runs=runs, hunts=hunts, starts=w["starts"]))
        for s, i, r in sorted(((r["start"], i, r) for i, w in enumerate(new) for r in w["hunts"]), key=lambda q: q[0]):
            leads = [q for j, c in enumerate(new) if j != i for q in [ahead(c, s)] if q]
            if leads and rng.random() < share:
                _, companion = min(leads, key=lambda q: q[0])
                goal = companion["clicks"][-1] + rng.uniform(0, 300) - s
                if 600 <= goal <= r["room"] and (longer or goal < r["length"]):
                    if goal > r["length"]:
                        r["clicks"] = r["clicks"] + [s + r["length"] + q for q in range(1, int(goal - r["length"]) + 1)]
                    r["clicks"] = r["clicks"][:bisect_right(r["clicks"], s + goal)] + [s + goal]
                    r["length"] = goal
        out.append((date, new))
    return out


def dealt_order(hunts, rng):
    order, free = list(range(len(hunts))), [k for k, r in enumerate(hunts) if r["length"] <= r["room"]]
    size = [r["length"] for r in hunts]
    if len(free) > 1:
        for _ in range(30 * len(free)):
            a, b = rng.choice(free), rng.choice(free)
            if size[order[a]] <= hunts[b]["room"] and size[order[b]] <= hunts[a]["room"]:
                order[a], order[b] = order[b], order[a]
    return order


def ahead(companion, s):
    k = bisect_right(companion["starts"], s) - 1
    if k < 0:
        return None
    run = companion["runs"][k]
    latest = run["clicks"][bisect_right(run["clicks"], s) - 1]
    if run["seen"] and not run["bad_start"] and s - latest <= 60 and s - run["start"] <= 3600:
        return s - run["start"], run
    return None


def read(dates):
    rows, lengths = [], {}
    for _, whales in dates:
        per = []
        for i, w in enumerate(whales):
            lengths[w["tag"]] = [r["length"] for r in w["hunts"]]
            mine = []
            for h, r in enumerate(w["hunts"]):
                leads = [q[0] for j, c in enumerate(whales) if j != i for q in [ahead(c, r["start"])] if q]
                if leads:
                    mine.append((h, min(leads)))
            per.append(mine)
        rows.append(per)
    return rows, lengths


def main():
    lines = rc.CLOCKS.split("\n")[1:-1]
    clicks = rc.load(sys.argv[1], {x for l in lines for x in l.split()[2::2]})
    dates = [rc.build(clicks, l, 0) for l in lines]
    lengths = {w["tag"]: [r["length"] for r in w["hunts"]] for _, ws in dates for w in ws}
    rows = [rc.rows_of(ws) for _, ws in dates]
    seen = fit(dates, rows, lengths)
    print(f"slope seen {seen:+.6f}")
    print("without each date: " + ", ".join(
        f"{d} {fit(dates[:k] + dates[k + 1:], rows[:k] + rows[k + 1:], lengths):+.3f}"
        for k, (d, _) in enumerate(dates) if any(len(m) > 1 for m in rows[k])))
    print("no forecast for a first row: " + forecast(dates, rows, lengths, False))
    print("first rows from other dates: " + forecast(dates, rows, lengths, True))
    rng = random.Random(11)
    print(f"planted effects, {WORLDS} worlds a line: rows, slope, sd, as high as seen or more")
    for longer in (False, True):
        for share in (0, .25, .5, .75, 1):
            got, n = [], []
            for _ in range(WORLDS):
                new = world(dates, share, longer, rng)
                r, l = read(new)
                got.append(fit(new, r, l))
                n.append(sum(len(m) for per in r for m in per))
            print(f"  {'sooner or later' if longer else 'sooner only    '} {share:4.0%}  {mean(n):5.1f}  {mean(got):+.3f}  {pstdev(got):.3f}  "
                  f"{mean(b >= seen for b in got):6.1%}")


if __name__ == "__main__":
    main()
