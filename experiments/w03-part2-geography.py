#!/usr/bin/env python3
"""W03/T02 deep dive part 2 (development-row exploration, S01 public table).

PLAN written before this run (part-1 funnel counts were already seen; every
extension below is labeled EXPLORATORY in the output; frozen rules -
is_regular/is_split5/opportunity definition/margin rule/AUC & rotation rule -
are the part-1 rules, unchanged).

1. F2 independence baseline for the "joint close 29/324 vs far 21/583" bucket
   difference (the repo's own named W03 rival: shared bout transition where
   calls are denser): expected joint counts if the two new calls are
   split-five independently with the F2 role-marginal rates; Fisher one-sided
   close>far on the 2x2 (close/far x joint/not), no multiplicity guard.
2. Margin autopsy (frozen rule: margin = lag - ICI1 of the earlier start;
   negative = later voice began before click-two of the earlier could arrive
   on a direct path, W03's own discriminator, its events -115.5/-77.0/-48.7
   ms): F2 close pairs - negative share, share <= -50 ms, and the close/far
   sign tables. Strict funnel numbers are floors (n=10).
3. T02 on a usable sample: over F2 opportunities outcome = later new call
   split-five; cue A = earlier new call split-five (known before the later
   start under the frozen rule); cue B = the named rival (previous calls of
   the two roles ended within 1.0 s); AUC each, plus the within-REC rotation
   null for cue A (2000x). Part-1 frozen reading (A>B with p<0.05 = cue
   signal; B>=A = bout-density reading) applied exploratory.
4. Population base rates: split-five / regular-opening share of all 3840
   codas, split-five share among nClicks=5, two-voice REC counts.

Same S01 development rows as W01 (read: `Whale` REC-local annotator labels,
no IPI voice check). Not a held test, not a transfer, no post-outcome
threshold. Stdlib only, deterministic seed.
"""
import csv, math, random

CSV = "/private/var/folders/n6/_05m2dl943qgt_yt01lb8h_w0000gn/T/opencode/whales-inputs/S01/sperm-whale-dialogues.csv"
SEED, NPERM = 20261222, 2000
sys = __import__("sys")

def f(row, k):
    try: return float(row.get("ICI%d" % k, "") or 0)
    except Exception: return 0.0
def ic(row, n=6): return [f(row, i) for i in range(1, n + 1)]
def ncl(row):
    try: return int(float(row["nClicks"]))
    except Exception: return 0
def span5(row): return sum(ic(row)[:4])
def to(row): return float(row["TsTo"])
def end(row): return to(row) + float(row["Duration"])

def is_regular(r):
    if ncl(r) < 5: return False
    sp = span5(r)
    if not (0.360 <= sp <= 0.600): return False
    g = ic(r); g4 = g[:4]
    if min(g4) <= 0: return False
    return max(g4) <= 1.5 * min(g4)

def is_split5(r):
    if ncl(r) != 5: return False
    g = ic(r)
    if len(g) < 4: return False
    if not (0.200 <= g[0] <= 0.320): return False
    if not (0.200 <= g[1] <= 0.320): return False
    if not (0.100 <= g[2] <= 0.200): return False
    if not (0.100 <= g[3] <= 0.200): return False
    return (g[0] + g[1]) >= 1.4 * (g[2] + g[3])

rows = list(csv.DictReader(open(CSV, newline="")))
recs = {}
for r in rows: recs.setdefault(r["REC"], []).append(r)
for k in recs: recs[k].sort(key=to)

def funnel(strict_prev, strict_new):
    opps = []
    for rec in recs.values():
        labs = {}
        for r in rec: labs.setdefault(r["Whale"], []).append(r)
        tl = sorted(rec, key=to)
        for i in range(len(tl) - 1):
            a, b = tl[i], tl[i + 1]
            if a["Whale"] == b["Whale"]: continue
            if abs(to(a) - to(b)) > 1.5 or ncl(a) < 2 or ncl(b) < 2: continue
            if strict_new and not (is_regular(a) and is_regular(b)): continue
            pa = max([x for x in labs[a["Whale"]] if end(x) <= min(to(a), to(b))], key=to, default=None)
            pb = max([x for x in labs[b["Whale"]] if end(x) <= min(to(a), to(b))], key=to, default=None)
            if pa is None or pb is None: continue
            if to(a) - to(pa) > 16.0 or to(b) - to(pb) > 16.0: continue
            if strict_prev and not (is_regular(pa) and is_regular(pb)): continue
            opps.append((a, b))
    return opps

