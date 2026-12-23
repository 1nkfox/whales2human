"""Independent source-row recount for the recipient phase audit."""
import csv, datetime as dt, hashlib, math, sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "behaviour-labels"))
import labels

folder, csvfile = Path(sys.argv[1]), Path(sys.argv[2])
if hashlib.sha256(csvfile.read_bytes()).hexdigest() != "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856":
    raise ValueError("retag.csv SHA-256 does not match the pinned S19A input")
manifest = {line.split()[1]: line.split()[0] for line in (Path(__file__).resolve().parents[1] / "behaviour-labels" / "inputs.sha256").read_text().splitlines()}
locators = []
for row in csv.DictReader(csvfile.open(encoding="utf-8-sig", newline="")):
    try:
        if float(row["Focal"]) != 0:
            continue
        onset = float(row["TsTo"])
        year = int(row["Date"][-4:])
    except (ValueError, TypeError):
        continue
    day = int(row["Tag"][2:5])
    date = dt.date(year, 1, 1) + dt.timedelta(days=day - 1)
    tag = f"sw{year % 100:02}_{row['Tag'][2:]}"
    name = next((n for n in manifest if n.startswith(tag)), None)
    if name is None or not (folder / name).is_file():
        continue
    locators.append((row["codaNUM2018"], date, tag, onset, name))

bounds = labels.TAGS
raws, full, prefix_cache = {}, {}, {}
seen = Counter()
trans = Counter()
date_counts = Counter()
date_mismatches = Counter()
for code, date, tag, onset, name in locators:
    m = bounds[tag]
    a, b = int(m["on_whale_s"]), int(m["off_whale_s"])
    if not math.isfinite(onset) or onset < a or onset >= b:
        seen["outside_bounds"] += 1
        continue
    stop = math.floor(onset)
    j = stop - a
    if j < 1:
        seen["too_early_for_previous_second"] += 1
        continue
    if tag not in raws:
        raws[tag] = labels.read(folder, tag)
        x, fs = raws[tag]
        full[tag] = labels.method_a(labels.clean(tag, x, fs))["phase"]
    x, fs = raws[tag]
    whole = full[tag]
    if j >= len(whole):
        seen["outside_array"] += 1
        continue
    key = (tag, stop)
    if key not in prefix_cache:
        prefix_cache[key] = labels.method_a(labels.clean(tag, x, fs, until=stop))["phase"]
    past = prefix_cache[key]
    if len(past) != j:
        seen["short_prefix"] += 1
        continue
    old, new = labels.PHASE[int(whole[j - 1])], labels.PHASE[int(past[j - 1])]
    trans[old, new] += 1
    date_counts[date] += 1
    date_mismatches[date] += old != new
    seen["eligible"] += 1

ph = labels.PHASE
n = sum(trans.values())
miss = sum(v for (x, y), v in trans.items() if x != y)
print("recount", "locators", len(locators), "eligible", n, "mismatches", miss, "rate", f"{miss/n:.6f}", "dates", len(date_counts))
print("transition_matrix", [(x, [trans[x, y] for y in ph]) for x in ph])
# Primary encounter summary pools events inside each encounter first.
dates = sorted(date_counts)
encounters, last, group = {}, None, 0
for date in dates:
    if last is None or (date - last).days > 3:
        group += 1
    encounters[date] = group
    last = date
by_enc = {}
for date, encounter in encounters.items():
    slot = by_enc.setdefault(encounter, [0, 0, []])
    slot[0] += date_mismatches[date]
    slot[1] += date_counts[date]
    slot[2].append(date_mismatches[date] / date_counts[date])
pooled_enc = sum(a / b for a, b, _ in by_enc.values()) / len(by_enc)
date_first_enc = sum(sum(c) / len(c) for _, _, c in by_enc.values()) / len(by_enc)
print("encounter_weights", "groups", len(by_enc), "pool_events_then_equal_encounters", f"{pooled_enc:.6f}", "mean_date_rates_within_encounter_then_equal_encounters", f"{date_first_enc:.6f}")
print("counts", sorted(seen.items()))
# The staged repo now includes a repaired full boundary statement: this verifies signal events are unexposed to the noted intervals.
faults = {"sw15_078b": (3524.0, 3527.6), "sw14_114b": (0.0, 1.2), "sw16_103a": (0.0, 1.2), "sw16_134a": (0.0, 1.2)}
fault_events = [(tag, t, code) for code, date, tag, t, name in locators if tag in faults and faults[tag][0] <= t <= faults[tag][1]]
print("noted_fault_interval_events", len(fault_events), fault_events)
