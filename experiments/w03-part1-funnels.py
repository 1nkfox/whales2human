#!/usr/bin/env python3
"""Deep single-topic pass: T02/W03 joint rhythm switch on the PUBLIC S01 table.

FROZEN PLAN (fixed before any number here was computed; nothing below is read
before the run but the counts in this docstring).

Recon already seen (structure, not test outcomes): schema
(REC, nClicks, Duration, ICI1..ICI28, Whale, TsTo); 219 RECs; 124 RECs where
two Whale labels each have >=2 codas (3411 codas inside those); TsTo monotonic
per REC; inter-coda lags median 3.46 s, 31.5% within 1.5 s; nClicks=5
dominates (2949/3840). Var `Whale` = REC-local annotator label (no IPI voice
check as on tags) -- stated limit, not hidden.

Definitions copied verbatim in spirit from discoveries/paired-starts.md
(W03) and used UNCHANGED:
  regular opening: >=5 clicks; span of first five clicks (ICI1+ICI2+ICI3+ICI4)
  in [0.360, 0.600] s; longest of first four gaps <= 1.5 x shortest.
  split-five: exactly 5 clicks; ICI1, ICI2 in [0.200, 0.320]; ICI3, ICI4 in
  [0.100, 0.200]; (ICI1+ICI2) >= 1.4*(ICI3+ICI4).
  opportunity: in one REC the two consecutive combined-timeline starts with
  different Whale labels no more than 1.5 s apart (nothing between them);
  each label's immediately previous call finished before both starts, began
  within 16 s of its own next start, and opened with five regular clicks;
  each new call has >=2 clicks and opens with five regular clicks.

STAGES FUNNEL (printed, every gate counted) -- strict + two FROZEN relaxed
funnels so a small count cannot hide which gate killed it:
  F0 strict = W03 as written.
  F1 relax = drop the "previous call opened regular-five" gate (keep the new
  calls' regular-five gate).
  F2 relax = also drop the new calls' "opened regular-five + >=2 clicks"
  gate (keep cross-label <=1.5 s adjacency and prev-finished/16 s).
  For each funnel: opportunities, joint split-five switches (both new calls
  split-five) by lag bucket (<=0.250 s vs farther), share, AUC of lag for
  joint-change (as in discoveries/paired-starts.md), and the within-REC
  rotation null: rotate the joint-change labels cyclically across that REC's
  opportunities (counts per REC fixed) 2000x; p_rot = share of rotated
  |lag-AUC| >= |observed| (frozen fail rule from W03's own plan: p>=0.05 or
  any AUC<0.75 -- copied from their frozen gates).

Margins (frozen rule): for every strict-funnel opportunity,
  margin = lag - ICI1 of the earlier start (gap that ends at that call's
  click two; direct paths, ~0 travel). Negative = the later voice began
  before click two of the earlier could arrive -- the W03 "could not be a
  simple echo" discriminator. Report margin<0 share inside vs outside the
  250 ms bucket (descriptive).

T02 forecast (the repo's open question, not just the W03 count), frozen:
  outcome = the LATER new call is split-five (joint change).
  cue A = the EARLIER new call opened split-five (its full shape is known
  before the later start: the earlier call finished before the pair).
  cue B (named rival in paired-starts.md: "both voices switching at a shared
  bout transition, where calls are also denser") = the two previous calls
  ended within 1.0 s of each other (prev-end proximity).
  Compare AUC(cue A) vs AUC(cue B) over strict opportunities + the REC-local
  rotation null on cue A (2000x, counts fixed). Frozen reading: cue A beating
  cue B with p_rot<0.05 would be a cue signal; cue B >= cue A says the
  joint-change is bout-density, not a rhythm dialogue; either is recorded.

All of this is development-row exploration (same public table W01 was chosen
on), not a held test, not a transfer, label-level not voice-verified; every
number out of this file is labeled that way. No threshold is chosen after
seeing any outcome.
"""
import csv, random, statistics, sys

CSV = sys.argv[1] if len(sys.argv) > 1 else ""
if not CSV:
    raise SystemExit("pass the pinned public S01 dialogue CSV path as argv[1] (experiments/README.md Start with one file)")