def buckets(opps):
    close, far = [], []
    for a, b in opps:
        joint = is_split5(a) and is_split5(b)
        (close if abs(to(a) - to(b)) <= 0.250 else far).append((a, b, joint))
    return close, far

def split5_rates(opps):
    a_s = sum(1 for a, b in opps if is_split5(a))
    b_s = sum(1 for a, b in opps if is_split5(b))
    n = len(opps)
    return a_s / max(1, n), b_s / max(1, n)

def fisher(c_j, c_nj, f_j, f_nj):
    def lc(nn, kk):
        if kk < 0 or kk > nn: return -1e300
        return math.lgamma(nn + 1) - math.lgamma(kk + 1) - math.lgamma(nn - kk + 1)
    n_c, n_f = c_j + c_nj, f_j + f_nj
    K = c_j + f_j
    N = n_c + n_f
    ps = [math.exp(lc(n_c, k) + lc(n_f, K - k) - lc(N, K)) for k in range(max(0, K - n_f), min(K, n_c) + 1)]
    po = sum(ps) or 1e-300
    obs_keys = range(c_j, min(K, n_c) + 1)
    k0 = max(0, K - n_f)
    tail = sum(ps[k - k0] for k in obs_keys)
    return tail / po

def auc_cue(rows, ci):
    ranked = sorted([(r[ci], r[2]) for r in rows], key=lambda t: t[0])
    n1 = sum(1 for _, y in ranked if y == 1)
    n0 = len(ranked) - n1
    if not n1 or not n0: return 0.0
    s = sum(i + 1 for i, (_, y) in enumerate(ranked) if y == 1)
    return (s - n1 * (n1 + 1) / 2) / (n1 * n0)

def rot_cue(cue_idx, rows_by_rec, obs, nperm=NPERM):
    rng = random.Random(SEED + 7)
    hs = 0
    for _ in range(nperm):
        flat = []
        for rs in rows_by_rec.values():
            cs = [r[cue_idx] for r in rs]
            rng.shuffle(cs)
            flat.extend((cs[i], rs[i][2]) for i in range(len(rs)))
        auc = auc_cue_flat(flat)
        if abs(auc) >= abs(obs): hs += 1
    return hs / nperm

def auc_cue_flat(pairs):
    ranked = sorted(pairs, key=lambda t: t[0])
    n1 = sum(1 for _, y in ranked if y == 1)
    n0 = len(ranked) - n1
    if not n1 or not n0: return 0.0
    s = sum(i + 1 for i, (_, y) in enumerate(ranked) if y == 1)
    return (s - n1 * (n1 + 1) / 2) / (n1 * n0)

def margin(a, b):
    if to(a) <= to(b):
        e, l = a, b
    else:
        e, l = b, a
    return abs(to(a) - to(b)) - ic(e)[0]

f0, f1, f2 = funnel(True, True), funnel(False, True), funnel(False, False)
c2, f2b = buckets(f2)
o_jc = sum(1 for a, b, j in c2 if j)
o_jf = sum(1 for a, b, j in f2b if j)
ra, rb = split5_rates(f2)
n_c, n_f = len(c2), len(f2b)
ea = n_c * ra * rb
ef = n_f * ra * rb
print("== part-2: F2 geography, margins, base rates, T02 on n=%d (EXPLORATORY) ==" % (n_c + n_f))
print("F2: n=%d close=%d far=%d obs_joint_close=%d/%d(%.3f) obs_joint_far=%d/%d(%.3f)" % (
    len(f2), n_c, n_f, o_jc, n_c, o_jc / max(1, n_c), o_jf, n_f, o_jf / max(1, n_f)))
