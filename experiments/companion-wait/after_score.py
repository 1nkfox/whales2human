"""After the score, nothing here was in the plan. What does the difference rest on: the clicks, stays that the lists miss, or pairs that come up together?

after_score.py clall.txt S06 [--stays]

S06 is a folder with the files named in pressure.sha256 and no other tag. Needs scipy. --stays also lists single stays: the click table has no licence, keep them local.
"""
import sys

import numpy as np
from companion_wait import CLOCKS, DRAWS, SPEED, both, hunts, moved, moves, pool, read, state, stays, sums, true_clock, verdict
from companion_wait import cue as planned
from surface_time import at_surface, pressure


def listed(t, z):
    """When a tag came up after each hunt and when it left before each, from its click list."""
    first, last = hunts(t, z)
    return last + z[np.searchsorted(t, last)] / SPEED, first - z[np.searchsorted(t, first)] / SPEED


def recorded(p, fs):
    """The same from pressure, around dives of 10 min or more below 200 m: first and last second above 5 m. And the stays between two such dives."""
    edge = np.flatnonzero(np.diff(np.r_[False, p > 200, False]))
    dive = edge[1::2] - edge[::2] >= 600 * fs
    came, left, table = [], [], []
    for a, b in zip(np.r_[0, edge[1::2][dive]], np.r_[edge[::2][dive], len(p)]):
        top = (a + np.flatnonzero(p[a:b] < 5)) / fs
        if len(top) and a:
            came.append(top[0])
        if len(top) and b < len(p):
            left.append(top[-1])
        if len(top) and a and b < len(p):
            table.append((top[0], (top[-1] - top[0]) / 60))
    return (np.array(came), np.array(left)), np.array(table).reshape(-1, 2).T


def cue(lists, records, date, i, when, shift):
    """The plan's cue. A companion in no clear state is settled by pressure, as long as it dives again later and so still wears the tag:
    it counts as clicking below 200 m unless it is climbing, and as silent above 20 m."""
    own, found = CLOCKS[date], []
    for j in own:
        if j != i:
            at = when + own[i] - own[j] + shift
            s = state(lists[date + j][0], at)
            if date + j in records:
                p, fs = records[date + j]
                known = (at >= 60) & (at * fs < np.flatnonzero(p > 200)[-1])
                k = np.where(known, at * fs, 60 * fs).astype(int)
                deep = (p[k] > 200) & (p[k - int(60 * fs)] - p[k] < 30)
                s = np.where(np.isnan(s) & known, np.where(deep, 1, np.where(p[k] < 20, 0, np.nan)), s)
            found.append(s)
    clear = np.isfinite(found).sum(0)
    return np.nansum(found, 0) / np.where(clear, clear, np.nan)


def apart(times, date, i, when, shift):
    """Minutes from each moment to the nearest one at which a companion did the same."""
    own = CLOCKS[date]
    return np.min([np.abs((when + own[i] - own[j] + shift)[..., None] - times[date + j]).min(-1) for j in own if j != i], 0) / 60


def cases(rule, data, shift, turn=None):
    """As in companion_wait.py with another cue: rule(share of companions clicking, minutes apart). Stays without the plan's cue stay out."""
    lists, records, ends, whales = data
    came = {tag: e[0] for tag, e in ends.items()}
    for date, i, (up, y) in whales:
        up, y = up[:, None], y[:, None]
        if turn and len(y):
            new = y[(np.arange(len(y))[:, None] + turn(len(y))) % len(y), 0]
            up, y = moved(up, y, new), new
        on = cue(lists, records, date, i, up, shift(date, i))
        yield date, y, np.where(np.isnan(on), np.nan, rule(on, apart(came, date, i, up, shift(date, i))))


def minutes(rows, found):
    """Minutes the cue adds and their 95% range, as in companion_wait.py."""
    rows, grid = list(rows), np.arange(-15, 15.01, .1)
    z = np.array([pool(sums((date, y - k * np.nan_to_num(on), on) for date, y, on in rows))[1][0] for k in grid])
    low, middle, high = np.array([np.nanpercentile(pool(x)[1], [2.5, 50, 97.5]) for x in found[1:]]).T
    inside, off = grid[(z >= low.min()) & (z <= high.max())], np.abs(z - middle[0])
    return grid[off <= off.min() + 1e-9].mean(), inside.min(), inside.max()