SEED, NPERM = 20261222, 2000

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

def is_regular(row):
    if ncl(row) < 5: return False
    sp = span5(row)
    if not (0.360 <= sp <= 0.600): return False
    g = ic(row)
    g4 = g[:4]
    if min(g4) <= 0: return False
    return max(g4) <= 1.5 * min(g4)

def is_split5(row):
    if ncl(row) != 5: return False
    g = ic(row)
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

def prev_of(label_list, start):
    mine = [x for x in label_list if end(x) <= start]
    return max(mine, key=to) if mine else None

# ---- funnels -------------------------------------------------------------
def funnel(strict_prev, strict_new):
    opps = []
    for rec in recs.values():
        bylab = {}
        for r in rec: bylab.setdefault(r["Whale"], []).append(r)
        timeline = sorted(rec, key=to)
        for i in range(len(timeline) - 1):
            a, b = timeline[i], timeline[i + 1]
            if a["Whale"] == b["Whale"]: continue
            if abs(to(a) - to(b)) > 1.5 or ncl(a) < 2 or ncl(b) < 2: continue
            if strict_new and not (is_regular(a) and is_regular(b)): continue
            pa = prev_of(bylab[a["Whale"]], min(to(a), to(b)))
            pb = prev_of(bylab[b["Whale"]], min(to(a), to(b)))
            if pa is None or pb is None: continue
            if to(a) - to(pa) > 16.0 or to(b) - to(pb) > 16.0: continue
            if strict_prev and not (is_regular(pa) and is_regular(pb)): continue
            opps.append((a, b))
    return opps

def joint_stats(opps):
    if not opps: return 0, 0, 0, 0.0
    close, far = [], []
    for a, b in opps:
        lag = abs(to(a) - to(b))
        joint = is_split5(a) and is_split5(b)
        (close if lag <= 0.250 else far).append((lag, joint))
    jc = sum(1 for _, j in close if j)
    jf = sum(1 for _, j in far if j)
    ranked = sorted([(l, 1) for l, j in close if j] + [(l, 0) for l, j in close if not j] +
                    [(l, 1) for l, j in far if j] + [(l, 0) for l, j in far if not j], key=lambda t: t[0])
    n1 = sum(1 for _, lab in ranked if lab == 1)
    n0 = len(ranked) - n1
    s = sum(i + 1 for i, (_, lab) in enumerate(ranked) if lab == 1)
    auc = (s - n1 * (n1 + 1) / 2) / (n1 * n0) if n1 and n0 else 0.0
    return len(opps), len(close), len(far), jc, jf, auc

def rot_p(opps, auc0):
    """REC-preserved cyclic rotation of the joint label over each REC's opps."""
    rng = random.Random(SEED)
    byrec = {}
    for a, b in opps: byrec.setdefault(a["REC"], []).append((abs(to(a) - to(b)), is_split5(a) and is_split5(b)))
    if not byrec: return 1.0, 0
    hits = 0
    for _ in range(NPERM):
        ranked = []
        for rec, lst in byrec.items():
            labs = [1 if j else 0 for _, j in lst]
            rng.shuffle(labs)
            for (lag, _), lab in zip(lst, labs):
                ranked.append((lag, lab))
        ranked.sort(key=lambda t: t[0])
        n1 = sum(1 for _, lab in ranked if lab == 1)
        n0 = len(ranked) - n1
        s = sum(i + 1 for i, (_, lab) in enumerate(ranked) if lab == 1)
        auc = (s - n1 * (n1 + 1) / 2) / (n1 * n0) if n1 and n0 else 0.0
        if abs(auc) >= abs(auc0): hits += 1
    return hits / NPERM, len(byrec)

