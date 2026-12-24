"""Counted after the score of codas-plan.md, no vote. Is the spacing right only because the whale that called last goes on?

python3 -I codas_after.py TABLES FOLDER        TABLES as for codas.py, FOLDER holds codas-voices.csv
"""
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import codas  # noqa: E402
from codas import say  # noqa: E402


def clear_runs(tables, folder, wanted):
    """The runs with a clear spacing (rule 7), in order of time, with spacing and spectrum."""
    voices = {int(r[0]): np.array(r[2:], float) for r in list(csv.reader((folder / "codas-voices.csv").open()))[1:]}
    return [c | {"v": voices[c["row"]][0], "bands": voices[c["row"]][6:]} for c in codas.needed(codas.runs(tables, wanted))
            if c["row"] in voices and voices[c["row"]][1] >= codas.CLEAR and round(abs(voices[c["row"]][2] - voices[c["row"]][3]), 3) <= codas.AGREE]


def cases_of(ok):
    """Rule 8: own run, other run, coda."""
    three = [(own[-1], other[-1], m) for m in ok if m["coda"] for own, other in [codas.before(ok, m)] if own and other]
    return [c for c in three if round(abs(c[0]["v"] - c[1]["v"]), 3) >= codas.LEAST]


def sign(own, other, m):
    return np.sign(round(abs(other["v"] - m["v"]) - abs(own["v"] - m["v"]), 6))


def report(name, x, block, where):
    x, rng = np.array(x), np.random.default_rng(2)
    print(f"  {name}: {say(x)}", end="")
    if len(x):
        print(f", {len(set(block))} blocks, p = {codas.chance(x, np.array(block), rng)[0]:.4f}; " + ", ".join(f"{e} {say(x[np.array(where) == e])}" for e in dict.fromkeys(where)))
    else:
        print()


def main():
    tables, folder = Path(sys.argv[1]), Path(sys.argv[2])
    for title, wanted in (("TEST", codas.TEST), ("19 JULY", ("1706-58",))):
        ok = clear_runs(tables, folder, wanted)
        cases, turned = cases_of(ok), []
        for m in (m for m in ok if m["coda"]):
            own, other = codas.before(ok, m)
            older = [c for c in own if other and c["t"] < other[-1]["t"]]
            if older and round(abs(older[-1]["v"] - other[-1]["v"]), 3) >= codas.LEAST:
                turned.append((older[-1], other[-1], m))
        print(title)
        rest = lambda c: c[2]["t"] - c[0]["end"]  # noqa: E731
        groups = {"as scored": cases, "the other whale always called last (own: the last clear run that began before the other's)": turned,
                  "own whale called last": [c for c in cases if c[0]["t"] > c[1]["t"]], "other whale called last": [c for c in cases if c[0]["t"] < c[1]["t"]],
                  **{f"own run ended {s} s or more before the coda": [c for c in cases if rest(c) >= s] for s in (1, 2, 5, 10)}}
        for n, g in groups.items():
            report(n, [sign(*c) for c in g], [c[2]["block"] for c in g], [c[2]["field"] for c in g])
        agree = [c for c in cases if (sign(*c) > 0) == (c[0]["t"] > c[1]["t"])]
        print(f"  spacing and the last caller name the same whale in {len(agree)} of {len(cases)} cases: right in {say([sign(*c) for c in agree])}")
        if title == "TEST":
            print("  each wrong case: encounter, UTC, spacing of the coda, own run (seconds before), other run (seconds before)")
            for i, j, m in (c for c in cases if sign(*c) <= 0):
                clock = f"{int(m['t'] // 3600) % 24:02d}:{int(m['t'] // 60) % 60:02d}:{int(m['t'] % 60):02d}"
                print(f"    {m['field']} {m['enc']} {clock}  {m['v']:.2f}  {i['v']:.2f} ({m['t'] - i['end']:.0f})  {j['v']:.2f} ({m['t'] - j['end']:.0f})")
        print("  pairs of clear runs, both spacings within .1 ms, by the time between them")
        for a, b in ((0, 5), (5, 10), (10, 20), (20, 40), (40, 60)):
            got = {"one": [], "two": []}
            for k, m in enumerate(ok):
                for c in ok[:k]:
                    if c["enc"] == m["enc"] and a <= m["t"] - c["end"] < b:
                        turn = round(abs(c["d"] - m["d"]), 3)
                        if turn <= codas.SAME or turn >= codas.APART:
                            got["one" if turn <= codas.SAME else "two"].append(1 if round(abs(c["v"] - m["v"]), 3) <= .1 else -1)
            print(f"    {a} to {b} s: from one direction {say(got['one'])}, from two {say(got['two'])}")


if __name__ == "__main__":
    main()
