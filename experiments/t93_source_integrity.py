"""[T-93] Source-integrity audit of the Dominica 2005-2012 collection and the
S82R keyed workbook, opened after PR #93 was merged.

PR #93 established that the 2005-2012 DominicaCodas subset cannot test the W01
ending rule because every eligible coda there is <= 10 clicks (a fired trigger is
then a hit by construction). The LOG row for #93 left a next step: "request a
length-matched (>=12 clicks) old-sample test." This script shows that requested
test is structurally impossible, and records two source-integrity facts found
while proving it.

Run from the repo root:

    python3 -I experiments/t93_source_integrity.py \
        --dc "$D/S01/DominicaCodas.csv" \
        --s82r "$D/S82R/Results.xlsx" \
        --dialogues "$D/S01/sperm-whale-dialogues.csv"

Expected SHA-256 of the inputs is checked before reading (see SOURCES.md S01,
S82R). Sections [2]-[5] need openpyxl to read the workbook; isolated mode (-I)
hides the user site-packages, so without openpyxl the script prints sections
[1] and [6] and a warning, then stops (the same graceful degradation as
ending_2005_2012.py). Install openpyxl, or run without -I, for the full audit.

What it prints (all counts are exact, reproducible):
  [1] DominicaCodas.csv schema cap: only ICI1..ICI9 columns exist, so nClicks
      cannot exceed 10. The 2005-2012 window has zero codas with >= 11 clicks.
  [2] S82R allcodas: the 2005-2012 window also caps at 10 clicks (zero rows with
      >= 11). The 11-54-click codas exist only in 2014-2016.
  [3] S82R sub-millisecond artifacts: rows whose nClicks implies an inter-click
      interval below 1 ms. These are physically impossible as real click intervals
      (the W01 opening screen requires >= 15 ms) and are absent from DominicaCodas.
  [4] The DC-vs-S82R nClicks mismatches: every one is explained by such an
      artifact (S82R counts it as a click, DominicaCodas does not).
  [5] The S82R-only keys (present in S82R, absent from DominicaCodas.csv): all are
      >= 11 clicks, all 2014-2016, i.e. exactly the length range the public CSV
      schema cannot represent.
  [6] The dialogue table (the W01 launch source): how many of its sub-millisecond
      rows pass the W01 opening screen, and whether any changes a hit.
"""
import argparse
import csv
import hashlib
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

EXPECTED_DC_SHA256 = "53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45"
EXPECTED_S82R_SHA256 = "eafc86ec9aa42ecdfee20407cf0fd3b76e8719639d92e3a7e447365044d7bd29"

OLD_YEARS = set(range(2005, 2013))
MICRO = 1e-3  # sub-millisecond threshold (seconds)


class MissingOpenpyxl(Exception):
    pass


