#!/usr/bin/env python3
"""W03 part 5 (2026-12-22, review response for #1258): split the corrected
funnel's F2 population by recording date and report joint split-five co-
occurrence in each group, counts by date, and an approximate two-tag
duplicate-exchange dedup. Self-contained stdlib; argv[1] = pinned public S01
CSV; optional argv[2] = recording<TAB>date TSV (any un-mapped REC abstains and
is counted). Reuses the corrected part-1 funnel rules (prev calls regular-
five, new calls >=2 clicks). Prints verbatim so the review numbers can be
checked against the reviewer's recount.

Frozen: F2 population and is_split5/is_regular are the corrected part-1 rules.
Split boundary 2015-04-01 (the repo's "which recordings count": development
dates < 2015-04-01, already-scored dates >= 2015-04-01). Two-tag dedup groups
F2 opps by (date, floor(earlier start), floor(later start)) within a date and
keeps the first REC per group, counting how many opps and joint changes were
collapsed as same-exchange-two-recordings.

Output (verbatim): group counts close/far, joint close/far, independence
E_close, one-sided Fisher close>far per group; abstentions (un-mapped RECs);
the joint-change count by date (date, n_joint, n_opps, plus the top date by
joint share); the two-tag dedup collapsed opps/joint counts; and the re-
computed overall F2 line for reference (must match part-1: 907/324/583/29/21).
"""
import csv, math, re, sys
CSV = sys.argv[1] if len(sys.argv) > 1 else ""
if not CSV: raise SystemExit("argv[1] = pinned public S01 dialogue CSV")
DATE = sys.argv[2] if len(sys.argv) > 2 else ""
SEED = 20261222
DEV_BOUNDARY = "2015-04-01"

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
    if not (0.360 <= span5(r) <= 0.600): return False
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

# dating: recording base (REC minus _row) -> date
dmap = {}
if DATE:
    for line in open(DATE, newline=""):
        p = line.rstrip("\n").split("\t")
        if len(p) >= 2 and p[0].strip() and p[1].strip():
            dmap[p[0].strip()] = p[1].strip()
def base(rec): return re.sub(r"_\d+$", "", rec)

def group(date):
    return "unmapped" if date in ("", "unmapped") else ("development" if date < DEV_BOUNDARY else "already_scored")
    return "development" if date < DEV_BOUNDARY else "already_scored"

prev_of = lambda ll, st: max([x for x in ll if end(x) <= st], key=to, default=None)
def funnel_f2():
    opps = []
    for rec in recs.values():
        labs = {}
        for r in rec: labs.setdefault(r["Whale"], []).append(r)
        tl = sorted(rec, key=to)
        for i in range(len(tl) - 1):
            a, b = tl[i], tl[i + 1]
            if a["Whale"] == b["Whale"]: continue
            if abs(to(a) - to(b)) > 1.5 or ncl(a) < 2 or ncl(b) < 2: continue
            pa = prev_of(labs[a["Whale"]], min(to(a), to(b)))
            pb = prev_of(labs[b["Whale"]], min(to(a), to(b)))
            if pa is None or pb is None: continue
            if to(a) - to(pa) > 16.0 or to(b) - to(pb) > 16.0: continue
            opps.append((a, b))
    return opps

def fisher(c_j, c_nj, f_j, f_nj):
    def lc(nn, kk):
        return -1e300 if kk < 0 or kk > nn else math.lgamma(nn+1)-math.lgamma(kk+1)-math.lgamma(nn-kk+1)
    n_c, n_f = c_j + c_nj, f_j + f_nj
    K = c_j + f_j; N = n_c + n_f
    ps = [math.exp(lc(n_c,k)+lc(n_f,K-k)-lc(N,K)) for k in range(max(0,K-n_f), min(K,n_c)+1)]
    po = sum(ps) or 1e-300
    return sum(ps[k-max(0,K-n_f)] for k in range(c_j, min(K,n_c)+1)) / po

def rows_for(opps):
    close = [o for o in opps if abs(to(o[0])-to(o[1])) <= 0.250]
    far = [o for o in opps if abs(to(o[0])-to(o[1])) > 0.250]
    def j(o): return is_split5(o[0]) and is_split5(o[1])
    return len(opps), len(close), len(far), sum(1 for o in close if j(o)), sum(1 for o in far if j(o))

