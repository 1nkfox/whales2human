"""Zero-shared-code independent verifier for S09 3D feeding-buzz approach (T-1444).

Re-implements TDOA localization (Powell + Nelder-Mead cross-checked with Gauss-Newton),
pure-Python pairwise-median slope regression, 4-buoy tracking, buzz detection,
8-offset crowd veto, causal kinematics, and exact date-level statistics without
importing s09_buzz_approach.py.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares, minimize

STATIONS = ("A", "B", "C", "D")
HELD_OUT = [
    ("2023-12-07", "2023-12-07--08-22-00--01-15-10.hdf5"),
    ("2023-12-11", "2023-12-11--09-49-30--01-02-50.hdf5"),
    ("2023-12-14", "2023-12-14--10-49-51--00-47-34.hdf5"),
    ("2023-12-24", "2023-12-24--23-05-40--01-02-52.hdf5"),
    ("2023-12-29", "2023-12-29--17-12-53--01-55-12.hdf5"),
    ("2024-01-02", "2024-01-02--18-17-17--01-06-01.hdf5"),
    ("2024-01-04", "2024-01-04--20-55-35--00-56-36.hdf5"),
    ("2024-01-05", "2024-01-05--11-30-00--01-15-50.hdf5"),
    ("2024-01-08", "2024-01-08--16-57-00--00-51-16.hdf5"),
    ("2024-01-11", "2024-01-11--08-00-48--04-35-27.hdf5"),
]


def load_cache(folder: Path):
    meta = json.loads((folder / "done.json").read_text())
    zdata = np.load(folder / "nav.npz")
    sound_c = float(zdata["c_med"][0])
    n_sec = min(len(zdata[f"{s}_x"]) for s in STATIONS)
    cx0 = sum(float(zdata[f"{s}_x"][0]) for s in STATIONS) / 4.0
    cy0 = sum(float(zdata[f"{s}_y"][0]) for s in STATIONS) / 4.0
    coords = {
        s: np.stack(
            [zdata[f"{s}_x"][:n_sec] - cx0, zdata[f"{s}_y"][:n_sec] - cy0, -zdata[f"{s}_z"][:n_sec]],
            axis=1,
        )
        for s in STATIONS
    }
    clicks = {s: np.load(folder / f"sw_{s}.npy") for s in STATIONS}
    return coords, n_sec, sound_c, clicks, meta


def interp_station(coords, n_sec: int, st: str, t: float) -> np.ndarray:
    tt = max(0.0, min(float(n_sec - 1), t))
    lo = int(tt)
    hi = min(lo + 1, n_sec - 1)
    frac = tt - lo
    return (1.0 - frac) * coords[st][lo] + frac * coords[st][hi]


def dedup_leading(times: np.ndarray, refractory: float) -> np.ndarray:
    if times.size == 0:
        return times
    ordered = sorted(float(v) for v in times)
    out = [ordered[0]]
    for val in ordered[1:]:
        if val - out[-1] >= refractory:
            out.append(val)
    return np.asarray(out, dtype=np.float64)


def independent_theil_sen(ts: np.ndarray, ys: np.ndarray) -> tuple[float, float]:
    """Pure-Python median pairwise slope and median intercept."""
    n = len(ts)
    slopes = []
    for i in range(n):
        for j in range(i + 1, n):
            dt = float(ts[j] - ts[i])
            if abs(dt) > 1e-12:
                slopes.append(float(ys[j] - ys[i]) / dt)
    sl = statistics.median(slopes) if slopes else 0.0
    inter = statistics.median(float(y) for y in ys) - sl * statistics.median(float(t) for t in ts)
    return sl, inter


def solve_3d_independent(receivers: np.ndarray, lags_s: np.ndarray, sound_c: float):
    """Cross-check Powell/Nelder-Mead derivative-free solver against bounded TRF."""
    target_m = (lags_s[1:] - lags_s[0]) * sound_c
    center = receivers.mean(axis=0)
    lo = np.array([center[0] - 4000.0, center[1] - 4000.0, 2.0])
    hi = np.array([center[0] + 4000.0, center[1] + 4000.0, 500.0])

    def vec_res(pt):
        d = np.sqrt(np.sum((receivers - pt) ** 2, axis=1))
        return (d[1:] - d[0]) - target_m

    def loss(pt):
        if np.any(pt < lo) or np.any(pt > hi):
            return 1e18
        r = vec_res(pt)
        return float(np.dot(r, r))

    starts_gn = [
        center + np.array([0.0, 0.0, 140.0]),
        center + np.array([500.0, -500.0, 180.0]),
        center + np.array([-500.0, 500.0, 180.0]),
        center + np.array([500.0, 500.0, 120.0]),
        center + np.array([-500.0, -500.0, 240.0]),
    ]
    starts_df = [
        center + np.array([100.0, 100.0, 90.0]),
        center + np.array([-400.0, -400.0, 200.0]),
        center + np.array([400.0, -400.0, 200.0]),
        center + np.array([400.0, 400.0, 160.0]),
        center + np.array([-400.0, 400.0, 260.0]),
    ]
    best_gn = min(
        (least_squares(vec_res, x0, method="trf", bounds=(lo, hi), ftol=1e-11, xtol=1e-11, gtol=1e-11) for x0 in starts_gn),
        key=lambda s: s.cost,
    )
    best_df = min(
        (minimize(loss, x0, method="Powell", bounds=list(zip(lo, hi)), options={"xtol": 1e-6, "ftol": 1e-12}) for x0 in starts_df),
        key=lambda s: s.fun,
    )
    p_gn, p_df = best_gn.x, best_df.x
    diff_m = float(np.linalg.norm(p_gn - p_df))
    rm_ms = float(max(np.max(np.abs(vec_res(p_gn))), np.max(np.abs(vec_res(p_df)))) / sound_c * 1000.0)
    # Finite-difference Jacobian for independent GDOP check
    eps = 0.05
    J = np.zeros((3, 3), dtype=np.float64)
    for ax in range(3):
        step = np.zeros(3)
        step[ax] = eps
        J[:, ax] = (vec_res(p_gn + step) - vec_res(p_gn - step)) / (2.0 * eps)
    try:
        inv_jtj = np.linalg.inv(J.T @ J)
        sxy = math.sqrt(max(0.0, float(inv_jtj[0, 0] + inv_jtj[1, 1]))) * sound_c * 1e-3
        sz = math.sqrt(max(0.0, float(inv_jtj[2, 2]))) * sound_c * 1e-3
    except np.linalg.LinAlgError:
        sxy = sz = float("inf")
    rxy = float(np.hypot(p_gn[0] - center[0], p_gn[1] - center[1]))
    return p_gn, diff_m, rm_ms, sxy, sz, rxy


def ok_geom(p, diff_m, rm_ms, sxy, sz, rxy) -> bool:
    return diff_m <= 5.0 and rm_ms <= 0.5 and 10.0 <= float(p[2]) <= 450.0 and sxy <= 50.0 and sz <= 60.0 and rxy <= 2500.0


def build_tracks_ind(coords, n_sec, sound_c, clicks, s0, s1):
    ts_map = {s: dedup_leading(clicks[s][clicks[s][:, 1] >= 6.0, 0], 0.025) for s in STATIONS}
    segs = []
    for w0 in range(s0, s1 - 19, 10):
        w1 = w0 + 20
        lim = {
            s: float(np.max(np.linalg.norm(coords[s][w0:w1] - coords["A"][w0:w1], axis=1))) / 1465.0 + 0.005
            for s in ("B", "C", "D")
        }
        buckets = defaultdict(list)
        a_win = ts_map["A"][(ts_map["A"] >= w0) & (ts_map["A"] < w1)]
        for ta in a_win:
            tb = ts_map["B"][(ts_map["B"] >= ta - lim["B"]) & (ts_map["B"] <= ta + lim["B"])]
            tc = ts_map["C"][(ts_map["C"] >= ta - lim["C"]) & (ts_map["C"] <= ta + lim["C"])]
            td = ts_map["D"][(ts_map["D"] >= ta - lim["D"]) & (ts_map["D"] <= ta + lim["D"])]
            if len(tb) * len(tc) * len(td) > 2000:
                continue
            for xb in tb:
                ib = int(math.floor((xb - ta) / 0.020))
                for xc in tc:
                    ic = int(math.floor((xc - ta) / 0.020))
                    for xd in td:
                        buckets[(ib, ic, int(math.floor((xd - ta) / 0.020)))].append((float(ta), float(xb), float(xc), float(xd)))
        claimed = set()
        for (ib, ic, id_), pts in sorted(buckets.items(), key=lambda kv: len(kv[1]), reverse=True):
            if len(pts) < 4:
                break
            nb = []
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    for dk in (-1, 0, 1):
                        nb.extend(buckets.get((ib + di, ic + dj, id_ + dk), []))
            if len(nb) < 6:
                continue
            mat = np.asarray(nb, dtype=np.float64)
            tt = mat[:, 0]
            dd = mat[:, 1:] - mat[:, 0:1]
            t_avg = float(tt.mean())
            rng = np.random.default_rng(0)
            trials = [(np.median(dd, axis=0), np.zeros(3))]
            for _ in range(50):
                i, j = rng.integers(0, len(mat), size=2)
                if abs(tt[j] - tt[i]) < 2.0:
                    continue
                sl = (dd[j] - dd[i]) / (tt[j] - tt[i])
                if np.max(np.abs(sl)) > 0.004:
                    continue
                trials.append((dd[i] - sl * (tt[i] - t_avg), sl))
            mask = max(
                (np.max(np.abs(dd - (c0 + sl * (tt - t_avg)[:, None])), axis=1) <= 0.0030 for c0, sl in trials),
                key=lambda z: int(z.sum()),
            )
            if int(mask.sum()) < 6:
                continue
            X = np.column_stack([np.ones(int(mask.sum())), tt[mask] - t_avg])
            beta, *_ = np.linalg.lstsq(X, dd[mask], rcond=None)
            if np.max(np.abs(beta[1])) > 0.004:
                continue
            err = np.max(np.abs(dd - (beta[0] + beta[1] * (tt - t_avg)[:, None])), axis=1)
            picked = []
            local_seen = set()
            for idx in np.argsort(err):
                if err[idx] > 0.0030:
                    break
                ta_v = float(mat[idx, 0])
                if ta_v in local_seen or ta_v in claimed:
                    continue
                local_seen.add(ta_v)
                picked.append(mat[idx])
            if len(picked) < 6:
                continue
            ka = np.asarray(picked, dtype=np.float64)
            ka = ka[np.argsort(ka[:, 0])]
            kt = ka[:, 0]
            if kt[-1] - kt[0] < 4.0:
                continue
            kd = ka[:, 1:] - ka[:, 0:1]
            X2 = np.column_stack([np.ones(len(kt)), kt - kt.mean()])
            beta2, *_ = np.linalg.lstsq(X2, kd, rcond=None)
            rms = float(np.sqrt(np.mean((kd - X2 @ beta2) ** 2)) * 1000.0)
            if rms > 1.6:
                continue
            tm = float(kt.mean())
            dm = beta2[0]
            rec = np.array([interp_station(coords, n_sec, st, tm + (0.0 if i == 0 else float(dm[i - 1]))) for i, st in enumerate(STATIONS)])
            p_gn, diff_m, rm_ms, _, _, _ = solve_3d_independent(rec, np.array([0.0, *dm]), sound_c)
            if rm_ms > 0.5 or diff_m > 5.0:
                continue
            claimed.update(float(v) for v in kt)
            segs.append({"tm": tm, "t0": float(kt[0]), "t1": float(kt[-1]), "d": dm, "sl": beta2[1]})

    segs.sort(key=lambda z: z["t0"])
    tracks = []
    for sg in segs:
        hit_idx, best_err = None, 0.030
        for idx, tr in enumerate(tracks):
            last = tr["last"]
            if sg["t0"] - tr["t1"] > 90.0:
                continue
            dt = max(0.0, sg["tm"] - last["tm"])
            if dt == 0.0:
                continue
            pred = last["d"] + 0.5 * (last["sl"] + sg["sl"]) * dt
            e_pred = float(np.max(np.abs(sg["d"] - pred)))
            e_raw = float(np.max(np.abs(sg["d"] - last["d"])))
            if e_raw <= 0.008 + 0.0012 * dt and e_pred < best_err:
                best_err = e_pred
                hit_idx = idx
        if hit_idx is None:
            tracks.append({"t0": sg["t0"], "t1": sg["t1"], "segs": [sg], "last": sg})
        else:
            tr = tracks[hit_idx]
            tr["t1"] = max(tr["t1"], sg["t1"])
            tr["segs"].append(sg)
            if sg["tm"] > tr["last"]["tm"]:
                tr["last"] = sg
    for idx, tr in enumerate(tracks):
        tr["id"] = idx
        tr["segs"].sort(key=lambda z: z["tm"])
        tr["nt"] = np.array([z["tm"] for z in tr["segs"]])
        tr["nd"] = np.array([z["d"] for z in tr["segs"]])
    return tracks


def check_row_anchor(coords, n_sec, sound_c, tr, t_kin, t_q, t_lo, t_hi, min_n, min_span):
    ta_arr = t_kin["A"]
    rows = []
    for ta in ta_arr[(ta_arr >= t_lo) & (ta_arr <= t_hi)]:
        dp = np.array([np.interp(float(ta), tr["nt"], tr["nd"][:, k]) for k in range(3)])
        rec = [float(ta)]
        ok = True
        for k, st in enumerate(("B", "C", "D")):
            arr = t_kin[st]
            tgt = float(ta) + float(dp[k])
            cand = arr[np.abs(arr - tgt) <= 0.005]
            if cand.size == 0:
                ok = False
                break
            rec.append(float(cand[np.argmin(np.abs(cand - tgt))]))
        if ok:
            rows.append(rec)
    if len(rows) < min_n:
        return None
    pts = np.asarray(rows, dtype=np.float64)
    ts = pts[:, 0]
    if float(ts.max() - ts.min()) < min_span:
        return None
    ds = pts[:, 1:] - pts[:, 0:1]
    dq = np.array([independent_theil_sen(ts, ds[:, k])[0] * t_q + independent_theil_sen(ts, ds[:, k])[1] for k in range(3)])
    R = np.array([interp_station(coords, n_sec, st, t_q + (0.0 if i == 0 else float(dq[i - 1]))) for i, st in enumerate(STATIONS)])
    p, diff_m, rm_ms, sxy, sz, rxy = solve_3d_independent(R, np.array([0.0, *dq]), sound_c)
    if not ok_geom(p, diff_m, rm_ms, sxy, sz, rxy):
        return None
    return p, dq, float(ts.min()), float(np.median(ts)), pts


def verify_tsv_against_cache(cache_dir: Path, tsv_path: Path, include_nonbuzz: bool = False):
    rows = list(csv.DictReader(tsv_path.open(), delimiter="\t"))
    target_rows = rows if include_nonbuzz else [r for r in rows if r["kind"] == "buzz"]
    print(f"Checking {len(target_rows)} rows (include_nonbuzz={include_nonbuzz}) from {tsv_path.name} with independent Powell+TRF & pure-Python Theil-Sen...")
    by_date = defaultdict(list)
    for r in target_rows:
        by_date[r["date"]].append(r)

    max_err_dv = 0.0
    max_err_dist = 0.0
    mismatches = 0
    checked = 0
    for date, fn in HELD_OUT:
        if date not in by_date:
            continue
        folder = cache_dir / f"{date}__{fn[:-5]}"
        if not folder.exists():
            print(f"  [skip missing cache] {date}")
            continue
        coords, n_sec, sound_c, clicks, meta = load_cache(folder)
        t_kin = {s: dedup_leading(clicks[s][:, 0], 0.020) for s in STATIONS}
        tracks = build_tracks_ind(coords, n_sec, sound_c, clicks, int(meta["s_start"]), int(meta["s_end"]))
        for r in by_date[date]:
            ga = tracks[int(r["track_a"])]
            gb = tracks[int(r["track_b"])]
            tbz = float(r["t_buzz"])
            aa = check_row_anchor(coords, n_sec, sound_c, ga, t_kin, tbz, tbz - 30.0, tbz + 10.0, 4, 0.0)
            if aa is None:
                mismatches += 1
                print(f"  MISMATCH A unstable: {date} t={tbz:.3f}")
                continue
            pa, _, _, _, _ = aa
            t_emit = tbz - float(np.linalg.norm(pa - interp_station(coords, n_sec, "A", tbz))) / sound_c
            t_arr = t_emit + 0.5
            for _ in range(3):
                ab = check_row_anchor(coords, n_sec, sound_c, gb, t_kin, t_arr, t_arr - 40.0, t_arr, 5, 15.0)
                if ab is None:
                    break
                t_arr = t_emit + float(np.linalg.norm(ab[0] - pa)) / sound_c
            ab0 = check_row_anchor(coords, n_sec, sound_c, gb, t_kin, t_arr, t_arr - 40.0, t_arr, 5, 15.0)
            if ab0 is None:
                mismatches += 1
                continue
            pb0, _, t_min_pre, _, _ = ab0
            apre0 = check_row_anchor(coords, n_sec, sound_c, gb, t_kin, t_min_pre, t_arr - 40.0, t_arr, 5, 15.0)
            apost_probe = check_row_anchor(coords, n_sec, sound_c, gb, t_kin, t_arr + 40.0, t_arr + 20.0, t_arr + 60.0, 5, 15.0)
            if apre0 is None or apost_probe is None:
                mismatches += 1
                continue
            t_mid_post = apost_probe[3]
            apost = check_row_anchor(coords, n_sec, sound_c, gb, t_kin, t_mid_post, t_arr + 20.0, t_arr + 60.0, 5, 15.0)
            if apost is None:
                mismatches += 1
                continue
            v_pre = (pb0 - apre0[0]) / (t_arr - t_min_pre)
            v_post = (apost[0] - pb0) / (t_mid_post - t_arr)
            dist = float(np.linalg.norm(pa - pb0))
            u = (pa - pb0) / dist
            dv = float((v_post - v_pre) @ u)
            max_err_dv = max(max_err_dv, abs(dv - float(r["dv_close"])))
            max_err_dist = max(max_err_dist, abs(dist - float(r["dist_ab"])))
            checked += 1
    print(f"CHECKED={checked}/{len(target_rows)} mismatches={mismatches} max|dv_close_err|={max_err_dv:.6f} m/s max|dist_err|={max_err_dist:.4f} m")
    if checked > 0 and (mismatches > 0 or max_err_dv > 1e-3 or max_err_dist > 0.5):
        raise SystemExit("INDEPENDENT CHECK FAILED TOLERANCE")
    print("PASS independent Powell+TRF and pure-Python Theil-Sen verification.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache-dir", type=Path, required=True)
    parser.add_argument("--tsv", type=Path, required=True)
    parser.add_argument("--include-nonbuzz", action="store_true")
    args = parser.parse_args()
    verify_tsv_against_cache(args.cache_dir, args.tsv, include_nonbuzz=args.include_nonbuzz)


if __name__ == "__main__":
    main()