def each(data):
    """Tag, hour on the date's clock, minutes, minutes against the whale's own middle, cue, minutes to a companion's coming up and to its leaving."""
    lists, records, ends, whales = data
    came, left = ({tag: e[k] for tag, e in ends.items()} for k in (0, 1))
    for date, i, (up, y) in whales:
        when, down = up[:, None], (up + 60 * y)[:, None]
        yield from zip([date + i] * len(y), (up + CLOCKS[date][i]) / 3600, y, y - np.median(y) if len(y) else y, cue(lists, records, date, i, when, 0)[:, 0],
                       apart(came, date, i, when, 0)[:, 0], apart(left, date, i, down, 0)[:, 0])


def report(name, data, rng):
    _, _, y, away, on, up, down = (np.array(x) for x in zip(*each(data)))
    print(f"\n{name}: {len(y)} stays\n{'companions, and what one did within 5 min of the listener':58s} stays   against own middle, min (quarters)   over 15 min")
    for what, among in (("all clicking", on == 1), ("all silent", on == 0)):
        for label, k in ((what, among), ("  neither came up nor went down with it", among & (up >= 5) & (down >= 5)), ("  only went down with it", among & (up >= 5) & (down < 5)),
                         ("  only came up with it", among & (up < 5) & (down >= 5)), ("  both", among & (up < 5) & (down < 5))):
            print("{:58s} {:5d}   {:14.1f} ({:+.1f} to {:+.1f})   {:18d}".format(label, k.sum(), *np.percentile(away[k], [50, 25, 75]) if k.any() else [np.nan] * 3, (y[k] > 15).sum()))
    print(f"{'which stay is the longer?':46s} weight share  chance p, turned / clock  minutes added")
    for label, rule in (("more companions clicking, as in the plan", lambda on, gap: on),
                        ("  among stays 5 min or more from a companion's", lambda on, gap: np.where(gap >= 5, on, np.nan)),
                        ("  among stays 5 to 15 min from a companion's", lambda on, gap: np.where((gap >= 5) & (gap < 15), on, np.nan)),
                        ("a companion came up within 3 min", lambda on, gap: gap < 3),
                        ("a companion came up within 5 min", lambda on, gap: gap < 5),
                        ("a companion came up within 10 min", lambda on, gap: gap < 10)):
        found = (sums(cases(rule, data, true_clock)), sums(cases(rule, data, true_clock, lambda n: rng.integers(0, n, DRAWS))),
                 sums(cases(rule, data, lambda date, i: moves(rng, DRAWS))))
        print("{:46s} {:4.1f}   {:.2f}   {:.2f}   {:.3f}   {:.3f}        {:+.1f} ({:+.1f} to {:+.1f})".format(
            label, sum(found[0].values())[1, 0], *verdict(found), *minutes(cases(rule, data, true_clock), found)))


