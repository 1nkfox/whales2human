"""What source readings suffice to determine the sign of a small update?"""

import itertools
from collections import defaultdict

import numpy as np

from continuous import S, envelope, source


def characterize(signs):
    unresolved = sum(s == "?" for s in signs.values())

    def split(indices):
        cells = defaultdict(set)
        for code, v in signs.items():
            cells["".join(code[i] for i in indices)].add(v)
        return {r: next(iter(v)) if len(v) == 1 else "?" for r, v in cells.items()}

    smallest = []
    for k in range(4):
        smallest = [
            [i + 1 for i in ix]
            for ix in itertools.combinations(range(3), k)
            if "?" not in split(ix).values()
        ]
        if smallest:
            break
    return dict(
        uncertain=unresolved,
        negative=[k for k, v in signs.items() if v == "-"],
        positive=sum(s == "+" for s in signs.values()),
        minimum_sets=smallest,
        one_reading={str(i + 1): split([i]) for i in range(3)},
    )


def inspect_roles(root, out, beta, approved):
    fixed = defaultdict(list)
    shifted = defaultdict(list)
    for r in approved:
        shifted[r["code"]].append(r["slope"])
        if r["fixed"]:
            fixed[r["code"]].append(r["slope"])
    assert len(fixed) == len(shifted) == 27
    totals = {code: np.zeros(2) for code in fixed}
    # Unlike the primary route, step through *all* ticks in each file.
    for k, stop, base, pool in source(root, out):
        if not k.startswith("sw143a"):
            continue
        active = k == "sw143a_Coda_2"
        if active:
            assert len(pool) == 3

        def contribution(added):
            a = b = 0.0
            for t in range(3 * S, stop - S // 5 + 1, S // 5):
                low, high = envelope(base + added, t, beta, True)[2:4]
                a += low
                b += high
            return np.array([a, b])

        base_only = contribution([])
        for code in totals:
            if active:
                added = [
                    (int(c == "B"), x, S // 50) for c, x in zip(code, pool) if c != "-"
                ]
                totals[code] += contribution(added)
            else:
                totals[code] += base_only
    for code, v in shifted.items():
        assert totals[code][0] - 1e-9 <= min(v) <= max(v) <= totals[code][1] + 1e-9
    results = {}
    for name, table in [("fixed", fixed), ("three", shifted), ("continuous", totals)]:
        signs = {
            k: ("+" if min(v) > 1e-8 else "-" if max(v) < -1e-8 else "?")
            for k, v in table.items()
        }
        results[name] = characterize(signs)
        results[name]["unresolved"] = [k for k, v in signs.items() if v == "?"]
    return results
