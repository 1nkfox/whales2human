"""T-735. Compare four return times on the prospective recipient's clock."""
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pair_range as pr


def sample(rows):
    pairs, _, marks = pr.link(rows)
    directed, _ = pr.direct(pairs, marks)
    lookup = {r["row"]: r for r in rows}
    by_rec, by_tag, owners = defaultdict(list), defaultdict(list), defaultdict(list)
    for r in rows:
        by_rec[r["rec"]].append(r)
        by_tag[r["tag"]].append(r)
        if r["wearer"]:
            owners[r["tag"][:3], r["n"]].append(r)

    def unclear(r):
        if not r["gaps"] or min(r["gaps"]) <= 0:
            return True
        for other in by_tag[r["tag"]]:
            if other is r:
                continue
            if any(abs(x-y) <= .002000001 for x in r["clicks"] for y in other["clicks"]):
                return True
        return r["wearer"] and any(
            s["tag"] != r["tag"] and
            all(abs(x-y) <= .002000001 for x, y in zip(r["gaps"], s["gaps"]))
            for s in owners[r["tag"][:3], r["n"]])

    for pair, links in directed.items():
        views = {}
        for link in links:
            x, y = lookup[link["ra"]], lookup[link["rb"]]
            source, remote = (x, y) if x["wearer"] else (y, x)
            views[source["row"]] = remote
        counts = Counter()
        for i, a in views.items():
            t, end = a["t"], a["clicks"][-1]
            wearer = sorted((r for r in by_rec[a["rec"]] if r["wearer"]),
                            key=lambda r: r["t"])
            past = [r for r in wearer if t-16 <= r["t"] < t]
            future = [r for r in wearer if t < r["t"] <= t+8]
            if unclear(lookup[i]) or unclear(a):
                counts["cue"] += 1
                continue
            if not future:
                counts["missing"] += 1
                continue
            b = future[0]
            if b["t"] <= end:
                counts["begun"] += 1
                continue
            if len(past) < 2:
                counts["history"] += 1
                continue
            p, q = past[-2:]
            gap = q["t"] - p["clicks"][-1]
            if gap <= 0 or q["clicks"][-1] >= t or any(map(unclear, (p, q, b))):
                counts["ambiguous"] += 1
                continue
            other = views.get(b["row"])
            strong = other is not None and not unclear(other)
            counts["both" if strong else "single"] += 1
            latency = b["t"] - end
            absolute = (2*q["t"]-p["t"], end+gap, t+gap, q["clicks"][-1]+gap)
            predictions = [min(t+8, max(end, v))-end for v in absolute]
            ids = (i, a["row"], p["row"], q["row"], b["row"], other["row"] if strong else 0)
            errors = [abs(v-latency) for v in predictions]
            print("case", *ids, *(round(v, 8) for v in [latency]+predictions+errors))
            yield pair[0][:3], strong, b["row"], t, errors
        print(pair, len(links), dict(counts))


def score(cases):
    groups = defaultdict(list)
    for day, _, _, _, errors in cases:
        groups[day].append(errors)
    def average(rows):
        return [mean(col) for col in zip(*rows)]
    daily = []
    for day, values in groups.items():
        daily.append(average(values))
        print(day, len(values), daily[-1])
    print("equal dates", average(daily))
    if len(daily) > 1:
        print("omit each", [average(daily[:i]+daily[i+1:]) for i in range(len(daily))])


if __name__ == "__main__":
    all_cases = list(sample(pr.read(Path(sys.argv[1]))))
    for name, cases in (("both", [r for r in all_cases if r[1]]), ("relaxed", all_cases)):
        print(name, len(cases))
        score(cases)
        latest = {r[2]: r for r in sorted(cases, key=lambda r: r[3])}
        print("latest", len(latest))
        score(latest.values())
