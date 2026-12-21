"""How sensitive is T-176 (alternating voices) to the non-focal table-IPI error profile?

Imports experiments/alternating_voices.py (merged on main) unchanged, links
the pinned 144 windows, and re-labels them (supported / discordant /
unresolved) after perturbing the coda IPI of S19A rows with Focal 0
(table -> plausible truth; rate RATE, half doubled, half divided by
U(0.64, 0.91)). Also reports the published labels and how many of the
linked windows contain a non-focal call at all.

    python -I experiments/audio_ipi_bound_t176.py --s01 dialogues.csv --s19a retagged.csv
"""
import argparse
import random
import sys
from collections import Counter, defaultdict
from decimal import Decimal as D


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--code", default=str(__import__("pathlib").Path(__file__).resolve().parent))
    ap.add_argument("--s01", required=True)
    ap.add_argument("--s19a", required=True)
    ap.add_argument("--draws", type=int, default=500)
    ap.add_argument("--rate", type=float, default=0.225, help="non-wearer table error rate (S19A census estimate)")
    a = ap.parse_args()
    sys.path.insert(0, a.code)
    from pathlib import Path
    import alternating_voices as av
    windows = av.selected(Path(a.s01))
    index = defaultdict(list)
    for _, r in av.rows(Path(a.s19a), av.S19A):
        index[r["REC"], D(r["TsTo"])].append(r)
    linked = []
    for w in windows:
        why, full, _ = av.link(w, index)
        if full is None:
            continue
        rws = [index[(w.rec, c.start)][0] for c in w.calls]
        linked.append((w, full, rws))
    lab0 = Counter(av.label(v) for _, v, _ in linked)
    nf = sum(any(r["Focal"] == "0.0" for r in rws) for _, _, rws in linked)
    print(f"linked windows {len(linked)}; published labels {dict(lab0)}; windows with a non-focal call {nf}")
    rng = random.Random(20261221)
    tally = defaultdict(list)
    for _ in range(a.draws):
        fac = {}
        for _, _, rws in linked:
            for r in rws:
                k = id(r)
                if k in fac:
                    continue
                f = D(1)
                if r["Focal"] == "0.0" and rng.random() < a.rate:
                    f = D(2) if rng.random() < 0.5 else D(1) / D(str(round(rng.uniform(0.64, 0.91), 4)))
                fac[k] = f
        pert = [tuple(v * fac[id(r)] for v, r in zip(vals, rws)) for _, vals, rws in linked]
        c = Counter(av.label(v) for v in pert)
        c.update(f"partition {av.partition(v)}" for v in pert)
        for k in ("supported", "discordant", "unresolved", "partition AABB", "partition ABBA"):
            tally[k].append(c[k])
    for k, v in tally.items():
        v.sort()
        print(f"  {k}: published {lab0[k]}, perturbed median {v[len(v) // 2]} "
              f"(2.5-97.5 % {v[int(.025 * len(v))]}-{v[int(.975 * len(v)) - 1]})")
    # null: if every window were truly role-consistent, how many would at least one wrong non-focal view
    # (every simulated error moves a value by >= 9 %, i.e. > 0.10 ms at IPI >= 1.2 ms) turn into a
    # discordant or unresolved window?
    exp = sum(1 - (1 - a.rate) ** sum(r["Focal"] == "0.0" for r in rws) for _, _, rws in linked)
    print(f"  windows expected to contain >= 1 wrong non-focal value at rate {a.rate}: {exp:.1f} of {len(linked)}")
    # the reverse question: how many published 'supported' windows would survive if each non-focal value
    # were wrong at the measured rate
    sup = [(w, v, rws) for w, v, rws in linked if av.label(v) == "supported"]
    k = sum(sum(r["Focal"] == "0.0" for r in rws) for _, _, rws in sup)
    print(f"  supported windows: {len(sup)}, non-focal call views in them {k}; expected wrong at rate "
          f"{a.rate}: {a.rate * k:.1f}")


if __name__ == "__main__":
    main()