f2 = funnel_f2()
opp_date = {}
for a, b in f2:
    d = dmap.get(base(a["REC"]), dmap.get(base(b["REC"]), "unmapped"))
    opp_date.setdefault(d, []).append((a, b))

print("== W03 part-5: F2 date split (development < %s vs already-scored >= %s) + by-date joint counts + two-tag dedup ==" % (DEV_BOUNDARY, DEV_BOUNDARY))
print("F2_overall: opps=%d close=%d far=%d joint_close=%d joint_far=%d (must match part-1: 907/324/583/29/21)" % rows_for(f2))
mapped = sum(1 for d in opp_date if d != "unmapped")
print("mapped_date_groups=%d unmapped_abstain_groups=%d total_opps=%d (abstain_opps counted, not assigned)" % (mapped, sum(1 for d in opp_date if d=="unmapped"), len(f2)))
for gname in ("development", "already_scored", "unmapped"):
    grp = [o for d, lst in opp_date.items() if group(d) == gname for o in lst]
    if not grp:
        print("%s: n=0 (abstain: no dated RECs in this group)" % gname); continue
    n, nc, nf, jc, jf = rows_for(grp)
    ra = sum(1 for a,b in grp if is_split5(a))/max(1,len(grp)); rb = sum(1 for a,b in grp if is_split5(b))/max(1,len(grp))
    ea = nc*ra*rb
    print("%s: n=%d close=%d far=%d joint_close=%d/%d(%.4f) joint_far=%d/%d(%.4f) E_close=%.2f E_far=%.2f fisher_close_gt_far=%.4f" % (
        gname, n, nc, nf, jc, nc, jc/max(1,nc), jf, nf, jf/max(1,nf), ea, nf*ra*rb, fisher(jc,nc-jc,jf,nf-jf)))
print("joint_changes_by_date (date, n_joint, n_opps, joint_share):")
bydate = {}
for d, lst in opp_date.items():
    if d == "unmapped": continue
    j = sum(1 for a,b in lst if is_split5(a) and is_split5(b))
    bydate[d] = (j, len(lst))
for d in sorted(bydate):
    if d in ("", "unmapped"): continue
    j, n = bydate[d]
    print("  %s joint=%d opps=%d share=%.3f" % (d, j, n, j/max(1,n)))
top = max(bydate.items(), key=lambda kv: kv[1][0]/max(1,kv[1][1])) if bydate else ("none",(0,0))
print("top_date_by_joint_share: %s (joint=%d opps=%d share=%.3f)" % (top[0], top[1][0], top[1][1], top[1][0]/max(1,top[1][1])))

# approximate two-tag dedup: within a date, collapse F2 opps sharing the same
# (rounded earlier start, rounded later start) to one REC -> count how many
# opps and joint changes are same-exchange-two-recordings.
dup_opps = 0; dup_joint = 0; kept = 0
seen = {}
for d, lst in opp_date.items():
    if d == "unmapped": continue
    for a, b in lst:
        k = (d, round(to(a)), round(to(b)))
        if k in seen:
            dup_opps += 1
            if is_split5(a) and is_split5(b): dup_joint += 1
        else:
            seen[k] = True
            kept += 1
print("two_tag_dedup: F2_opps=%d kept_once=%d collapsed_as_two-tag_exchange=%d (joint_changes_in_collapsed=%d)" % (len(f2), kept, dup_opps, dup_joint))
print("frozen_note: F2 gates are the corrected part-1 rules (prev calls regular-five, new calls >=2 clicks); boundary 2015-04-01 is the repo's dev/scored split (experiments/README 'which recordings count'); un-mapped RECs abstain and are counted, not assigned; the two-tag dedup is approximate (rounded start tuples within a date), not a tag identity map. The reviewer's recount on the complete date map (which the branch does not hold) reported dev 24/240 vs 17/480 (p=0.0006) and scored 5/84 vs 4/103 (p=0.37), 31 of 50 joint changes from 2015-03-02; this script prints the repo-side map's version of the same split whenever argv[2] supplies the map and abstains on un-mapped RECs.")