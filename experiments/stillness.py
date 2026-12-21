"""Does a tag wearer rotate less 2 to 4 s after another whale's coda? Two matched contrasts.

Plan: stillness-plan.md. Same inputs as heard_call.py.
  stillness.py D --calibrate   planted stillness at moments without the cue
  stillness.py D --slide 1 24  false alarms with the call times slid against the movement
  stillness.py D               score the real calls
"""
import argparse
import copy
import csv
from collections import Counter
from pathlib import Path

import numpy as np

import heard_call as h

MOST, APART, CLEAR = 8, 2, 2                      # matched moments, seconds between them, seconds free of other calls
RULES = {"fresh": (60, .3, 3), "voice": (300, .5, 1)}   # reach in s, log rotation, fewest
LEVEL = .05 / len(RULES)
RULES |= {"lead": RULES["fresh"], "own": RULES["fresh"]}   # no vote: the calls behind the lead, the wearer's own codas
RULES["rest"] = (300, .5, 2)                      # prediction 3, calls that prediction 1 left out
BINS = ("0-2 s", "2-4 s", "4-6 s", "6-8 s")
SAME, OTHER, RECENT = .05, .10, 15                # ms between pulse intervals, seconds since the previous coda


class Tag:
    """Coda times by voice and the movement needed for matching, for one tag."""

    def __init__(self, date, calls, x, pulse):
        self.date, self.x = date, x
        self.calls = [(s, e, v, row) for s, e, v, n, row, _ in calls if n >= 3]
        self.start = {v: np.array([c[0] for c in calls if c[2] == v]) for v in ("other", "wearer")}
        self.pulse = pulse
        self.two, one = self.rotation(2), self.rotation(1)
        self.five, speed = np.full(len(x), np.nan), np.full(len(x), np.nan)
        self.five[50:] = np.mean([one[50 - 10 * j:len(x) - 10 * j] for j in range(5)], 0)
        speed[50:] = (x[50:, 0] - x[:-50, 0]) / 5
        self.way = np.sign(speed) * (np.abs(speed) > .3)

    def rotation(self, seconds):
        """Log of 1° plus the rotation rate over the seconds ending at each 10 Hz sample."""
        n, out = 10 * seconds, np.full(len(self.x), np.nan)
        out[n:] = np.log(1 + h.turned(self.x[:-n], self.x[n:])[0] / seconds)
        return out

    def covered(self, t):
        k = int(10 * t)
        return 60 <= k <= len(self.x) - 81 and np.isfinite(self.five[k] + self.two[k] + self.two[k + 20:k + 81:20].sum())

    def calls_in(self, voice, a, b):
        c = self.start[voice]
        return ((c >= a) & (c <= b)).any()

    def matched(self, s, moments, like):
        """Moments at which the wearer was as deep, moving the same way and rotating as much just before."""
        k, kept = int(10 * s), []
        for t in moments:
            q = int(10 * t)
            if self.covered(t) and self.way[q] == self.way[k] and \
                    abs(self.x[q, 0] - self.x[k, 0]) <= max(5, .25 * self.x[k, 0]) and \
                    abs(self.five[q] - self.five[k]) <= like and abs(self.two[q] - self.two[k]) <= like and \
                    not self.calls_in("wearer", t, t + 4) and all(abs(q - m) >= 10 * APART for m in kept):
                kept.append(q)
                if len(kept) == MOST:
                    break
        return kept


def read(root):
    pulse, names = {}, {}
    with (root / "S19A/retag.csv").open(newline="") as stream:
        for row, r in enumerate(csv.DictReader(stream), 2):
            v = [float(r[k]) for k in r if k.startswith("IPI") and r[k] not in ("", "nan", "NaN")]
            v = [i for i in v if i > 0]
            pulse[row] = np.median(v) if v else np.nan
            if r["Focal"] == "1.0":
                names.setdefault(r["Tag"][2:], Counter())[r["Name"]] += 1
    tags = h.load(root)
    spent = {}
    for s in h.select(tags)[0]:
        spent.setdefault(s["tag"], []).append(s["s"])
    tags = {t: Tag(date, calls, x, pulse) for t, (date, calls, x) in tags.items() if len(x) > 200}
    for t, tag in tags.items():
        tag.whale = names[t].most_common(1)[0][0] if t in names else t
    return tags, spent


def linked(tags):
    """One label for all dates that share a tagged whale, directly or through another date."""
    group = {tag.date: tag.date for tag in tags.values()}
    for _ in group:
        for w in {tag.whale for tag in tags.values()}:
            same = [group[tag.date] for tag in tags.values() if tag.whale == w]
            group = {d: min(same) if g in same else g for d, g in group.items()}
    return group