print("F2_independence: rate_a_split5=%.3f rate_b_split5=%.3f E_joint_close=%.2f E_joint_far=%.2f (obs %d / %d)" % (
    ra, rb, ea, ef, o_jc, o_jf))
print("F2_2x2_fisher_close_gt_far=%.4f (exploratory, no multiplicity guard)" % fisher(o_jc, n_c - o_jc, o_jf, n_f - o_jf))
neg = sum(1 for a, b, _ in c2 if margin(a, b) < 0)
neg50 = sum(1 for a, b, _ in c2 if margin(a, b) <= -0.050)
negf = sum(1 for a, b, _ in f2b if margin(a, b) < 0)
print("F2_margins: close_pairs=%d negative=%.3f(%d/%d) le_minus50ms=%.3f(%d/%d) | far_pairs=%d negative=%.3f(%d/%d)" % (
    n_c, neg / max(1, n_c), neg, n_c, neg50 / max(1, n_c), neg50, n_c,
    n_f, negf / max(1, n_f), negf, n_f))
print("F0_strict: n=%d joint_close=%d joint_far=%d (floor; strict funnel from part 1)" % (len(f0), sum(1 for a, b, j in buckets(f0)[0] if j), sum(1 for a, b, j in buckets(f0)[1] if j)))

print("== population base rates ==")
tot = len(rows)
sp_tot = sum(1 for r in rows if is_split5(r))
reg_tot = sum(1 for r in rows if is_regular(r))
print("codas=%d split5=%d(%.4f) regular_opening=%d(%.4f)" % (tot, sp_tot, sp_tot / tot, reg_tot, reg_tot / tot))
n5 = sum(1 for r in rows if ncl(r) == 5)
sp5_n5 = sum(1 for r in rows if ncl(r) == 5 and is_split5(r))
print("nClicks=5: %d/%d (%.3f) of which split5 %.4f" % (n5, tot, n5 / tot, sp5_n5 / max(1, n5)))
rec2 = sum(1 for rec in recs.values() if len({r["Whale"] for r in rec}) >= 2 and all(len([x for x in rec if x["Whale"] == w]) >= 2 for w in {r["Whale"] for r in rec} if True) and sum(1 for w in {r["Whale"] for r in rec}) >= 2)
print("RECs_two_labels_each_ge2_codas=%d" % rec2)

print("== T02 on F2 (EXPLORATORY: frozen rules; part-1 funnel seen first) ==")
cue_rows = []
for a, b in f2:
    pa = max([x for x in recs[a["REC"]] if x["Whale"] == a["Whale"] and end(x) <= min(to(a), to(b))], key=to, default=None)
    pb = max([x for x in recs[a["REC"]] if x["Whale"] == b["Whale"] and end(x) <= min(to(a), to(b))], key=to, default=None)
    prox = (pa is not None and pb is not None and abs(end(pa) - end(pb)) <= 1.0)
    cue_rows.append((1 if is_split5(a) else 0, 1 if prox else 0, 1 if is_split5(b) else 0))
print("cue_rows=%d" % len(cue_rows))
auc_a = auc_cue(cue_rows, 0)
auc_b = auc_cue(cue_rows, 1)
by_rec = {}
for (a, b), row in zip(f2, cue_rows):
    by_rec.setdefault(a["REC"], []).append(row)
pa = rot_cue(0, by_rec, auc_a)
pb = rot_cue(1, by_rec, auc_b)
print("n=%d cueA_earlier_split5 AUC=%.3f p_rot=%.3f | cueB_prev_ends_1s AUC=%.3f p_rot=%.3f | reading=%s" % (
    len(f2), auc_a, pa, auc_b, pb,
    "cueA_signal" if auc_a > auc_b and pa < 0.05 else ("cueB_rival_ge_A_bout_density" if auc_b >= auc_a else "no_clear_order")))
print("EXPLORATORY_LABEL: part-2 cells (independence baseline, F2 margins, T02 on F2) computed after the part-1 funnel was seen; the opportunity/margin/AUC/rotation rules themselves are the frozen part-1 rules; not a held test, not a transfer; `Whale` = REC-local annotator label, no IPI voice check; same S01 development rows W01 was chosen on; no threshold chosen after outcomes.")
