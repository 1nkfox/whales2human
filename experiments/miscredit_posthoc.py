"""Usage: python3 -I experiments/miscredit_posthoc.py DATA_DIR [--procs N] | --figure

Additions to T-1232 after the plan was frozen. (1) Where the frozen readings mislead, as @DenisSergeevitch asked in
review: wrong labels with strange pulse intervals, and wrong labels together with holding back. (2) What the hazard
ratios of the real recordings mean if nobody responds and all labels are right: the reference that earlier pages took to
be 1. (3) What either explanation predicts, next to the real ratios. (4) The same ratios without the tag that supplies
most starts. DATA_DIR is the one of miscredit.py. --figure draws miscredit.svg from the recorded output of (2) and (3).
"""

import argparse
import multiprocessing
import re
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import miscredit as mc

BOTH = ((0.1, 0.7), (0.1, 0.8), (0.05, 0.7))  # share of wrong labels; part of the starts within 2 s still made
_JOB = {}


def one(job):
    name, share, kept, joins, number = job
    rng = np.random.default_rng((mc.SEED, 7, number, *(round(1000 * x) for x in (share, kept, joins)), *name.encode()))
    return mc.measure(mc.world(_JOB[name], rng, share=share, kept=kept, joins=joins)[0])


def rates(made, name, some):
    got = [mc.reading(mc.verdict(made, name, x)) for x in some]
    return "; ".join(f"{got.count(words) / len(got):.2f}" for words in mc.READINGS.values())


def expected(made, name, kinds, seen, column):
    """The worlds that miscredit.odds compares: median, 5% and 95% of their silence after near or far codas."""
    pool = np.concatenate([w for k, w in made.items() if k[0] == name and k[1] in kinds])
    match = [mc.CLOSE + mc.FAR - column, mc.JOINING]
    off = (((pool[:, match] - seen[match]) / made[name, "mistakes", 0, 0][:, match].std(0)) ** 2).sum(1)
    n = len(pool) // mc.MATCHED
    return np.exp(np.percentile(pool[np.argpartition(off, n)[:n], column], (50, 5, 95)))


