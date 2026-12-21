"""W03 lag check: cutoff-free score, within-recording exact null, leave-one-out, margin check.

Reads only experiments/paired-starts.csv. Plan: experiments/w03-lag-plan.md.
"""
import csv
import itertools
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent


def auc(rows, labels):
    pos = [r["lag"] for r, y in zip(rows, labels) if y]
    neg = [r["lag"] for r, y in zip(rows, labels) if not y]
    if not pos or not neg:
        return None
    s = sum(Fraction(1) if p < n else Fraction(1, 2) if p == n else 0 for p in pos for n in neg)
    return s / (len(pos) * len(neg))


def main():
    with (HERE / "paired-starts.csv").open(newline="", encoding="utf-8") as f:
        rows = [
            {"rec": r["recording"], "date": r["date"], "lag": float(r["lag_ms"]),
             "margin": float(r["margin_ms"]), "y": r["both_split"] == "1"}
            for r in csv.DictReader(f)
        ]
    y = [r["y"] for r in rows]
    obs = auc(rows, y)
    print(f"opportunities {len(rows)}, joint changes {sum(y)}, recordings {len({r['rec'] for r in rows})}, dates {len({r['date'] for r in rows})}")
    print(f"observed AUC {float(obs):.4f} ({obs})")

    # Exact within-recording null.
    recs = sorted({r["rec"] for r in rows})
    idx = {k: [i for i, r in enumerate(rows) if r["rec"] == k] for k in recs}
    choices = [list(itertools.combinations(idx[k], sum(y[i] for i in idx[k]))) for k in recs]
    total = hits = 0
    for combo in itertools.product(*choices):
        lab = [False] * len(rows)
        for group in combo:
            for i in group:
                lab[i] = True
        total += 1
        hits += auc(rows, lab) >= obs
    print(f"within-recording reassignments {total}, AUC >= observed {hits}, exact p {hits / total:.4f}")

    # Leave one recording out.
    loo = []
    for k in recs:
        keep = [r for r in rows if r["rec"] != k]
        a = auc(keep, [r["y"] for r in keep])
        loo.append(a)
        print(f"drop {k}: n {len(keep)}, AUC {'n/a' if a is None else f'{float(a):.4f}'}")
    worst = min(a for a in loo if a is not None)
    print(f"minimum leave-one-recording-out AUC {float(worst):.4f}")

    # Margin check: margin = lag - first gap of earlier call.
    gaps = [r["lag"] - r["margin"] for r in rows if r["y"]]
    print("split-five first gaps (ms):", ", ".join(f"{g:.2f}" for g in gaps))
    print("non-change first gaps (ms):", ", ".join(f"{r['lag'] - r['margin']:.2f}" for r in rows if not r["y"]))
    flips = []
    for r in rows:
        if r["y"]:
            continue
        n = sum(r["lag"] - g < 0 for g in gaps)
        if n:
            flips.append((r["rec"], r["lag"], n))
    for rec, lag, n in flips:
        print(f"non-change {rec} lag {lag:.2f} ms negative under {n}/3 split gaps")
    print(f"non-change opportunities that would turn negative: {len(flips)}")

    fail = hits / total >= 0.05 or worst < 0.75
    print("verdict short-lag association:", "FAILS" if fail else "survives", "this check")
    print("verdict margin sign:", "not informative beyond lag" if len(flips) >= 2 else "adds information")


if __name__ == "__main__":
    main()