def sha256_of(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def opening(gaps):
    """Identical to closing.py opening(): eligibility from the first eight gaps."""
    q = gaps[:8]
    if len(q) < 8 or min(q) < .015 - 1e-8 or max(q[:2]) > .23 + 1e-7:
        return None
    k = 1 if q[1] > q[0] else 0
    pace = median(q[k + 1:k + 7] if q[k] >= .1 - 1e-10 else q[:6])
    return pace if .030 <= pace <= .060 else None


def year_of(raw):
    """Return an int year from a DominicaCodas/S82R Date value, or None."""
    if raw is None:
        return None
    if hasattr(raw, "year"):  # datetime
        return raw.year
    s = str(raw).strip()
    for sep in ("/", "-"):
        if sep in s:
            for part in s.split(sep):
                if part.isdigit() and len(part) == 4:
                    return int(part)
            return None
    if s.isdigit() and len(s) == 4:
        return int(s)
    return None


def load_dc(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def load_s82r(path):
    """Return (rows, idx); raise MissingOpenpyxl if openpyxl is unavailable."""
    try:
        from openpyxl import load_workbook
    except ImportError as exc:
        raise MissingOpenpyxl(str(exc)) from exc
    wb = load_workbook(path, read_only=True)
    ws = wb["allcodas"]
    rows = ws.iter_rows(values_only=True)
    header = next(rows)
    idx = {name: i for i, name in enumerate(header)}
    out = [vals for vals in rows]
    wb.close()
    return out, idx


def section1_dc_schema_cap(dc):
    dc_ici_cols = sorted(c for c in dc[0].keys() if c.startswith("ICI"))
    dc_nc = Counter(int(r["nClicks"]) for r in dc)
    dc_old_max = max((int(r["nClicks"]) for r in dc if year_of(r["Date"]) in OLD_YEARS), default=0)
    dc_old_ge11 = sum(1 for r in dc if int(r["nClicks"]) >= 11 and year_of(r["Date"]) in OLD_YEARS)
    print("\n[1] DominicaCodas.csv schema cap")
    print(f"    ICI columns present: {dc_ici_cols[0]}..{dc_ici_cols[-1]} "
          f"({len(dc_ici_cols)} intervals -> max {len(dc_ici_cols)+1} clicks)")
    print(f"    nClicks distribution: {sorted(dc_nc.items())}")
    print(f"    2005-2012 window: max nClicks = {dc_old_max}, rows with >=11 clicks = {dc_old_ge11}")


def section2_6_s82r(s82, idx, dc):
    # ---- [2] S82R year cap ------------------------------------------------
    s82_year_max = defaultdict(int)
    s82_year_ge11 = Counter()
    s82_year_total = Counter()
    for v in s82:
        n = v[idx["nClicks"]]
        y = year_of(v[idx["Date"]])
        if n is not None:
            s82_year_total[str(y)] += 1
            s82_year_max[str(y)] = max(s82_year_max[str(y)], int(n))
            if int(n) >= 11:
                s82_year_ge11[str(y)] += 1
    print("\n[2] S82R allcodas: nClicks by year")
    for y in sorted(s82_year_total, key=lambda x: (x == "None", x)):
        print(f"    {y}: max nClicks = {s82_year_max.get(y,0)}, rows >=11 = {s82_year_ge11.get(y,0)}, "
              f"total rows = {s82_year_total[y]}")
    old_max = max((s82_year_max.get(str(y), 0) for y in OLD_YEARS), default=0)
    old_ge11 = sum(s82_year_ge11.get(str(y), 0) for y in OLD_YEARS)
    print(f"    2005-2012 combined: max nClicks = {old_max}, rows >=11 = {old_ge11}")

    # ---- [3] S82R sub-millisecond artifacts ---------------------------------
    micro_by_year = Counter()
    micro_vals = []
    micro_rows = 0
    for v in s82:
        n = v[idx["nClicks"]]
        y = year_of(v[idx["Date"]])
        if n is None:
            continue
        has_micro = False
        for i in range(1, int(n) + 1):
            key = f"ICI{i}"
            if key in idx:
                val = v[idx[key]]
                if val is not None and 0 < float(val) < MICRO:
                    micro_vals.append(float(val))
                    has_micro = True
        if has_micro:
            micro_rows += 1
            micro_by_year[str(y)] += 1
    print("\n[3] S82R sub-millisecond (<1 ms) inter-click intervals")
    print(f"    rows with >=1 sub-ms interval: {micro_rows} / {len(s82)}")
    print(f"    by year: {sorted(micro_by_year.items(), key=lambda x: (x[0]=='None', x[0]))}")
    if micro_vals:
        print(f"    value range: {min(micro_vals):.2e} .. {max(micro_vals):.2e} s, "
              f"median {median(micro_vals):.2e} s")
    old_micro = sum(micro_by_year.get(str(y), 0) for y in OLD_YEARS)
    print(f"    sub-ms rows in 2005-2012: {old_micro}")

    # ---- [4] DC vs S82R nClicks mismatches ----------------------------------
    dc_by_key = {r["codaNUM2018"].strip(): r for r in dc}
    s82_by_key = defaultdict(list)
    for v in s82:
        s82_by_key[str(v[idx["codaNUM2018"]]).strip()].append(v)
    mism = []
    for k, dcr in dc_by_key.items():
        if k in s82_by_key:
            v = s82_by_key[k][0]
            n_dc = int(dcr["nClicks"])
            n_s82 = v[idx["nClicks"]]
            if n_s82 != n_dc:
                mc = 0
                for i in range(1, int(n_s82) + 1):
                    key = f"ICI{i}"
                    if key in idx:
                        val = v[idx[key]]
                        if val is not None and 0 < float(val) < MICRO:
                            mc += 1
                mism.append((k, n_dc, n_s82, mc, year_of(v[idx["Date"]])))
    print("\n[4] DC vs S82R nClicks mismatches (shared codaNUM2018 keys)")
    print(f"    total mismatches: {len(mism)}")
    print(f"    direction (S82R - DC): {sorted(Counter(m[2]-m[1] for m in mism).items())}")
    print(f"    mismatches with >=1 sub-ms interval in S82R: {sum(1 for m in mism if m[3] > 0)} / {len(mism)}")
    print(f"    mismatch years: {sorted(Counter(m[4] for m in mism).items(), key=lambda x: (x[0]=='None', x[0]))}")

    # ---- [5] S82R-only keys (missing from DC) --------------------------------
    only_s82 = set(s82_by_key) - set(dc_by_key)
    only_nc = Counter()
    only_years = Counter()
    for k in only_s82:
        for v in s82_by_key[k]:
            n = v[idx["nClicks"]]
            if n is not None:
                only_nc[int(n)] += 1
                only_years[str(year_of(v[idx["Date"]]))] += 1
    print("\n[5] S82R-only keys (present in S82R, absent from DominicaCodas.csv)")
    print(f"    count: {len(only_s82)}")
    print(f"    nClicks distribution: {sorted(only_nc.items())}")
    print(f"    by year: {sorted(only_years.items(), key=lambda x: (x[0]=='None', x[0]))}")


def section6_dialogues(path):
    dlg_micro = 0
    dlg_eligible_micro = 0
    dlg_total = 0
    with path.open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            dlg_total += 1
            n = int(r["nClicks"])
            gaps = [float(r[f"ICI{i}"]) for i in range(1, n)]
            has_micro = any(0 < g < MICRO for g in gaps)
            if has_micro:
                dlg_micro += 1
                if opening(gaps) is not None:
                    dlg_eligible_micro += 1
    print("\n[6] Dialogue table (sperm-whale-dialogues.csv, the W01 launch source)")
    print(f"    total rows: {dlg_total}")
    print(f"    rows with >=1 sub-ms interval: {dlg_micro}")
    print(f"    of those, rows passing the W01 opening screen: {dlg_eligible_micro}")
    print("    (the opening screen requires min(first 8 gaps) >= 15 ms, so a sub-ms gap")
    print("     inside the first eight gaps disqualifies the coda; a sub-ms gap later in the")
    print("     coda never fires the >=100 ms trigger, so the launch hit count is unaffected)")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dc", required=True, type=Path)
    ap.add_argument("--s82r", required=True, type=Path)
    ap.add_argument("--dialogues", type=Path, default=None)
    args = ap.parse_args()

    if sha256_of(args.dc) != EXPECTED_DC_SHA256:
        raise ValueError("DominicaCodas.csv differs from the release recorded in SOURCES.md")
    if sha256_of(args.s82r) != EXPECTED_S82R_SHA256:
        raise ValueError("S82R Results.xlsx differs from the release recorded in SOURCES.md")
    if args.dialogues is not None:
        print(f"[dialogues SHA-256] {sha256_of(args.dialogues)}")

    dc = load_dc(args.dc)
    section1_dc_schema_cap(dc)
    if args.dialogues is not None:
        section6_dialogues(args.dialogues)

    try:
        s82, idx = load_s82r(args.s82r)
    except MissingOpenpyxl:
        print("\nWARNING: openpyxl is not importable in this interpreter (isolated mode "
              "hides the user site-packages). Sections [2]-[5] need the S82R workbook; "
              "they are skipped. Install openpyxl, or run without -I, to reproduce the "
              "full audit.")
        return
    section2_6_s82r(s82, idx, dc)


if __name__ == "__main__":
    main()