def moments(tag, name, spent, shift=0, done=()):
    """Yield each call of a contrast with the seconds that may serve as its comparison, nearest first."""
    reach = RULES[name][0]
    voice = "wearer" if name == "own" else "other"      # done: calls scored before, kept 4 s away
    same = tag.start[voice]
    calls = [c for c in tag.calls if c[2] == voice]
    if name != "voice":
        for s, _, _, row in calls:
            away = np.abs(spent - s).min() if len(spent) else np.inf
            if name == "own" or (away == 0 if name == "lead" else away >= 13) and (len(done) == 0 or np.abs(done - s).min() >= 4):
                z = s + shift
                yield z, row, (t for j in range(5, reach + 1) for t in (z - j, z + j) if np.abs(same - t).min() > CLEAR)
    else:
        kinds = []
        for before, now in zip(calls, calls[1:]):
            gap = abs(tag.pulse[now[3]] - tag.pulse[before[3]])
            near = now[0] - before[1] <= RECENT and now[0] >= before[1]
            kinds.append((now[0], now[3], now[0] - before[1], None if not near or not (gap <= SAME or gap > OTHER) else bool(gap > OTHER)))
        for s, row, wait, new in kinds:
            if new:
                same = [t for t, _, w, k in kinds if k is False and abs(t - s) <= reach and abs(w - wait) <= 2]
                yield s, row, sorted(same, key=lambda t: abs(t - s))


def select(tags, spent, name, shift=0, done=None):
    """Sets of one call (member 0) and its matched moments. The shift moves time zero away from the call."""
    sets, tally = [], Counter()
    _, like, least = RULES[name]
    for label, tag in tags.items():
        last = -np.inf
        for s, row, options in moments(tag, name, np.array(spent.get(label, [])), shift, np.array((done or {}).get(label, []))):
            tally["calls"] += 1
            if tag.calls_in("wearer", s + .1 * (name == "own"), s + 4):      # its own coda is time zero
                tally["wearer calls within 4 s"] += 1
            elif s < last + 4:
                tally["overlaps previous"] += 1
            elif not tag.covered(s):
                tally["no movement record"] += 1
            else:
                kept = tag.matched(s, options, like)
                if len(kept) < least:
                    tally["too few matched moments"] += 1
                    continue
                last = s
                tally["kept"] += 1
                at = np.array([int(10 * s)] + kept)
                sets.append({"date": tag.date, "tag": label, "row": row, "s": s, "five": tag.five[at], "at": at,
                             "after": np.stack([tag.two[at + b] - tag.five[at] for b in (20, 40, 60, 80)], -1)})
    return sets, tally


def times(tags, spent):
    """When the calls of prediction 1 arrived, by tag."""
    done = {}
    for s in select(tags, spent, "fresh")[0]:
        done.setdefault(s["tag"], []).append(s["s"])
    return done


def share(own, others):
    """Share of the others that a value outranks. 50% is chance."""
    return ((own > others) + .5 * (own == others)).mean(0)


def p_lower(u, dates, runs=9999, seed=11):
    """One-sided p that the score is below 50%, when all calls of one date flip together."""
    sums = np.array([(u[dates == d] - .5).sum() for d in np.unique(dates)])
    null = np.random.default_rng(seed).choice([-1, 1], (runs, len(sums))) @ sums
    return (1 + (null <= sums.sum() + 1e-9).sum()) / (runs + 1)


def score(sets, group):
    """The planned score at 2 to 4 s, then results that have no vote."""
    dates = np.array([s["date"] for s in sets])
    u = np.array([share(s["after"][0], s["after"][1:]) for s in sets])
    most = Counter(dates).most_common(1)[0][0]
    rest, one = dates != most, u[:, 1]
    print(f"  outranked at 2-4 s {one.mean():.4f} p={p_lower(one, dates):.4f}, without {most} {one[rest].mean():.4f} "
          f"p={p_lower(one[rest], dates[rest]):.4f}, linked dates p={p_lower(one, np.array([group[d] for d in dates])):.4f}")
    print("  no vote:", ", ".join(f"{b} {m:.4f} p={p_lower(u[:, i], dates):.4f}" for i, (b, m) in enumerate(zip(BINS, u.mean(0)))))
    dip = np.array([share(v[0], v[1:]) for v in (s["after"][:, 1] - s["after"][:, [0, 2, 3]].mean(1) for s in sets)])
    print(f"  no vote: 2-4 s against the other bins {dip.mean():.4f} p={p_lower(dip, dates):.4f}")
    print("  by date:", ", ".join(f"{d} {one[dates == d].mean():.3f}" for d in sorted(set(dates))))


