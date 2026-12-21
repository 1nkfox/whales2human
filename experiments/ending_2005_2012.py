"""[NEW] Sensitivity check: does the W01 100 ms ending rule replicate on the
2005-2012 Dominica subset (DominicaCodas.csv, S01)?

The eligibility and scoring rules are copied unchanged from closing.py so that
any difference is due to the sample, not the method. Run from the repo root:

    python3 -I experiments/ending_2005_2012.py --input "$D/S01/DominicaCodas.csv"

Expected SHA-256 of the input is checked before reading (see SOURCES.md S01).
"""
import argparse
import csv
import hashlib
from collections import defaultdict
from statistics import mean, median

EXPECTED_SHA256 = "53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45"

# Development dates already scored in W01/F04 (experiments/README.md).
DEVELOPMENT_DATES = {
    "2014-04-16", "2014-04-24", "2014-04-29",
    "2015-03-02", "2015-03-19", "2015-03-26", "2015-03-31",
}

# The maintainer's denominator check filters the final four characters of Date to
# 2005-2012. The year is unambiguous there, so this needs no day/month guess;
# the S82R keyed workbook (S82R Results.xlsx) confirms the same 4,930 rows.
HISTORICAL_YEARS = {str(y) for y in range(2005, 2013)}


def parse_date(raw):
    """Return (iso_date, convention) or (None, 'ambiguous').

    The file mixes MM/DD/YYYY (slash) and DD-MM-YYYY (dash) conventions.
    A slash date with both parts <= 12 is ambiguous; we report it separately.
    """
    raw = raw.strip()
    if "-" in raw:
        parts = raw.split("-")
        if len(parts) == 3 and len(parts[0]) <= 2:
            d, m, y = parts
            return f"{y}-{m.zfill(2)}-{d.zfill(2)}", "DD-MM-YYYY"
    if "/" in raw:
        parts = raw.split("/")
        if len(parts) == 3:
            a, b, y = parts
            if int(a) > 12:
                return f"{y}-{b.zfill(2)}-{a.zfill(2)}", "DD/MM/YYYY"
            if int(b) > 12:
                return f"{y}-{a.zfill(2)}-{b.zfill(2)}", "MM/DD/YYYY"
            return None, "ambiguous"
    return None, "unparseable"


def opening(gaps):
    """Identical to closing.py opening(): eligibility from the first eight gaps."""
    q = gaps[:8]
    if len(q) < 8 or min(q) < .015 - 1e-8 or max(q[:2]) > .23 + 1e-7:
        return None
    k = 1 if q[1] > q[0] else 0
    pace = median(q[k + 1:k + 7] if q[k] >= .1 - 1e-10 else q[:6])
    return pace if .030 <= pace <= .060 else None