def figure():
    """Real ratios as dots, and what each explanation predicts as bars, from the recorded output."""
    here = Path(__file__).parent
    text = (here / "miscredit-checks.md").read_text()
    span = r"([\d.]+) \(([\d.]+)-([\d.]+)\)"
    left, wide, high = 250, 330, 300
    x = lambda v: np.log(v / 0.35) / np.log(1.7 / 0.35) * wide
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {left + 2 * wide + 60} {high}" font-family="sans-serif" font-size="14">',
        f'<rect width="{left + 2 * wide + 60}" height="{high}" fill="#fff"/>',
    ]
    rows = (("Nobody responds", "#8a8a8a"), ("Wrong labels", "#c0392b"), ("Holds back after every coda", "#1f5f8b"))
    for k, (words, color) in enumerate(rows):
        for m, kind in enumerate(("near", "far")):
            out.append(
                f'<text x="{left - 14}" y="{90 + 74 * k + 26 * m}" text-anchor="end" fill="{color}">{words + ", " if not m else ""}{kind}</text>'
            )
    for c, (name, title) in enumerate((("S19A", "2014-2016"), ("S04", "2018"))):
        x0 = left + c * (wide + 40)
        out.append(
            f'<text x="{x0 + wide / 2}" y="24" text-anchor="middle" fill="#222" font-weight="bold">{title}</text>'
        )
        for v in (0.5, 0.7, 1, 1.4):
            out.append(f'<path d="M{x0 + x(v):.1f} 60V{high - 42}" stroke="{"#999" if v == 1 else "#e3e3e3"}"/>')
            out.append(f'<text x="{x0 + x(v):.1f}" y="{high - 22}" text-anchor="middle" fill="#555">{v}</text>')
        for m, kind in enumerate(("near", "far")):
            free = re.search(rf"  {name} after {kind} codas: {span}; real ([\d.]+)", text).groups()
            real = float(free[3])
            bars = [
                free[:3],
                *(
                    re.search(rf"  {name} after {kind} codas, {who}: {span}", text)
                    for who in ("wrong labels", "holding back")
                ),
            ]
            for k, (bar, (_, color)) in enumerate(zip(bars, rows, strict=True)):
                y = 85 + 74 * k + 26 * m
                if bar:
                    mid, low, top = map(float, bar if isinstance(bar, tuple) else bar.groups())
                    out.append(
                        f'<path d="M{x0 + x(low):.1f} {y}H{x0 + x(top):.1f}" stroke="{color}" stroke-width="9" opacity="0.45"/>'
                    )
                    out.append(f'<path d="M{x0 + x(mid):.1f} {y - 7}v14" stroke="{color}" stroke-width="2"/>')
                out.append(f'<circle cx="{x0 + x(real):.1f}" cy="{y}" r="5" fill="#111"/>')
    out.append(
        f'<text x="{left + wide + 20}" y="{high - 4}" text-anchor="middle" fill="#555">starts of the wearer within 2 s, relative to its own rhythm (dots: real recordings)</text></svg>'
    )
    (here / "miscredit.svg").write_text("\n".join(out) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data", type=Path, nargs="?")
    ap.add_argument("--figure", action="store_true")
    ap.add_argument("--procs", type=int, default=1)
    args = ap.parse_args()
    if args.figure:
        return figure()
    cohorts = mc.load(args.data)
    made = mc.worlds(cohorts, args.procs)
    _JOB.update(cohorts)
    print(f"== How often each frozen reading comes out: {'; '.join(mc.READINGS.values())}")
    for name in cohorts:
        for kind in ("mistakes", *mc.NOISY):
            for share in (0.1, 0.2):
                for j in mc.JOINS[1:3]:
                    words = "as many look far as of the wearer's own" if kind == "mistakes" else kind
                    some = made[name, kind, share, j][: mc.WORLDS // 2]
                    print(
                        f"  {name}, {100 * share:.0f}% wrong labels, {words}, {100 * j:.0f}% joins: {rates(made, name, some)}"
                    )
        for share, kept in BOTH:
            for j in mc.JOINS[1:3]:
                with multiprocessing.get_context("fork").Pool(args.procs) as pool:
                    some = np.array(
                        pool.map(one, [(name, share, kept, j, i) for i in range(mc.WORLDS // 2)], chunksize=10)
                    )
                print(
                    f"  {name}, {100 * share:.0f}% wrong labels and {100 * kept:.0f}% of the starts made, {100 * j:.0f}% joins: {rates(made, name, some)}"
                )
    print(
        "== If nobody responds and all labels are right: median (5-95%), and how often the ratio is as low as the real one"
    )
    for name, tags in cohorts.items():
        seen = mc.measure(tags)
        pool = np.concatenate([made[name, "mistakes", 0, j] for j in mc.JOINS])
        off = np.abs(pool[:, mc.JOINING] - seen[mc.JOINING])
        some = pool[np.argsort(off)[: mc.WORLDS]]
        for column, words in ((mc.ALL, "after any coda"), (mc.CLOSE, "after near codas"), (mc.FAR, "after far codas")):
            low, mid, high = np.exp(np.percentile(some[:, column], (5, 50, 95)))
            print(
                f"  {name} {words}: {mid:.2f} ({low:.2f}-{high:.2f}); real {np.exp(seen[column]):.2f}, reached in {(1 + (some[:, column] <= seen[column]).sum()) / (1 + len(some)):.4f}"
            )

    print(
        "== What each explanation predicts: median (5-95%) of the simulated recordings that the primary test compares"
    )
    for name, tags in cohorts.items():
        seen = mc.measure(tags)
        for kinds, column, words in (
            (("mistakes",), mc.FAR, "far codas, wrong labels"),
            (mc.ANSWERS, mc.CLOSE, "near codas, holding back"),
        ):
            mid, low, high = expected(made, name, kinds, seen, column)
            print(f"  {name} after {words}: {mid:.2f} ({low:.2f}-{high:.2f}); real {np.exp(seen[column]):.2f}")
    print("== S19A by tag: starts, and the hazard ratio after near codas, after far codas and for joining")
    most = max(cohorts["S19A"], key=lambda t: len(t.start))
    for words, tags in (
        ("the tag with most codas", [most]),
        ("the other tags", [t for t in cohorts["S19A"] if t is not most]),
    ):
        starts = sum(int(t.silences()[:, 2].sum()) for t in tags)
        print(f"  {words}: {starts} starts; " + ", ".join(f"{np.exp(x):.2f}" for x in mc.measure(tags)[1:]))


if __name__ == "__main__":
    main()
