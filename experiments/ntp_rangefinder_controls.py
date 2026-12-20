"""Two-tag NTP acoustic rangefinder (2d/c), independent barometer validation,
receiver-position bias audit, S01/S06 clock & sampling-rate integrity checks,
Boyle's law depth/pressure control, and buoyancy glide-vs-stroke natural experiment.

Implements experiments/ntp-rangefinder-boyle-plan.md.
"""
import argparse
import csv
import datetime
import hashlib
import json
import math
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean, median

import numpy as np
from scipy.io import loadmat
from scipy.signal import butter, hilbert, sosfiltfilt
from scipy.stats import pearsonr, spearmanr, wilcoxon

SHANE_SHA256 = "88f7651e170b5d067a11f1508b5aa2054669d64722a937ded53b099998f5918d"
S01_SHA256 = "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
C_SOUND = 1525.0  # m/s in Caribbean seawater off Dominica (~1510-1535 m/s over 0-275 m)

PAIRED_TAGS = [
    ("2014-04-29", "sw119a", "sw119b", -1870.161),
    ("2015-03-19", "sw078a", "sw078c", -2466.838),
    ("2015-03-31", "sw090a", "sw090b", -1449.714),
    ("2015-04-01", "sw091a", "sw091b", -2000.201),
    ("2016-05-12", "sw133a", "sw133b",  -109.238),
]


def verify_sha256(path: Path, expected: str, label: str):
    got = hashlib.sha256(path.read_bytes()).hexdigest()
    if got != expected:
        raise ValueError(f"SHA-256 mismatch for {label} ({path.name}): got {got}, expected {expected}")


def load_shane_xlsx(path: Path):
    verify_sha256(path, SHANE_SHA256, "Shane_Annotations.xlsx")
    with zipfile.ZipFile(path) as z:
        ns = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
        ss = [
            "".join(t.text or "" for t in si.findall(".//s:t", ns))
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("s:si", ns)
        ]
        raw = []
        for row in ET.fromstring(z.read("xl/worksheets/sheet1.xml")).findall(
            ".//s:sheetData/s:row", ns
        ):
            vals = {}
            for c in row.findall("s:c", ns):
                ref = "".join(ch for ch in c.attrib["r"] if ch.isalpha())
                t = c.attrib.get("t")
                v = c.find("s:v", ns)
                if v is not None:
                    vals[ref] = ss[int(v.text)] if t == "s" else v.text
            raw.append(vals)
    hdr = raw[0]
    codas = []
    for row_idx, r in enumerate(raw[1:], start=2):
        d = {hdr[k]: v for k, v in r.items() if k in hdr}
        tag = d.get("Tag", ""); bt = d.get("Bout", ""); wh = d.get("Whale", "")
        ts = d.get("TsTo", ""); dur = d.get("Duration", ""); nc_s = d.get("nClicks", "")
        dv = d.get("Date", "")
        if not (tag and bt and wh and ts and dur and nc_s and dv):
            continue
        if "-" in dv:
            dd, mm, yy = dv.split("-")
            dt = f"{yy}-{mm}-{dd}"
        else:
            dt = (datetime.date(1899, 12, 30) + datetime.timedelta(days=int(float(dv)))).isoformat()
        nc = int(float(nc_s))
        icis = []
        for k in range(1, max(1, nc)):
            v = d.get(f"ICI{k}", "")
            if v:
                fv = float(v)
                if fv > 0:
                    icis.append(fv)
        ipis_ms = []
        for k in range(1, nc + 1):
            v = d.get(f"IPI{k}", "")
            if v:
                fv = float(v)
                if fv > 0:
                    ipis_ms.append(fv * 1000.0 if fv < 0.1 else fv)
        codas.append({
            "row_idx": row_idx, "date": dt, "tag": tag, "bout": bt,
            "name": d.get("Name", ""), "whale": wh, "t0": float(ts),
            "dur": max(float(dur), 0.01), "nClicks": nc,
            "icis": icis, "ipis_ms": ipis_ms,
            "med_ipi": median(ipis_ms) if ipis_ms else None,
        })
    return codas