def load(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != EXPECTED_SHA256:
        raise ValueError("input differs from the release recorded in SOURCES.md")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            yield row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=__import__("pathlib").Path)
    parser.add_argument("--years", default=None,
                        help="restrict to a year range, e.g. 2005-2012 or 2005,2006,2007")
    args = parser.parse_args()

    year_filter = None
    if args.years:
        year_filter = set()
        for part in args.years.split(","):
            part = part.strip()
            if "-" in part:
                lo, hi = part.split("-")
                year_filter |= {str(y) for y in range(int(lo), int(hi) + 1)}
            elif part:
                year_filter.add(part)

    by_day = defaultdict(list)
    ambiguous_dates = 0
    unparseable = 0
    total_rows = 0
    eligible_rows = 0
    type_counter = defaultdict(lambda: [0, 0])  # CodaType -> [issued, hits]
    year_split = defaultdict(lambda: [0, 0, 0])  # year -> [eligible, issued, hits]

    for row in load(args.input):
        total_rows += 1
        year_tag = row["Date"].strip()[-4:]
        if year_filter is not None and year_tag not in year_filter:
            total_rows -= 1
            continue
        n = int(row["nClicks"])
        iso, convention = parse_date(row["Date"])
        if convention == "ambiguous":
            ambiguous_dates += 1
        elif convention == "unparseable":
            unparseable += 1
        if n < 9:
            continue
        gaps = [float(row[f"ICI{i}"] or 0) for i in range(1, n)]
        # closing.py requires >= 8 gaps for eligibility; the file only stores 9.
        if len(gaps) < 8:
            continue
        pace = opening(gaps)
        if pace is None:
            continue
        eligible_rows += 1
        year_split[year_tag][0] += 1
        # Trigger/hit counted here too so the year-window split needs no day guess.
        k_year = next((i + 1 for i in range(7, len(gaps)) if gaps[i] >= .100), None)
        if k_year is not None:
            year_split[year_tag][1] += 1
            if len(gaps) - k_year <= 2:
                year_split[year_tag][2] += 1
        by_day[iso or "UNKNOWN"].append((gaps, pace, row["CodaType"], convention))

    print(f"rows: {total_rows}, eligible (nClicks>=9, opening rule): {eligible_rows}")
    print(f"ambiguous slash dates: {ambiguous_dates}, unparseable: {unparseable}")

    issued = hits = matched = successes = 0
    exact_hits = 0
    exact_expected = 0.0
    expected = 0.0
    dev_rows = 0
    by_year = defaultdict(lambda: [0, 0, 0, 0])  # year -> [eligible, issued, hits, matched]

    for day in sorted(by_day):
        group = by_day[day]
        year = day[:4] if day != "UNKNOWN" else "?"
        by_year[year][0] += len(group)
        if day in DEVELOPMENT_DATES:
            dev_rows += len(group)
        observed, reference = [], []
        for gaps, pace, ctype, convention in group:
            k = next((i + 1 for i in range(7, len(gaps)) if gaps[i] >= .100), None)
            if k is None:
                continue
            issued += 1
            by_year[year][1] += 1
            hit = len(gaps) - k <= 2
            hits += hit
            if hit:
                by_year[year][2] += 1
            type_counter[ctype][0] += 1
            if hit:
                type_counter[ctype][1] += 1
            exact_hits += len(gaps) - k == 1
            elapsed = sum(gaps[:k])
            peers = []
            for h, other_pace, _, _ in group:
                if len(h) < k or max(h[7:k]) >= .100:
                    continue
                dt = abs(sum(h[:k]) - elapsed)
                dp = abs(other_pace - pace)
                if dt <= .100 and dp <= .010:
                    peers.append((dt + 4 * dp, len(h) - k))
            if peers:
                near = sorted(peers, key=lambda x: x[0])[:3]
                observed.append(hit)
                reference.append(mean(left <= 2 for _, left in near))
                exact_expected += mean(left == 1 for _, left in near)
                by_year[year][3] += 1
        if observed:
            matched += len(observed)
            successes += sum(observed)
            expected += sum(reference)

    print(f"issued forecasts: {issued}, within two clicks: {hits} ({hits / issued:.1%})" if issued else "no forecasts")
    print(f"development-date rows (already scored in W01/F04): {dev_rows}")
    if matched:
        print(f"matched same-date comparison: {successes}/{matched} vs {expected:.2f} expected")
        print(f"exactly-one-click: {exact_hits}/{matched} vs {exact_expected:.2f} expected")
    else:
        print("no within-date matches available")

    print("\nby parsed iso date (eligible / issued / hits / matched):")
    for year in sorted(by_year):
        e, i, h, m = by_year[year]
        print(f"  {year}: {e} / {i} / {h} / {m}")
    print("  ('?' = ambiguous slash dates; the year-window split below counts every")
    print("   row by its unambiguous year, the final four characters of Date.)")

    # Year-window split requested at review: the final four characters of Date give
    # the year with no day/month guess. Label the all-years run as pooled.
    hist_elig = sum(year_split[y][0] for y in HISTORICAL_YEARS)
    hist_iss = sum(year_split[y][1] for y in HISTORICAL_YEARS)
    hist_hit = sum(year_split[y][2] for y in HISTORICAL_YEARS)
    other_elig = sum(v[0] for k, v in year_split.items() if k not in HISTORICAL_YEARS)
    other_iss = sum(v[1] for k, v in year_split.items() if k not in HISTORICAL_YEARS)
    other_hit = sum(v[2] for k, v in year_split.items() if k not in HISTORICAL_YEARS)
    print("\nyear-window split (eligible / issued / hits):")
    print(f"  historical 2005-2012: {hist_elig} / {hist_iss} / {hist_hit}")
    print(f"  other years:          {other_elig} / {other_iss} / {other_hit}")
    print(f"  pooled (all years):   {eligible_rows} / {issued} / {hits}")

    print("\nCodaType of issued forecasts (type: issued, hits):")
    for ctype, (n_issued, n_hits) in sorted(type_counter.items(), key=lambda kv: -kv[1][0])[:12]:
        print(f"  {ctype}: {n_issued}, hits {n_hits}")

    # Ceiling check: for nClicks <= 11 the rule "at most two clicks remain" is
    # guaranteed whenever a trigger fires, because the trigger index range(7, n-1)
    # leaves at most (n-1) - 8 <= 2 clicks. Print the eligible length mix so a
    # reader can see whether a sample can test the rule at all.
    length_mix = defaultdict(int)
    for day, group in by_day.items():
        for gaps, pace, ctype, convention in group:
            length_mix[len(gaps) + 1] += 1
    print("\neligible codas by click count (ceiling applies to <= 11):")
    for n in sorted(length_mix):
        flag = "  <- ceiling: hit guaranteed" if n <= 11 else ""
        print(f"  {n} clicks: {length_mix[n]}{flag}")


if __name__ == "__main__":
    main()