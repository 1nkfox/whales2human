"""Every number on the page that comes from the counts, with the standard library only. No sound or sheets needed."""
import csv, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
REC = [{k: v if k == "recording" else float(v) for k, v in r.items()} for r in csv.DictReader(open(HERE + "/recordings.csv"))]
JUDGED = [r for r in csv.DictReader(open(HERE + "/judging.csv")) for _ in range(int(r["items"]))]
ANS = list(csv.DictReader(open(HERE + "/answers.csv")))
B = ["u25", "25_40", "40_55", "o55"]
for r in REC:
    r["listed"], r["accepted"] = (sum(r[f"{k}_{b}"] for b in B) for k in ("listed", "accepted"))


def share(miss, listed, rows=REC, draws=20000):
    """missing / (listed + missing) with a 95% range from drawing the recordings again."""
    f = lambda R: (lambda m, l: m / (m + l) if m + l else None)(sum(r[miss] for r in R), sum(r[listed] for r in R))
    rng = random.Random(1)
    v = sorted(x for x in (f(rng.choices(rows, k=len(rows))) for _ in range(draws)) if x is not None)
    return f"{sum(r[miss] for r in rows):.0f} missing, {sum(r[listed] for r in rows):.0f} listed: " \
           f"{100 * f(rows):.1f}% ({100 * v[int(.025 * len(v))]:.1f} to {100 * v[int(.975 * len(v))]:.1f})"


day = lambda d: [r for r in REC if r["recording"][2:5] == d]
print(f"recordings {len(REC)}, minutes {sum(r['minutes'] for r in REC):.1f}, 20 May {sum(r['minutes'] for r in day('140')):.1f}")
print("found and accepted      ", share("accepted", "listed"))
print("  only the answer yes   ", share("accepted_yes_only", "listed"))
print("  20 May                ", share("accepted", "listed", day("140")))
print("  23 May                ", share("accepted", "listed", day("143")))
print("divided by finder recall", share("accepted_over_recall", "listed"))
for b, name in zip(B, ("under 25 dB", "25 to 40 dB", "40 to 55 dB", "over 55 dB")):
    print(f"  {name:22s}", share("accepted_" + b, "listed_" + b))
three = ("sw140b_Coda_27", "sw140b_Coda_28", "sw140b_Coda_36")
n = sum(r["accepted"] for r in REC)
print(f"in three recordings      {sum(r['accepted'] for r in REC if r['recording'] in three):.0f} of {n:.0f}; "
      "without them", share("accepted", "listed", [r for r in REC if r["recording"] not in three]))
used = [r for r in REC if r["wearer_marked"] and r["launch_sheet"]]
print(f"{len(used)} launch sheets that mark the wearer", share("accepted", "listed", used))
print("  the same without sheet 27        ", share("accepted", "listed", [r for r in used if r["recording"] != three[0]]))
print(f"{sum(not r['wearer_marked'] for r in REC)} sheets that do not mark the wearer ", share("accepted", "listed", [r for r in REC if not r["wearer_marked"]]))

print("\nsecond judge, blind: items, yes or probable, yes")
for k in ("listed", "find", "near miss", "reversed find", "empty"):
    for d in ("20 May", "23 May"):
        L = [r for r in JUDGED if r["kind"] == k and r["day"] == d and r["screened_out"] == "0" or
             r["kind"] == k and r["day"] == d and k == "reversed find"]
        print(f"  {k:14s}{d}  {len(L):3d} {sum(r['second_judge'] != 'n' for r in L):3d} {sum(r['second_judge'] == 'y' for r in L):3d}")
R = [r for r in JUDGED if r["kind"] == "reversed find"]
for v, name in (("1", "on an accepted coda"), ("0", "elsewhere")):
    L = [r for r in R if r["on_accepted_coda"] == v]
    print(f"  reversed finds {name}: accepted {sum(r['second_judge'] != 'n' for r in L)} of {len(L)}")
bad = sum(r["second_judge"] != "n" for r in R if r["on_accepted_coda"] == "0") / sum(r["on_accepted_coda"] == "0" for r in R)
finds, listed = sum(r["finds_judged"] for r in REC), sum(r["listed"] for r in REC)
true = (n - bad * finds) / (1 - bad)
print(f"  share after taking off that error: {100 * true / (true + listed):.1f}%")

print("\ntwo judges on the same items")
for name, L in (("finds", [r for r in JUDGED if r["kind"] == "find"]), ("reversed finds", R), ("all", JUDGED)):
    P = [(r["first_judge"] == "y", r["second_judge"] != "n") for r in L if r["first_judge"]]
    a, x, y = (sum(p == q for p, q in P) / len(P), sum(p for p, _ in P) / len(P), sum(q for _, q in P) / len(P))
    e = x * y + (1 - x) * (1 - y)
    print(f"  {name}: {len(P)}, agree {100 * a:.0f}%, kappa {(a - e) / (1 - e):.2f}")
both = [(p, q) for r in ANS for p, q in zip(r["first_judge"], r["second_judge"]) if p != "-"]
print(f"  finds: both accept {sum(p == 'y' and q != 'n' for p, q in both)}, first only {sum(p == 'y' and q == 'n' for p, q in both)}, "
      f"second only {sum(p == 'n' and q != 'n' for p, q in both)}, neither {sum(p == 'n' and q == 'n' for p, q in both)}")
now, old = ("".join(r[k] for r in ANS) for k in ("second_judge", "second_judge_as_saved"))
print(f"  mistyped answers among the finds {sum(p != q for p, q in zip(now.replace('s', 'p'), old))}, accepted before and after "
      f"{sum(c in 'yp' for c in old) - now.count('s')} and {sum(c in 'yp' for c in now)}, only yes {old.count('y')} and {now.count('y')}")

print("\nif a person accepts k of the finds at 40 dB or louder, share missing among codas at 40 dB or louder")
loud, L = sum(r["accepted_40_55"] + r["accepted_o55"] for r in REC), sum(r["listed_40_55"] + r["listed_o55"] for r in REC)
print("  " + ", ".join(f"{k:.0f}: {100 * k / (k + L):.1f}%" for k in (loud, 40, 27, 10)))
