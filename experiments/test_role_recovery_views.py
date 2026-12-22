"""Synthetic matching checks for the T-1262 replay. No recording files needed."""
import unittest
from decimal import Decimal
from types import SimpleNamespace

from role_recovery_views import choose


def matched(records, reverse=False):
    """Rows are in priority order, with gaps expressed in milliseconds."""
    rows, gaps = [], {}
    for i, (day, tag, *ms) in enumerate(records, 1):
        x = SimpleNamespace(row=i, count=len(ms) + 1)
        rows.append(SimpleNamespace(day=day, tag=tag, x=x))
        gaps[i] = tuple(Decimal(str(value)) / 1000 for value in ms)
    return choose(rows, gaps, reverse)


class ViewTest(unittest.TestCase):
    def test_requires_another_tag_same_date_and_equal_count(self):
        rows = [(1, "a", 100), (1, "a", 100), (2, "b", 100), (1, "b", 100, 100)]
        self.assertEqual(matched(rows), {})

    def test_every_gap_must_differ_by_strictly_less_than_two_ms(self):
        rows = [(1, "a", 100, 150), (1, "b", 100, 152), (1, "b", 101, 148.0001)]
        self.assertEqual(matched(rows), {3: [1]})

    def test_a_removed_view_cannot_suppress_another_start(self):
        rows = [(1, "a", 100), (1, "b", 101), (1, "c", 102)]
        self.assertEqual(matched(rows), {2: [1]})
        self.assertEqual(matched(rows, reverse=True), {2: [3]})

    def test_reverse_priority_can_change_the_number_retained(self):
        rows = [(1, "a", 100), (1, "a", 103), (1, "b", 101.5)]
        self.assertEqual(matched(rows), {3: [1, 2]})
        self.assertEqual(matched(rows, reverse=True), {2: [3], 1: [3]})