def extract_chorus_runs(codas):
    grouped = defaultdict(list)
    for c in codas:
        grouped[(c["date"], c["tag"], c["bout"])].append(c)
    runs = []
    for (dt, tag, bt), lst in sorted(grouped.items()):
        lst.sort(key=lambda x: (x["t0"], x["row_idx"]))
        w1 = [x for x in lst if x["whale"] == "1"]
        wo = [x for x in lst if x["whale"] != "1"]
        if len(w1) < 2 or len(wo) < 2:
            continue
        cands = sorted(
            (abs(c1["t0"] - co["t0"]), i, j)
            for i, c1 in enumerate(w1) for j, co in enumerate(wo)
            if abs(c1["t0"] - co["t0"]) <= 1.0
        )
        u1, uo, pairs = set(), set(), []
        for _, i, j in cands:
            if i not in u1 and j not in uo:
                u1.add(i); uo.add(j)
                pairs.append({
                    "c_w1": w1[i], "c_wo": wo[j],
                    "t_w1": w1[i]["t0"], "t_wo": wo[j]["t0"],
                    "t_mid": 0.5 * (w1[i]["t0"] + wo[j]["t0"]),
                    "e": w1[i]["t0"] - wo[j]["t0"],
                })
        pairs.sort(key=lambda x: x["t_mid"])
        if not pairs:
            continue
        cur = [pairs[0]]
        for p in pairs[1:]:
            d1 = p["t_w1"] - cur[-1]["t_w1"]
            do = p["t_wo"] - cur[-1]["t_wo"]
            if 1.5 <= d1 <= 8.0 and 1.5 <= do <= 8.0:
                cur.append(p)
            else:
                if len(cur) >= 3:
                    runs.append({"date": dt, "tag": tag, "bout": bt, "name": w1[0]["name"], "beats": cur})
                cur = [p]
        if len(cur) >= 3:
            runs.append({"date": dt, "tag": tag, "bout": bt, "name": w1[0]["name"], "beats": cur})
    return runs


def load_s06_kinematics(s06_dir: Path):
    """Load all S06 .mat files, reporting original sampling rates and resampling 12.5 Hz -> 10.0 Hz."""
    tag_to_mat = {"sw" + fp.name[5:9]: fp for fp in sorted(s06_dir.glob("*.mat"))}
    orig_fs = {}
    kin = {}
    for t, fp in sorted(tag_to_mat.items()):
        m = loadmat(fp, squeeze_me=True, variable_names=["p", "pitch", "fs"])
        fs0 = float(m["fs"])
        orig_fs[fp.name] = fs0
        p = np.asarray(m["p"], dtype=np.float64)
        pitch = np.asarray(m["pitch"], dtype=np.float64)
        fs = fs0
        if abs(fs - 10.0) > 1e-3:
            dur = len(p) / fs
            t_old = np.arange(len(p)) / fs
            t_new = np.arange(0.0, dur, 0.1)
            p = np.interp(t_new, t_old, p)
            pitch = np.interp(t_new, t_old, pitch)
            fs = 10.0
        for arr in (p, pitch):
            if not np.isfinite(arr).all():
                g = np.isfinite(arr); idx = np.arange(len(arr))
                arr[~g] = np.interp(idx[~g], idx[g], arr[g])
        dpdt = np.gradient(p, 1.0 / fs)
        sos_fl = butter(4, [0.10, 0.45], btype="bandpass", fs=fs, output="sos")
        pitch_bp = sosfiltfilt(sos_fl, pitch)
        pitch_amp_deg = np.degrees(np.abs(hilbert(pitch_bp)))
        kin[t] = {
            "file": fp.name, "orig_fs": fs0, "fs": fs, "dur": len(p) / fs,
            "p": p, "dpdt": dpdt, "pitch_amp_deg": pitch_amp_deg,
        }
    return kin, orig_fs