print("== funnel (frozen gates), one topic: two-voice joint switch on public labels ==")
for name, fh in (("F0 strict (W03 as written)", funnel(True, True)),
                 ("F1 relax prev-regular gate", funnel(False, True)),
                 ("F2 relax both regular gates", funnel(False, False))):
    nopp, nc, nf, jc, jf, auc = joint_stats(fh)
    prow, nrec = rot_p(fh, auc)
    print("%-32s opps=%4d close=%3d far=%3d joint_close=%d joint_far=%d AUC=%.3f recs=%d p_rot=%.3f %s" % (
        name, nopp, nc, nf, jc, jf, auc, nrec, prow,
        "FAIL_frozen_rule(p>=.05_or_AUC<.75)" if prow >= 0.05 or auc < 0.75 else "AUC_above_floor_counts_only"))

# ---- margins (strict funnel) ---------------------------------------------
strict = funnel(True, True)
print("== margins (frozen): did the later voice start before click two could arrive ==")
neg_close = neg_far = tot_close = tot_far = 0
for a, b in strict:
    lag = abs(to(a) - to(b))
    margin = lag - ic(a)[0]
    if lag <= 0.250:
        tot_close += 1
        if margin < 0: neg_close += 1
    else:
        tot_far += 1
        if margin < 0: neg_far += 1
print("strict_opps=%d margin_neg_share_close=%.3f(%d/%d) margin_neg_share_far=%.3f(%d/%d)" % (
    len(strict), neg_close / max(1, tot_close), neg_close, tot_close,
    neg_far / max(1, tot_far), neg_far, tot_far))

# ---- T02 forecast: cue A (earlier split-five) vs cue B (shared bout transition) ----
print("== T02 forecast (frozen): earlier call's shape vs bout-proximity rival ==")
rows_o = strict
data = []
for a, b in rows_o:
    data.append((1 if is_split5(a) else 0, 1 if abs(end(prev_of(
        [x for x in recs[a["REC"]] if x["Whale"] == a["Whale"]], min(to(a), to(b)))) -
        end(prev_of([x for x in recs[a["REC"]] if x["Whale"] == b["Whale"]],
                   min(to(a), to(b))))) <= 1.0 else 0, 1 if is_split5(b) else 0))
def auc_of(cue_idx):
    ranked = sorted([(d[cue_idx], d[2]) for d in data], key=lambda t: t[0])
    n1 = sum(1 for _, y in ranked if y == 1); n0 = len(ranked) - n1
    if not n1 or not n0: return 0.0, ranked
    s = sum(i + 1 for i, (_, y) in enumerate(ranked) if y == 1)
    return (s - n1 * (n1 + 1) / 2) / (n1 * n0), ranked
auc_a, ra = auc_of(0)
auc_b, rb = auc_of(1)
def cue_rot(cue_idx, obs):
    rng = random.Random(SEED + 2 + cue_idx)
    byrec = {}
    for (a, b), d in zip(rows_o, data): byrec.setdefault(a["REC"], []).append(d)
    hs = 0
    for _ in range(NPERM):
        ranked = []
        for rec, ds in byrec.items():
            cs = [d[cue_idx] for d in ds]
            rng.shuffle(cs)
            ranked.extend((cs[i], ds[i][2]) for i in range(len(ds)))
        ranked.sort(key=lambda t: t[0])
        n1 = sum(1 for _, y in ranked if y == 1); n0 = len(ranked) - n1
        s = sum(i + 1 for i, (_, y) in enumerate(ranked) if y == 1)
        a = (s - n1 * (n1 + 1) / 2) / (n1 * n0) if n1 and n0 else 0.0
        if a >= obs: hs += 1
    return hs / NPERM
pa, pb = cue_rot(0, auc_a), cue_rot(1, auc_b)
print("n=%d cueA_earlier_split5 AUC=%.3f p_rot=%.3f | cueB_prev_ends_within_1s AUC=%.3f p_rot=%.3f | reading=%s" % (
    len(data), auc_a, pa, auc_b, pb,
    "cueA_beats_rival" if auc_a > auc_b and pa < 0.05 else
    ("cueB_rival_ge_cueA_shared_bout_density" if auc_b >= auc_a else "no_signal")))
print("frozen_note: development-row exploration on the S01 table (same rows W01 was chosen on); `Whale` is a REC-local annotator label, no IPI voice check; not a held test, not a transfer; every rule fixed in this file before the run.")
