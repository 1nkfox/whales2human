"""Replay W03's three selected switches in tenths of a millisecond."""
from fractions import Fraction

# Date, local tracks, B arrival, A second arrival relative to A onset
events = [
    ("2015-03-26", "1917/1918", 1390, 2545),
    ("2018-05-20", "A6/b6", 1946, 2716),
    ("2015-03-26", "1784/1785", 2358, 2845),
]
deadline = 6000 / (1 + 3 * Fraction(2, 3))
assert deadline == 2000


def margins(event):
    _, _, start, second = event
    return start, start - deadline, start - second


def score(group):
    # Allow equality, even though strict exclusion would need more time.
    return tuple(sum(x >= 0 for x in column)
                 for column in zip(*(margins(e) for e in group)))


print("B minus earliest possible arrival (ms): onset, overdue, click two")
for event in events:
    print(*event[:2], *(f"{float(x)/10:+.1f}" for x in margins(event)))
    assert min(map(abs, margins(event))) > 2  # even 0.2 ms perturbation
for label, group in [("all", events), ("omit weak", events[:2])] + [
        (date, [e for e in events if e[0] == date])
        for date in sorted({e[0] for e in events})]:
    print(label, "n =", len(group), "compatible =", score(group))

# Independent feasibility check: construct a regular opening whose first
# gap exceeds B's lag, or show even the shortest legal tail exceeds 600.
for _, _, start, _ in events:
    witness = [1980, 1320, 1320, 1320]
    assert 3600 <= sum(witness) <= 6000 and 2*max(witness) <= 3*min(witness)
    assert (start < witness[0]) == (start < deadline)
    if start >= deadline:
        assert start + 3 * Fraction(2*start, 3) > 6000
