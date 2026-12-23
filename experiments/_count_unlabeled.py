"""Temporary count of unlabeled S02 GAL rows. Delete after use."""
import csv
from pathlib import Path

path = Path.home() / "whales2human-inputs" / "S02" / "pacific_coda_data.csv"
clans = {"REG", "PO", "PALI", "SH", "SI", "FP", "RI"}
n = unlabeled = unlabeled_le5 = labeled = 0
blank = {}
with path.open(encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        if row["loc"] != "GAL":
            continue
        g = [float(v or 0) for k, v in row.items() if k.startswith("ICI")]
        while g and g[-1] == 0:
            g.pop()
        if not g:
            continue
        n += 1
        clan = (row.get("clan_name") or "").strip()
        length = len(g) + 1
        if clan in clans:
            labeled += 1
        else:
            unlabeled += 1
            unlabeled_le5 += length <= 5
            blank[clan] = blank.get(clan, 0) + 1
print("n", n, "labeled", labeled, "unlabeled", unlabeled, "unlabeled_le5", unlabeled_le5)
print("blank labels", blank)