def calibrate(sets, group, runs=400):
    """Swap the real call for a matched moment, and slow the rotation of that moment at 2 to 4 s."""
    dates, rng = np.array([s["date"] for s in sets]), np.random.default_rng(21)
    links, rest = np.array([group[d] for d in dates]), dates != Counter(dates).most_common(1)[0][0]
    # A set with one matched moment has no spare, so compare that moment with another set's from the same date.
    pools = {d: np.concatenate([s["after"][1:, 1] for s in sets if s["date"] == d]) for d in set(dates)}
    base = {d: np.concatenate([s["five"][1:] for s in sets if s["date"] == d]) for d in set(dates)}
    for keep in (1, .7, .5, .8):
        for part in ((0,) if keep == 1 else (.5, 1)):
            found, mean = [], []
            for _ in range(5 * runs if keep == 1 else runs):
                u = np.empty(len(sets))
                for i, s in enumerate(sets):
                    f, b, n = s["after"][1:, 1], s["five"][1:], len(s["after"]) - 1
                    if n == 1:
                        j = rng.integers(len(pools[s["date"]]))
                        f, b = np.append(f, pools[s["date"]][j]), np.append(b, base[s["date"]][j])
                    m = rng.integers(len(f))
                    own = np.log(1 + keep * (np.exp(f[m] + b[m]) - 1)) - b[m] if rng.random() < part else f[m]
                    u[i] = share(own, np.delete(f, m))
                mean.append(u.mean())
                p = p_lower(u, dates, 999), p_lower(u[rest], dates[rest], 999), p_lower(u, links, 999)
                found.append((p[0] <= LEVEL, p[1] <= LEVEL, p[2] <= .05, p[0] <= LEVEL and p[1] <= LEVEL and p[2] <= .05))
            print(f"  rotation × {keep} in {part:.0%} of calls: by date, without the largest date, by linked dates, all three",
                  np.mean(found, 0).round(3), f"mean share {np.mean(mean):.3f}")


def slide(tags, spent, seed, runs):
    """Score whole call sequences slid by a random time within each record: real bunching, no meaning."""
    rng = np.random.default_rng(seed)
    for _ in range(runs):
        moved, lead = {}, {}
        for label, tag in tags.items():
            ok = np.flatnonzero(np.isfinite(tag.five))
            low, span = ok[0] / 10 + 10, (ok[-1] - ok[0]) / 10 - 20
            by = rng.uniform(120, span - 120)

            def to(t):
                return low + (t - low + by) % span
            moved[label] = new = copy.copy(tag)
            new.calls = sorted((to(s), to(s) + e - s, v, row) for s, e, v, row in tag.calls)
            new.start = {v: np.sort(to(t)) for v, t in tag.start.items()}
            lead[label] = to(np.array(spent.get(label, [])))
        done = times(moved, lead)
        for name in ("fresh", "voice", "rest"):
            sets = select(moved, lead, name, done=done if name == "rest" else None)[0]
            u = np.array([share(s["after"][0, 1], s["after"][1:, 1]) for s in sets])
            print(f"{name} {u.mean():.4f} p={p_lower(u, np.array([s['date'] for s in sets]), 1999):.4f} n={len(u)}", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--calibrate", action="store_true")
    parser.add_argument("--slide", type=int, nargs=2, metavar=("SEED", "RUNS"))
    parser.add_argument("--only", nargs="+", choices=RULES)
    args = parser.parse_args()
    tags, spent = read(args.root)
    if args.slide:
        return slide(tags, spent, *args.slide)
    group = linked(tags)
    print(len(set(group.values())), "groups of linked dates", group)
    done = times(tags, spent)
    for name in args.only or RULES:
        sets, tally = select(tags, spent, name, done=done if name == "rest" else None)
        prior = np.mean([share(s["five"][0], s["five"][1:]) for s in sets])
        print(f"{name}: {dict(tally)} tags {len({s['tag'] for s in sets})} matched moments "
              f"{sum(len(s['after']) - 1 for s in sets)}, outranked before the call {prior:.3f}")
        print("  by date", dict(Counter(s["date"] for s in sets)))
        if args.calibrate and name in ("fresh", "voice", "rest"):
            calibrate(sets, group)
        if not args.calibrate:
            score(sets, group)
            if name == "fresh":
                for shift in (-12, -8, -4, 4, 8, 12):
                    print(f"  time zero moved by {shift:+} s")
                    score(select(tags, spent, name, shift)[0], group)


if __name__ == "__main__":
    main()
