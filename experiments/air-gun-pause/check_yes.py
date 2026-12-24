"""Only if the test says yes: could the recordings themselves make any whale look as if it kept step with the shots?

  python3 check_yes.py lay PART TABLES OUT K N   both whales in every recording that counts, part K of N
  python3 check_yes.py verdict SCORES LAID       does the yes stay? SCORES are the lines of the test

1. What the shots add. A peak that comes after many shots at the same lag was made by them. All of these are taken out, and the whale is
   searched again.
2. What the shots hide. In the same recording the clicks of this whale and their echoes are taken out too. In their place we lay the clicks
   of a whale that heard no shots, as loud as the ones taken out. Then step 1 and the search are done again for this deaf whale.

A yes counts only if the whales that heard shots exceed the deaf whales in the same recordings by more than 2.24 errors, in the score that
said yes.
"""

import sys

import numpy as np

import air_gun_pause as g

BEFORE, AFTER = 0.005, 0.030  # s taken out around a click
SAME, PART = 0.012, 0.2  # s: how far the lags of peaks made by shots may lie apart, and after which share of the shots they must come


def counts(r):
    return g.takes_part(r) and r["leak"] <= g.LEAK and g.score(r) is not None


def pairs(rows):
    """Every recording that counts once, up to 10,000, with a whale without shots. No whale twice before all were used."""
    rng = np.random.default_rng([g.a.SEED, 2])
    heard, donors = ([r for r in rows if test(r)] for test in (counts, g.is_donor))
    heard = [heard[k] for k in rng.permutation(len(heard))[: g.DEAF]]
    order = np.concatenate([rng.permutation(len(donors)) for _ in range(len(heard) // len(donors) + 1)])
    return [(r, donors[k]) for r, k in zip(heard, order)]


def by_shots(r):
    """Times of peaks that the shots made. They come after many shots at the same lag, which changes evenly. No whale clicks like that."""
    shots = np.array(r["shots"])
    times = np.concatenate([[], *(np.array(k[0]) for k in r["peaks"] if k)])
    last = np.searchsorted(shots, times, "right") - 1
    k, x = np.r_[last, last - 1], np.tile(np.arange(len(times)), 2)  # after the last shot, or the one before it
    k, x = k[k >= 0], x[k >= 0]
    lag, made = times[x] - shots[k], np.zeros(len(times), bool)
    for _ in range(20):
        best = 0, None
        for drift in np.arange(-25, 26) * 1e-4:
            even = lag - drift * (times[x] - 339)
            order = np.sort(even)
            n = np.searchsorted(order, order + SAME) - np.arange(len(order))
            if len(n) and n.max() > best[0]:
                low = order[int(np.argmax(n))]
                best = int(n.max()), (even >= low) & (even <= low + SAME)
        if best[0] < ((~made).sum() / 678 * SAME + PART) * len(shots):  # more than chance by this share of the shots
            break
        made[x[best[1]]] = True
        lag, x = lag[~made[x]], x[~made[x]]
    return times[made]


def cleaned(r, peaks):
    """The recording with a new search in these peaks, after all that the shots made are taken out. And the times of those."""
    made = by_shots(r | {"peaks": peaks})
    new = r | {"pieces": [], "peaks": []}
    for i, k in enumerate(peaks):
        if k:
            stay = ~np.isin(k[0], made)
            k = np.array(k[0])[stay], np.array(k[1])[stay]
            found = g.whale(*k, g.number(r["file"]) + i) if stay.any() else None
        new["pieces"].append(found and {"tc": found[0], "q": found[1]} if k else None)
        new["peaks"].append(k)
    return new, made


def blank(t, env, clicks):
    """The click band without these clicks: from 5 ms before to 30 ms after each the background stands in their place."""
    _, background = g.a.height(t, env)
    out = env.copy()
    for a, b in zip(np.searchsorted(t, clicks - BEFORE), np.searchsorted(t, clicks + AFTER)):
        out[a:b] = background[a:b]
    return out


def of_whale(piece, peaks):
    """Times of the whale's clicks in a piece, and of their echoes."""
    tc, times = np.array(piece["tc"]), np.array(peaks[0])
    rest = times[~np.isin(times, tc)]
    return np.r_[tc, rest[g.echoes(tc, rest) >= 0]]


def lay(job, sound=None):
    """The scores of the whale that heard the shots, and of a deaf one in the same recording."""
    r, donor = job
    _, (t, env) = sound or g.levels(*g.read(r["file"]))
    r, made = cleaned(r, r["peaks"])
    own, his = (np.concatenate([[], *(p["q"] for p in x["pieces"] if p)]) for x in (r, donor))
    louder = np.median(own) - np.median(his) if len(own) else 0.0
    peaks = []
    for w, mine, k, p in zip(g.pieces(t), r["pieces"], r["peaks"], donor["pieces"]):
        if p:
            gone = np.r_[made[(made >= t[w][0]) & (made <= t[w][-1])], of_whale(mine, k) if mine else []]
            q = np.maximum(np.array(p["q"]) + louder, 0.0)
            p = g.a.clicks(t[w], g.a.lay(blank(t[w], env[w], gone), t[w], np.array(p["tc"]), q))
        peaks.append(p)
    return {"weeks": [g.week(r), g.week(donor)], "heard": [[g.score(r)]], "deaf": [[g.score(cleaned(r, peaks)[0])]]}


def verdict(lines, said, say=print):
    """What is left of a yes. `said` is what the test said for the delay and for the pauses."""
    left = []
    for name, col in (("delay", 0), ("pause", 2)):
        # the week of the second whale has nothing to do with the first one
        heard, deaf = (g.items([{"weeks": r["weeks"][:n], "scores": r[k]} for r in lines], col) for k, n in (("heard", 1), ("deaf", 2)))
        got = {"whales that heard shots": g.a.contrast((1, heard)), "deaf whales": g.a.contrast((1, deaf)), "difference": g.a.contrast((1, heard), (-1, deaf))}
        value, error = got["difference"]
        say(
            f"{name}: the test said {said[name]}. In the same recordings "
            + ", ".join(f"{k} {v:+.4f} ± {e:.4f}" for k, (v, e) in got.items())
            + f", {value / error:+.2f} errors"
        )
        if said[name].startswith("yes"):
            left.append(value > g.Z * error)
            say(f"  the yes {'stays' if left[-1] else 'does not count'}")
    say("the verdict stays yes" if any(left) else "the verdict is no longer yes: undecided" if left else "there was no yes to check")
    return any(left)


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    if step == "lay" and len(rest) == 5:
        k, n = int(rest[3]), int(rest[4])
        rows = g.table(*rest[:2], lambda r: g.takes_part(r) and g.number(r["file"]) % n == k)
        g.each(lay, [(r["file"], (r, d)) for r, d in pairs(rows) if g.number(r["file"]) % n == k], rest[2])
    elif step == "verdict" and len(rest) == 2:
        done, laid = ([r for r in g.lines(folder)] for folder in rest)
        done = [r for r in done if r["leak"] <= g.LEAK]
        want = min(g.DEAF, sum(len(r["weeks"]) == 1 and r["scores"][0][0] is not None for r in done))
        if len({r["job"] for r in laid}) != want or len(laid) != want:
            sys.exit(f"the check is not complete: {len(laid)} of {want}")
        verdict(laid, g.verdict(done, lambda line: None))
    else:
        sys.exit(__doc__)
