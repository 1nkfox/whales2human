"""Only if the test says yes: could the recordings themselves make any whale look as if it kept step with the shots?

  python3 check_yes.py lay PART TABLES OUT K N          one deaf whale in every recording that counts, part K of N
  python3 check_yes.py verdict PART TABLES SCORES LAID  does the yes stay?

From each recording of a whale that heard shots we take out its clicks with their echoes. In their place we lay the clicks of a whale
that heard no shots, as loud as the ones taken out. Whatever the shots hide or add in these recordings stays. Then we search and score
as in the test. A yes counts only if the whales that heard shots exceed these deaf whales too, by more than 2.24 errors, in the score
that said yes.
"""

import sys

import numpy as np

import air_gun_pause as g

BEFORE, AFTER = 0.005, 0.030  # s taken out around a click


def counts(r):
    return g.takes_part(r) and r["leak"] <= g.LEAK and g.beats(r) is not None


def pairs(rows):
    """Every recording that counts once, up to 10,000, with a whale without shots. No whale twice before all were used."""
    rng = np.random.default_rng([g.a.SEED, 2])
    heard, donors = ([r for r in rows if test(r)] for test in (counts, g.is_donor))
    heard = [heard[k] for k in rng.permutation(len(heard))[: g.DEAF]]
    order = np.concatenate([rng.permutation(len(donors)) for _ in range(len(heard) // len(donors) + 1)])
    return [(r, donors[k]) for r, k in zip(heard, order)]


def blank(t, env, clicks):
    """The click band without these clicks: from 5 ms before to 30 ms after each the background stands in their place."""
    _, background = g.a.height(t, env)
    out = env.copy()
    for a, b in zip(np.searchsorted(t, clicks - BEFORE), np.searchsorted(t, clicks + AFTER)):
        out[a:b] = background[a:b]
    return out


def without(t, env, piece, peaks):
    """The click band of a piece without its whale and the whale's echoes."""
    tc, times = np.array(piece["tc"]), np.array(peaks[0])
    rest = times[~np.isin(times, tc)]
    return blank(t, env, np.r_[tc, rest[g.echoes(tc, rest) >= 0]])


def lay(job, sound=None):
    r, donor = job
    _, (t, env) = sound or g.levels(*g.read(r["file"]))
    loud = [np.median(np.concatenate([p["q"] for p in x["pieces"] if p])) for x in (r, donor)]
    new = []
    for i, (w, mine, p) in enumerate(zip(g.pieces(t), r["pieces"], donor["pieces"])):
        if p:
            e = without(t[w], env[w], mine, r["peaks"][i]) if mine else env[w]
            q = np.maximum(np.array(p["q"]) + loud[0] - loud[1], 0.0)
            found = g.whale(*g.a.clicks(t[w], g.a.lay(e, t[w], np.array(p["tc"]), q)), g.number(r["file"]) + i)
            p = found and {"tc": found[0]}
        new.append(p)
    return {"station": r["station"], "weeks": [g.week(r), g.week(donor)], "scores": [[g.score(r | {"pieces": new})]]}


def verdict(heard, laid, said, say=print):
    """What is left of a yes. `said` is what the test said for the delay and for the pauses."""
    left = []
    for name, col in (("delay", 0), ("pause", 2)):
        value, error = g.a.contrast((1, g.items(heard, col)), (-1, g.items(laid, col)))
        alone, its = g.a.contrast((1, g.items(laid, col)))
        stays = value > g.Z * error
        say(
            f"{name}: the test said {said[name]}. Deaf whales in the same recordings {alone:+.4f} ± {its:.4f}, whales that heard shots over them {value:+.4f} ± {error:.4f}, {value / error:+.2f} errors"
        )
        if said[name].startswith("yes"):
            say(f"  the yes {'stays' if stays else 'does not count'}")
            left.append(stays)
    say("the verdict stays yes" if any(left) else "the verdict is no longer yes: undecided" if left else "there was no yes to check")
    return any(left)


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    if step == "lay" and len(rest) == 5:
        k, n = int(rest[3]), int(rest[4])
        rows = g.table(*rest[:2], lambda r: g.takes_part(r) and g.number(r["file"]) % n == k)
        g.each(lay, [(r["file"], (r, d)) for r, d in pairs(rows) if g.number(r["file"]) % n == k], rest[2])
    elif step == "verdict" and len(rest) == 4:
        rows, done, laid = g.table(*rest[:2]), list(g.lines(rest[2])), list(g.lines(rest[3]))
        if sorted(r["job"] for r in laid) != sorted(r["file"] for r, _ in pairs(rows)):
            sys.exit("the check is not complete")
        done = [r for r in done if r["leak"] <= g.LEAK]
        verdict([r for r in done if len(r["weeks"]) == 1], laid, g.verdict(done, lambda line: None))
    else:
        sys.exit(__doc__)