def limits(lists, data, records, rng):
    """Shared clicks, the longest stay, silences left out, the error of the estimate, one clock."""
    whales, clock = list(stays(lists)), CLOCKS["sw15_078"]
    rows, same = list(each(data)), np.concatenate([t[6] for *_, t in whales]) > 0
    _, _, _, away, on, up, down = (np.array(x)[same] for x in zip(*rows))
    k = on == 0
    print(f"stays that begin or end on clicks two lists share: {same.sum()}, with all companions clicking {(on == 1).sum()}, silent {k.sum()}, unclear {np.isnan(on).sum()}\n"
          f"  of the silent ones {(up[k] < 5).sum()} began within 5 min of a companion's and {(down[k] < 5).sum()} ended within 5 min of one; middle {np.median(away[k]):+.1f} min against the whale's own")

    (a, deep), (b, other), own = lists["sw21_215a"], lists["sw21_215b"], CLOCKS["sw21_215"]
    n = np.searchsorted(a, next(up[np.argmax(y)] for date, i, (up, y, *_) in whales if date + i == "sw21_215a"))
    late = np.abs(a[n - 20:n, None] + own["a"] - b - own["b"])
    near, k = late.argmin(1), late.min(1) < .01
    print(f"the stay of 54 min, sw21_215a: {k.sum()} of the last 20 clicks before it are also in the list of b, within 10 ms, and there the two whales' own depths differ by "
          f"{np.abs(deep[n - 20:n] - other[near])[k].max():.1f} m at most\n  last click at {deep[n - 1]:.0f} m, next click {(a[n] - a[n - 1]) / 60:.0f} min later at {deep[n]:.0f} m")

    left = [(date + i in records, planned(lists, date, i, t[0, t[4] >= 60, None], 0)[:, 0]) for date, i, t in stays(lists, limit=np.inf)]
    print(f"silences of an hour or more beside clicking companions: {sum((on == 1).sum() for _, on in left)}, on tags with pressure {sum((on == 1).sum() for known, on in left if known)}")
    error = {1: [], 0: []}
    for date, i, t in whales:
        for w, y, on in zip(*t[:2], planned(lists, date, i, t[0, :, None], 0)[:, 0]) if date + i in records else ():
            if on in error:
                a, b = at_surface(*records[date + i], w - 300, w + 60 * y + 300)
                error[on].append(y - (b - a) / 60)
    print("stay from clicks minus the same stay from pressure, middle: " + ", ".join(f"{np.median(error[on]):+.1f} min beside {name} companions ({len(error[on])})"
                                                                                     for on, name in ((1, "clicking"), (0, "silent"))) + "\n")

    def line(name, chosen=whales):
        print("{:46s} {:.2f}   {:.2f}   {:.3f}   {:.3f}".format(name, *verdict(both(lists, chosen, true_clock, rng))))

    def cues():
        return np.concatenate([planned(lists, date, i, t[0, :, None], 0)[:, 0] for date, i, t in whales])
    line("the score")
    line("without the stay of 54 min", [(date, i, t[:, t[1] < 50]) for date, i, t in whales])
    right, before = clock["d"], cues()
    for late in (-20, 20):
        clock["d"] = right + late
        line(f"sw15_078d {late:+d} s, {(~np.isclose(before, cues(), equal_nan=True)).sum()} cues change")
    clock["d"] = right


if __name__ == "__main__":
    clicks, draw = read(sys.argv[1]), np.random.default_rng(4)
    deep = {tag: record for tag, record in pressure(sys.argv[2]) if tag in clicks}
    ends, short = {tag: listed(*rows) for tag, rows in clicks.items()}, [(date, i, table[:2]) for date, i, table in stays(clicks)]
    scored = clicks, {}, ends, short
    full = [(date, i, recorded(*deep[date + i])[1] if date + i in deep else table) for date, i, table in short]
    completed = clicks, deep, ends | {tag: recorded(*record)[0] for tag, record in deep.items()}, full
    mute = {tag: (np.empty(0), np.empty(0)) for tag in clicks}
    limits(clicks, scored, deep, draw)
    report("CLICK LISTS, as scored", scored, draw)
    report(f"LISTS COMPLETED with pressure on {len(deep.keys() & {date + i for date, i, _ in short})} tags", completed, draw)
    report("PRESSURE ALONE for both whales", (mute, deep, completed[2], [w for w in full if w[0] + w[1] in deep]), draw)
    rows = list(each(completed))
    long = [(tag[:8], hour, up < 5) for tag, hour, y, _, _, up, _ in rows if y > 15]
    near = sorted((date, hour) for date, hour, close in long if close)
    print(f"\nLists completed: {sum(row[5] < 5 for row in rows)} of {len(rows)} stays began within 5 min of a companion's. Of {len(long)} stays over 15 min {len(near)} did, "
          f"on {1 + sum(a[0] != b[0] or b[1] - a[1] > 1 / 12 for a, b in zip(near, near[1:]))} occasions and {len({date for date, _ in near})} dates")
    if "--stays" in sys.argv:
        print("\nStays over 15 min or more than 5 min from the whale's own middle, lists completed: hour, minutes, against own middle, companions clicking,"
              "\nminutes to a companion's coming up and to its going down")
        for tag, *row in rows:
            if row[1] > 15 or abs(row[2]) > 5:
                print("  {}  {:6.2f} {:7.1f} {:+7.1f} {:6.2f} {:6.1f} {:6.1f}".format(tag, *row))
