"""Post-hoc falsification checks for experiments/tempo-agreement-scale (stdlib only).

Tests two confounds not in the frozen plan:
1. Time-direction symmetry: compares past 5 s (0 < t_i - t_j <= 5 s) vs future 5 s
   (0 < t_j - t_i <= 5 s) against > 15 s episode baseline.
2. Within-episode circular-shift null (199 draws, seed 2026) shifting each caller's
   timestamps independently modulo episode span to preserve within-caller autocorrelation.

Usage:
    python3 -I experiments/tempo-agreement-scale/posthoc_falsify.py \
        "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv"
"""
from __future__ import annotations

import argparse
import importlib.util
import random
from collections import defaultdict
from pathlib import Path

_spec = importlib.util.spec_from_file_location("score", Path(__file__).resolve().with_name("score.py"))
assert _spec and _spec.loader
score = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(score)


def run_falsify(rows: list[dict], label: str) -> None:
    by_kind: dict[tuple, list[float]] = defaultdict(list)
    for r in rows:
        by_kind[r["kind"]].append(r["raw_tempo"])
    km = {k: sum(v) / len(v) for k, v in by_kind.items()}
    vals = [r["raw_tempo"] - km[r["kind"]] for r in rows]
    by_ep: dict[str, list[int]] = defaultdict(list)
    for i, r in enumerate(rows):
        by_ep[r["ep"]].append(i)

    # 1. Past 5 s vs Future 5 s symmetry
    by_day: dict[str, list[tuple[float, float, float]]] = defaultdict(list)
    for ep, idxs in by_ep.items():
        day = rows[idxs[0]]["day"]
        for i in idxs:
            ri = rows[i]
            past = [abs(vals[i] - vals[j]) for j in idxs if j != i and rows[j]["whale"] != ri["whale"] and 0.0 < ri["t"] - rows[j]["t"] <= 5.0]
            fut = [abs(vals[i] - vals[j]) for j in idxs if j != i and rows[j]["whale"] != ri["whale"] and 0.0 < rows[j]["t"] - ri["t"] <= 5.0]
            far = [abs(vals[i] - vals[j]) for j in idxs if j != i and rows[j]["whale"] != ri["whale"] and abs(ri["t"] - rows[j]["t"]) > 15.0]
            if past and fut and far:
                by_day[day].append((sum(past) / len(past), sum(fut) / len(fut), sum(far) / len(far)))
    days = sorted(by_day)
    dp = sum(sum(x[0] for x in by_day[d]) / len(by_day[d]) for d in days) / len(days)
    df = sum(sum(x[1] for x in by_day[d]) / len(by_day[d]) for d in days) / len(days)
    de = sum(sum(x[2] for x in by_day[d]) / len(by_day[d]) for d in days) / len(days)
    print(f"{label} Past vs Future 5 s ({len(days)} days, {sum(len(v) for v in by_day.values())} calls):")
    print(f"  past_5s={dp:.5f}, future_5s={df:.5f}, ep_>15s={de:.5f} | fut-past={df - dp:+.5f} (ep-past={de - dp:+.5f}, ep-fut={de - df:+.5f})")

    # 2. Within-episode circular-shift null
    def step_mom_for_times(t_arr: list[float]) -> float:
        day_s: dict[str, list[float]] = defaultdict(list)
        for ep, idxs in by_ep.items():
            day = rows[idxs[0]]["day"]
            for i in idxs:
                wi = rows[i]["whale"]
                ti = t_arr[i]
                m = [abs(vals[i] - vals[j]) for j in idxs if j != i and rows[j]["whale"] != wi and 0.0 < ti - t_arr[j] <= 5.0]
                e = [abs(vals[i] - vals[j]) for j in idxs if j != i and rows[j]["whale"] != wi and abs(ti - t_arr[j]) > 15.0]
                if m and e:
                    day_s[day].append((sum(e) / len(e)) - (sum(m) / len(m)))
        ds = sorted(day_s)
        return sum(sum(day_s[d]) / len(day_s[d]) for d in ds) / len(ds)

    t0 = [r["t"] for r in rows]
    obs = step_mom_for_times(t0)
    rng = random.Random(2026)
    ge = 0
    nulls: list[float] = []
    ep_span: dict[str, tuple[float, float]] = {}
    ep_whales: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for ep, idxs in by_ep.items():
        ts = [t0[i] for i in idxs]
        ep_span[ep] = (min(ts), max(ts) - min(ts) + 1.0)
        for i in idxs:
            ep_whales[ep][rows[i]["whale"]].append(i)
    for _ in range(199):
        ts = list(t0)
        for ep, wmap in ep_whales.items():
            tmin, span = ep_span[ep]
            if span <= 1.0:
                continue
            for _w, idxs in wmap.items():
                shift = rng.uniform(0.0, span)
                for i in idxs:
                    ts[i] = tmin + ((t0[i] - tmin + shift) % span)
        val = step_mom_for_times(ts)
        nulls.append(val)
        if abs(val) >= abs(obs) - 1e-12:
            ge += 1
    print(f"  Circular-shift null (199 draws): obs={obs:+.5f}, null_mean={sum(nulls)/len(nulls):+.5f}, p_circ={(ge+1)/200:.3f}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("s01_csv", type=Path)
    ap.add_argument("s19a_csv", type=Path)
    args = ap.parse_args()
    run_falsify(score.load_s01(args.s01_csv), "S01")
    run_falsify(score.load_s19a(args.s19a_csv), "S19A")


if __name__ == "__main__":
    main()