def audit_sw133a_s01_shift(s01_path: Path, shane_codas, kin):
    """Compare sw133a timestamps in S01 against Shane_Annotations.xlsx and physical S06 depth."""
    verify_sha256(s01_path, S01_SHA256, "sperm-whale-dialogues.csv")
    s01_133a = []
    with open(s01_path, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            if row.get("REC", "").strip().startswith("sw133a"):
                nc = int(float(row["nClicks"]))
                icis = [float(row[f"ICI{k}"]) for k in range(1, nc) if row.get(f"ICI{k}", "").strip() and float(row[f"ICI{k}"]) > 0]
                s01_133a.append({"t0": float(row["TsTo"]), "nClicks": nc, "icis": icis})
    sh_133a = [c for c in shane_codas if c["tag"] == "sw133a"]
    shifts = []
    used = set()
    for a in s01_133a:
        for j, b in enumerate(sh_133a):
            if j in used or a["nClicks"] != b["nClicks"] or len(a["icis"]) != len(b["icis"]):
                continue
            if all(abs(x - y) < 1e-3 for x, y in zip(a["icis"], b["icis"])):
                used.add(j)
                shifts.append(a["t0"] - b["t0"])
                break
    k133 = kin["sw133a"]
    diving_idx = np.where(k133["p"] > 20.0)[0]
    dive_end_s = float(diving_idx[-1] / k133["fs"]) if len(diving_idx) else 0.0
    tail_p = k133["p"][int(23800 * k133["fs"]):]
    s01_min, s01_max = min(x["t0"] for x in s01_133a), max(x["t0"] for x in s01_133a)
    sh_min, sh_max = min(x["t0"] for x in sh_133a), max(x["t0"] for x in sh_133a)
    past_last_dive = sum(1 for x in s01_133a if x["t0"] > dive_end_s)
    return {
        "n_s01": len(s01_133a), "n_shane": len(sh_133a), "n_exact_ici_match": len(shifts),
        "med_shift_s": round(median(shifts), 4) if shifts else None,
        "shift_min_s": round(min(shifts), 4) if shifts else None,
        "shift_max_s": round(max(shifts), 4) if shifts else None,
        "s01_range_s": [round(s01_min, 1), round(s01_max, 1)],
        "shane_range_s": [round(sh_min, 1), round(sh_max, 1)],
        "s06_dur_s": round(k133["dur"], 1),
        "s06_last_dive_20m_s": round(dive_end_s, 1),
        "s06_post_23800_med_p_m": round(float(np.median(tail_p)), 2),
        "s01_past_last_dive_count": past_last_dive,
        "s01_past_last_dive_max_s": round(s01_max - dive_end_s, 1),
    }


def match_shared_codas(codas_a, codas_b, coarse_off, max_dt_res=0.6, max_ici_err=0.035):
    cands = []
    for i, ca in enumerate(codas_a):
        if ca["nClicks"] < 3 or len(ca["icis"]) < 2:
            continue
        for j, cb in enumerate(codas_b):
            if cb["nClicks"] != ca["nClicks"] or len(cb["icis"]) != len(ca["icis"]):
                continue
            dt_res = (cb["t0"] - ca["t0"]) - coarse_off
            if abs(dt_res) > max_dt_res:
                continue
            ici_err = max(abs(x - y) for x, y in zip(ca["icis"], cb["icis"]))
            if ici_err <= max_ici_err:
                cands.append((ici_err + 0.05 * abs(dt_res), ici_err, i, j))
    cands.sort()
    ua, ub, matches = set(), set(), []
    for _, ici_err, i, j in cands:
        if i not in ua and j not in ub:
            ua.add(i); ub.add(j)
            ca, cb = codas_a[i], codas_b[j]
            if ca["whale"] == "1" and cb["whale"] != "1":
                emitter = "A"
            elif cb["whale"] == "1" and ca["whale"] != "1":
                emitter = "B"
            elif ca["whale"] == "1" and cb["whale"] == "1":
                emitter = "BOTH_1"
            else:
                emitter = "OTHER"
            matches.append({
                "ca": ca, "cb": cb, "tA": ca["t0"], "tB": cb["t0"],
                "diff": cb["t0"] - ca["t0"], "ici_err": ici_err, "emitter": emitter,
            })
    matches.sort(key=lambda x: x["tA"])
    return matches


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--shane", type=Path, required=True, help="Path to Shane_Annotations.xlsx")
    ap.add_argument("--s01", type=Path, required=True, help="Path to S01 sperm-whale-dialogues.csv")
    ap.add_argument("--s06", type=Path, required=True, help="Directory containing S06 prh10/prh13 .mat files")
    ap.add_argument("--export-json", type=Path, default=None)
    args = ap.parse_args()

    codas = load_shane_xlsx(args.shane)
    runs = extract_chorus_runs(codas)
    by_tag = defaultdict(list)
    for c in codas:
        by_tag[c["tag"]].append(c)
    kin, orig_fs = load_s06_kinematics(args.s06)

    # =========================================================================
    # 0. DATA-INTEGRITY AUDIT (S01 sw133a CLOCK SHIFT + S06 12.5 Hz TAGS)
    # =========================================================================
    sw133_audit = audit_sw133a_s01_shift(args.s01, codas, kin)
    non_10hz = {fn: fs for fn, fs in sorted(orig_fs.items()) if abs(fs - 10.0) > 1e-3}
    print("=== 0. DATA-INTEGRITY AUDIT (S01 CLOCK SHIFT & S06 SAMPLING RATES) ===")
    print(f"  sw133a exact ICI matches S01 vs Shane: {sw133_audit['n_exact_ici_match']}/{sw133_audit['n_s01']} | shift = {sw133_audit['med_shift_s']:+.4f} s (min {sw133_audit['shift_min_s']:+.4f}, max {sw133_audit['shift_max_s']:+.4f})")
    print(f"  sw133a S01 range: {sw133_audit['s01_range_s']} s | Shane range: {sw133_audit['shane_range_s']} s | S06 sensor dur: {sw133_audit['s06_dur_s']} s (last dive >20m: {sw133_audit['s06_last_dive_20m_s']} s)")
    print(f"  sw133a S01 rows past last dive (>20 m, 23709.3 s, post-23800s med depth={sw133_audit['s06_post_23800_med_p_m']} m): {sw133_audit['s01_past_last_dive_count']}/{sw133_audit['n_s01']} (up to +{sw133_audit['s01_past_last_dive_max_s']} s past last dive)")
    print(f"  S06 files loaded: {len(orig_fs)} | non-10 Hz files: {non_10hz}")

    # =========================================================================
    # 1A. RECEIVER-POSITION BIAS AUDIT ON PERSISTENT LEADER
    # =========================================================================
    all_e = []
    w1_leads, wo_leads, ties = 0, 0, 0
    run_w1_maj, run_wo_maj, run_tie = 0, 0, 0
    pers_w1, pers_wo, pers_tot = 0, 0, 0
    for r in runs:
        bs = r["beats"]
        c1 = sum(1 for b in bs if b["e"] < 0)
        co = sum(1 for b in bs if b["e"] > 0)
        if c1 > co: run_w1_maj += 1
        elif co > c1: run_wo_maj += 1
        else: run_tie += 1
        for k, b in enumerate(bs):
            all_e.append(b["e"])
            if b["e"] < 0: w1_leads += 1
            elif b["e"] > 0: wo_leads += 1
            else: ties += 1
            if k > 0 and bs[k - 1]["e"] != 0 and b["e"] != 0:
                pers_tot += 1
                if bs[k - 1]["e"] < 0 and b["e"] < 0: pers_w1 += 1
                elif bs[k - 1]["e"] > 0 and b["e"] > 0: pers_wo += 1
    print(f"\n=== 1A. RECEIVER-POSITION BIAS AUDIT ({len(all_e)} beats, {len(runs)} runs, {len({r['date'] for r in runs})} dates) ===")
    print(f"  Role 1 (tagged whale) leads: {w1_leads}/{len(all_e)} ({100*w1_leads/len(all_e):.1f}%) | Partner leads: {wo_leads}/{len(all_e)} ({100*wo_leads/len(all_e):.1f}%) | ties: {ties}")
    print(f"  Median (t_w1 - t_wo): {1000*median(all_e):+.1f} ms | Run majority: Role 1={run_w1_maj}, Partner={run_wo_maj}, Tie={run_tie}")
    print(f"  Beat-to-beat lead persistence: {pers_w1+pers_wo}/{pers_tot} ({100*(pers_w1+pers_wo)/pers_tot:.1f}%) = Role1 ({pers_w1}) + Partner ({pers_wo})")

    # =========================================================================
    # 1B. NTP 2-TAG RANGEFINDER (2d/c) + BAROMETER VALIDATION
    # =========================================================================
    print("\n=== 1B. NTP 2-TAG ACOUSTIC RANGEFINDER & BAROMETER VALIDATION ===")
    pair_out = {}
    all_4ts = []
    for dt, ta, tb, off in PAIRED_TAGS:
        matches = match_shared_codas(by_tag[ta], by_tag[tb], off)
        em_A = [m for m in matches if m["emitter"] == "A"]
        em_B = [m for m in matches if m["emitter"] == "B"]
        name_A = Counter(c["name"] for c in by_tag[ta] if c["whale"] == "1").most_common(1)[0][0]
        name_B = Counter(c["name"] for c in by_tag[tb] if c["whale"] == "1").most_common(1)[0][0]
        ipi_A = [m["ca"]["med_ipi"] for m in em_A if m["ca"]["med_ipi"] is not None]
        ipi_B = [m["cb"]["med_ipi"] for m in em_B if m["cb"]["med_ipi"] is not None]

        drift_ms_hr, global_d = None, None
        if len(em_A) >= 2 and len(em_B) >= 2:
            ab = em_A + em_B
            tv = np.array([m["tA"] for m in ab]); tref = np.mean(tv)
            yv = np.array([m["diff"] for m in ab])
            sv = np.array([1.0 if m["emitter"] == "A" else -1.0 for m in ab])
            beta, *_ = np.linalg.lstsq(np.column_stack([np.ones(len(ab)), tv - tref, sv]), yv, rcond=None)
            drift_ms_hr = float(beta[1] * 3600.0 * 1000.0)
            global_d = float(beta[2] * C_SOUND)

        # Single-beat 4-timestamp NTP (zero clock parameter required!)
        used_B = set()
        beats_4 = []
        for mA in em_A:
            best_j, best_gap = None, 1.01
            for j, mB in enumerate(em_B):
                if j in used_B: continue
                g = abs(mB["tA"] - mA["tA"])
                if g < best_gap:
                    best_gap = g; best_j = j
            if best_j is not None:
                used_B.add(best_j)
                mB = em_B[best_j]
                lag_A = mB["tA"] - mA["tA"]
                lag_B = mA["tB"] - mB["tB"]
                tau = 0.5 * (lag_A + lag_B)
                dist_m = tau * C_SOUND
                dt_emit = 0.5 * (lag_A - lag_B)
                ka, kb = kin[ta], kin[tb]
                pA = float(ka["p"][int(round(mA["tA"] * 10))])
                pB = float(kb["p"][int(round(mB["tB"] * 10))])
                rec = {
                    "pair": f"{ta}+{tb}", "bout": mA["ca"]["bout"], "tA": round(mA["tA"], 2),
                    "dist_m": dist_m, "tau_ms": 1000 * tau,
                    "dt_emit_ms": 1000 * dt_emit, "abs_dt_emit_ms": 1000 * abs(dt_emit),
                    "pA": pA, "pB": pB, "abs_dp": abs(pA - pB),
                    "causal_violation": bool(lag_A > 0 and lag_B > 0),
                }
                beats_4.append(rec); all_4ts.append(rec)

        lbl = f"{dt} {ta}+{tb} ({name_A}+{name_B})"
        r_bar, p_bar = (pearsonr([x["dist_m"] for x in beats_4], [x["abs_dp"] for x in beats_4])
                        if len(beats_4) >= 5 else (None, None))
        d_str = f"{global_d:.1f} m" if global_d is not None else "n/a"
        dr_str = f"{drift_ms_hr:+.1f} ms/hr" if drift_ms_hr is not None else "n/a"
        print(f"  {lbl}: shared={len(matches)} (A={len(em_A)}, B={len(em_B)}) | drift={dr_str} | global NTP d={d_str} | 4-ts beats={len(beats_4)} | causal viol={sum(x['causal_violation'] for x in beats_4)}/{len(beats_4)}")
        if r_bar is not None:
            print(f"    Post-hoc barometer validation (n={len(beats_4)}): NTP d vs |dDepth| r = {r_bar:+.4f} (p = {p_bar:.2e})")
        pair_out[lbl] = {
            "n_shared": len(matches), "nA": len(em_A), "nB": len(em_B),
            "ipi_A_med": round(median(ipi_A), 3) if ipi_A else None,
            "ipi_B_med": round(median(ipi_B), 3) if ipi_B else None,
            "drift_ms_hr": round(drift_ms_hr, 2) if drift_ms_hr is not None else None,
            "global_d_m": round(global_d, 1) if global_d is not None else None,
            "n_4ts": len(beats_4), "r_barometer": round(float(r_bar), 4) if r_bar is not None else None,
            "p_barometer": float(p_bar) if p_bar is not None else None,
        }

    r_bar_all, p_bar_all = pearsonr([x["dist_m"] for x in all_4ts], [x["abs_dp"] for x in all_4ts])
    print(f"  POOLED 4-ts beats (n={len(all_4ts)}): med d={median(x['dist_m'] for x in all_4ts):.1f} m (IQR {np.percentile([x['dist_m'] for x in all_4ts], 25):.1f}..{np.percentile([x['dist_m'] for x in all_4ts], 75):.1f} m) | causal violations: {sum(x['causal_violation'] for x in all_4ts)}/{len(all_4ts)}")
    print(f"  POOLED post-hoc barometer validation (n={len(all_4ts)}): NTP d vs |dDepth| r = {r_bar_all:+.4f} (p = {p_bar_all:.2e})")

    # =========================================================================
    # 1C. BOYLE'S LAW / DEPTH CONTROL + CROSS-TAG IPI DRIFT CONTROL
    # =========================================================================
    print("\n=== 1C. BOYLE'S LAW DEPTH/PRESSURE CONTROL & CROSS-TAG IPI DRIFT ===")
    iv_rows = []
    for r in runs:
        t = r["tag"]
        if t not in kin: continue
        k = kin[t]; bs = r["beats"]
        for m in range(len(bs) - 1):
            t1, t2 = bs[m]["t_w1"], bs[m + 1]["t_w1"]
            if not (10 <= t1 <= k["dur"] - 10 and 10 <= t2 <= k["dur"] - 10): continue
            mid_i = int(round(0.5 * (t1 + t2) * 10))
            p_m = float(k["p"][mid_i])
            v_m = float(np.mean(k["dpdt"][max(0, mid_i - 10):min(len(k["dpdt"]), mid_i + 11)]))
            atm = 1.0 + p_m / 10.0
            phase = "surface" if p_m < 15.0 else ("descent" if v_m > 0.3 else ("ascent" if v_m < -0.3 else "deep_level"))
            i1, i2 = int(round(t1 * 10)), int(round(t2 * 10))
            amp_deg = float(np.median(k["pitch_amp_deg"][i1:i2 + 1]))
            iv_rows.append({
                "date": r["date"], "tag": t, "bout": r["bout"], "year": int(r["date"][:4]),
                "dt1": t2 - t1, "dto": bs[m + 1]["t_wo"] - bs[m]["t_wo"],
                "abs_e_ms": abs(bs[m]["e"]) * 1000.0,
                "p": p_m, "log_atm": math.log(atm), "v": v_m, "phase": phase, "amp_deg": amp_deg,
            })

    dt1 = np.array([x["dt1"] for x in iv_rows])
    dto = np.array([x["dto"] for x in iv_rows])
    p_a = np.array([x["p"] for x in iv_rows])
    la = np.array([x["log_atm"] for x in iv_rows])
    va = np.array([x["v"] for x in iv_rows])
    ph = np.array([x["phase"] for x in iv_rows])
    X_b = np.column_stack([np.ones(len(iv_rows)), p_a, la, va, (ph == "descent"), (ph == "ascent"), (ph == "deep_level")])
    b1, *_ = np.linalg.lstsq(X_b, dt1, rcond=None)
    bo, *_ = np.linalg.lstsq(X_b, dto, rcond=None)
    res1 = dt1 - X_b @ b1; reso = dto - X_b @ bo
    r2_boyle = 1.0 - float(np.var(res1) / np.var(dt1))

    by_bt = defaultdict(list)
    for i, x in enumerate(iv_rows): by_bt[(x["date"], x["tag"], x["bout"])].append(i)
    wb1, wbo = [], []
    for idxs in by_bt.values():
        if len(idxs) >= 3:
            m1, mo = np.mean(res1[idxs]), np.mean(reso[idxs])
            for ii in idxs:
                wb1.append(res1[ii] - m1); wbo.append(reso[ii] - mo)

    r_raw = float(pearsonr(dt1, dto)[0])
    r_ols = float(pearsonr(res1, reso)[0])
    r_wb = float(pearsonr(wb1, wbo)[0])
    r_sh = float(pearsonr(res1[p_a < 30], reso[p_a < 30])[0])
    r_dp = float(pearsonr(res1[p_a >= 50], reso[p_a >= 50])[0])
    y16 = np.array([x["year"] == 2016 for x in iv_rows])
    r_1415 = float(pearsonr(res1[~y16], reso[~y16])[0])
    r_2016 = float(pearsonr(res1[y16], reso[y16])[0])
    print(f"  Intervals (n={len(iv_rows)}, 13 dates, 2..273 m): depth r={pearsonr(p_a, dt1)[0]:+.3f} (p={pearsonr(p_a, dt1)[1]:.3f}) | log(atm) r={pearsonr(la, dt1)[0]:+.3f} (p={pearsonr(la, dt1)[1]:.3f}) | Boyle+phase R^2={100*r2_boyle:.2f}%")
    print(f"  Tempo r: raw={r_raw:+.4f} -> after Boyle OLS={r_ols:+.4f} -> within-bout={r_wb:+.4f} (n={len(wb1)})")
    print(f"  Splits: shallow(<30m, n={int(np.sum(p_a<30))})={r_sh:+.4f}, deep(>=50m, n={int(np.sum(p_a>=50))})={r_dp:+.4f} | 2014-15 (n={int(np.sum(~y16))})={r_1415:+.4f}, 2016 (n={int(np.sum(y16))})={r_2016:+.4f}")

    # Cross-tag IPI drift control
    w1_drifts = [c["ipis_ms"][-1] - c["ipis_ms"][0] for c in codas if c["whale"] == "1" and len(c["ipis_ms"]) >= 3]
    xt_a, xt_b, xt_ma, xt_mb = [], [], [], []
    for dt, ta, tb, off in PAIRED_TAGS:
        for m in match_shared_codas(by_tag[ta], by_tag[tb], off):
            ia, ib = m["ca"]["ipis_ms"], m["cb"]["ipis_ms"]
            if len(ia) >= 3 and len(ib) >= 3:
                ma, mb = median(ia), median(ib)
                da, db = ia[-1] - ia[0], ib[-1] - ib[0]
                if 1.5 <= ma <= 8.0 and 1.5 <= mb <= 8.0 and abs(da) < 1.5 and abs(db) < 1.5:
                    xt_a.append(da); xt_b.append(db); xt_ma.append(ma); xt_mb.append(mb)
    r_xt_med, p_xt_med = pearsonr(xt_ma, xt_mb)
    r_xt_dr, p_xt_dr = pearsonr(xt_a, xt_b)
    print(f"  IPI within-coda drift: single-tag Role 1 (n={len(w1_drifts)}) med={median(w1_drifts):+.4f} ms (Wilcoxon p={wilcoxon(w1_drifts).pvalue:.3g}) | cross-tag check (n={len(xt_a)}): med IPI r={r_xt_med:+.3f} (p={p_xt_med:.2e}), drift r={r_xt_dr:+.4f} (p={p_xt_dr:.4f})")

    # =========================================================================
    # 1D. BUOYANCY GLIDE-VS-STROKE NATURAL EXPERIMENT
    # =========================================================================
    print("\n=== 1D. BUOYANCY GLIDE-VS-STROKE NATURAL EXPERIMENT ===")
    for label, cond in [
        ("Single glide (<1.4°)", lambda x: x["amp_deg"] < 1.4),
        ("Single stroke (>=1.4°)", lambda x: x["amp_deg"] >= 1.4),
        ("Single strict glide (<1.0°)", lambda x: x["amp_deg"] < 1.0),
    ]:
        sub = [x for x in iv_rows if cond(x)]
        print(f"  {label:28s} (n={len(sub):3d}, med depth={median(x['p'] for x in sub):5.1f}m): med |e|={median(x['abs_e_ms'] for x in sub):5.1f} ms | tempo r={pearsonr([x['dt1'] for x in sub], [x['dto'] for x in sub])[0]:+.4f}")

    paired_reg = defaultdict(list)
    mid_runs = []
    for dt, ta, tb, off in PAIRED_TAGS:
        ka, kb = kin[ta], kin[tb]
        for r in runs:
            if r["tag"] not in (ta, tb): continue
            bs = r["beats"]
            st_r = []
            for m, b in enumerate(bs):
                tA = b["t_w1"] if r["tag"] == ta else b["t_w1"] - off
                tB = tA + off
                if not (10 <= tA <= ka["dur"] - 10 and 10 <= tB <= kb["dur"] - 10): continue
                ia, ib = int(round(tA * 10)), int(round(tB * 10))
                sA = "S" if float(np.median(ka["pitch_amp_deg"][max(0, ia - 20):ia + 21])) >= 1.4 else "G"
                sB = "S" if float(np.median(kb["pitch_amp_deg"][max(0, ib - 20):ib + 21])) >= 1.4 else "G"
                reg = "both_stroke" if (sA == "S" and sB == "S") else ("both_glide" if (sA == "G" and sB == "G") else "mixed_SG")
                d1 = (bs[m + 1]["t_w1"] - b["t_w1"]) if m < len(bs) - 1 else None
                do = (bs[m + 1]["t_wo"] - b["t_wo"]) if m < len(bs) - 1 else None
                paired_reg[reg].append((abs(b["e"]) * 1000.0, d1, do))
                st_r.append((sA, sB, abs(b["e"]) * 1000.0))
            if len(st_r) >= 4 and any(x[0] == "S" and x[1] == "S" for x in st_r) and any(x[0] != x[1] for x in st_r):
                mid_runs.append((mean(x[2] for x in st_r if x[0] == "S" and x[1] == "S"),
                                 mean(x[2] for x in st_r if x[0] != x[1])))
    for reg in ("both_stroke", "mixed_SG", "both_glide"):
        lst = paired_reg[reg]
        ivs = [(x[1], x[2]) for x in lst if x[1] is not None and x[2] is not None]
        if lst:
            r_v = pearsonr([x[0] for x in ivs], [x[1] for x in ivs])[0] if len(ivs) > 4 else float("nan")
            print(f"  Paired {reg:12s} (n={len(lst):2d} beats, {len(ivs):2d} ivs): med |e|={median(x[0] for x in lst):5.1f} ms | tempo r={r_v:+.4f}")
        else:
            print(f"  Paired {reg:12s} (n= 0 beats)")
    print(f"  Mid-run switches both-stroke <-> one-gliding (n={len(mid_runs)} runs): mean |e| {mean(x[0] for x in mid_runs):.1f} ms -> {mean(x[1] for x in mid_runs):.1f} ms")

    if args.export_json:
        args.export_json.write_text(json.dumps({
            "sw133a_audit": sw133_audit, "non_10hz": non_10hz,
            "pairs": pair_out, "pooled_r_barometer": round(float(r_bar_all), 4), "pooled_p_barometer": float(p_bar_all),
            "boyle": {"n": len(iv_rows), "r2_pct": round(100 * r2_boyle, 2), "r_raw": round(r_raw, 4),
                      "r_ols": round(r_ols, 4), "r_within_bout": round(r_wb, 4),
                      "r_shallow": round(r_sh, 4), "r_deep": round(r_dp, 4),
                      "r_2014_2015": round(r_1415, 4), "r_2016": round(r_2016, 4)},
        }, indent=2))


if __name__ == "__main__":
    main()
