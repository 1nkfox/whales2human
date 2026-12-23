"""Deterministic controls on synthetic cases. No field data."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
from types import SimpleNamespace
import sys
import unittest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cohorts import U
from geometry import boundary
from joint import choices, worst
from evaluate import classification
from stress import interval_sets
from wavecheck import align
from clock import marks, stream, raw_cue
from blind import slices


class Controls(unittest.TestCase):
    def test_common_drive_with_no_trigger(self):
        # Conditional independence of A, B within each state. No effect of A.
        pa = [F(1, 10), F(7, 10)]
        pb = [F(1, 10), F(9, 10)]
        joint = sum(a * b for a, b in zip(pa, pb)) / 2
        expected = sum(pa) * sum(pb) / 4
        self.assertGreater(joint, expected)
        # Divide A into independent 80% not ready and 20% ready. In the
        # three-cell distribution among B cases even complete G inhibition
        # cannot explain the common-state excess relative to a pooled baseline.
        e = sum(pa) / 2 * F(4, 5)
        g = sum(pa) / 2 / 5
        self.assertGreater(joint * F(4, 5) / (sum(pb) / 2), e / (1 - g))
        for a, b in zip(pa, pb):
            self.assertEqual(a * b * F(4, 5) / b, a * F(4, 5))

    def test_same_join_count_is_not_same_distribution(self):
        # G=1/10, E=2/10, O=7/10. An arbitrary multiplier on G
        # can increase C to 1/2, but only at E=1/7.
        r = boundary(np.array([0.1]), np.array([0.2]), np.array([0.7]), 0.5, 0, None)
        self.assertAlmostEqual(r["max_E"], 1 / 7)
        self.assertAlmostEqual(r["min_E"], 1 / 7)
        self.assertTrue(r["reachable_in_closure"])
        self.assertGreater(0.3, r["max_E"])

    def test_positive_and_negative_gate(self):
        # Realized early counts can exceed their expectation, even for a true model.
        g, e, o = F(1, 10), F(3, 10), F(6, 10)
        for k in [0, 1, 2, 17, 100000]:
            z = g * k + e + o
            self.assertLessEqual(e / z, e / (1 - g))
            self.assertEqual((e / z) / (o / z), e / o)
            self.assertGreater(e / z, 0)

    def test_frontier_against_vertices(self):
        # Interpolate every edge, independent of the greedy ordering.
        g = np.array([0.2, 0.3, 0.1])
        e = np.array([0.7, 0.1, 0.0])
        o = 1 - g - e
        for low, K in [(0, 3), (1, 2)]:
            vertices = []
            for k in product([low, K], repeat=len(g)):
                z = 1 + g * (np.array(k) - 1)
                vertices.append(((1 - o / z).sum(), (e / z).sum()))
            for x in np.linspace(
                min(v[0] for v in vertices), max(v[0] for v in vertices), 11
            )[1:-1]:
                y = [
                    b + (d - b) * (x - a) / (c - a)
                    for a, b in vertices
                    for c, d in vertices
                    if a <= x <= c and a < c
                ]
                ans = boundary(g, e, o, x, low, K)
                self.assertAlmostEqual(min(y), ans["min_E"])
                self.assertAlmostEqual(max(y), ans["max_E"])
        self.assertFalse(boundary(g, e, o, 3.1, 0, 3)["reachable_in_closure"])

    def test_exact_cutoff(self):
        # A3 at t is too late. At t-1 tick it qualifies.
        for offset in (-1, 0, 1):
            c = SimpleNamespace(
                other={"x": [((U, U + U // 3, 2 * U + offset), 4)]},
                times=[2 * U],
                idx=["x"],
                x=[0],
            )
            self.assertEqual(classification(c)[0], 2 if offset < 0 else 1)
            self.assertTrue(interval_sets(c, 0)[classification(c)[0], 0])
        self.assertEqual(marks(([U], [[U, 2 * U, 3 * U]]), U + U // 50, 20), [0, 0])

    def test_any_eligible_and_ignore_later(self):
        rows = [((110, 150, 175), 1), ((170, 250, 280), 2)]
        c = SimpleNamespace(other={"x": rows}, times=[200], idx=["x"], x=[0])
        self.assertEqual(classification(c)[0], 2)
        c.other["x"].append(((201, 202, 203), 3))
        self.assertEqual(classification(c)[0], 2)

    def test_adversary_zero_complement(self):
        a = np.array([[0, 0], [0, 0], [1, 1]], bool)
        v = choices(np.array([0.3, 0.7]), np.array([0]), a)
        self.assertEqual(worst(*v, 0.5), 0)
        b = np.ones((3, 2), bool)
        self.assertLess(worst(*choices(np.array([0.3, 0.7]), np.array([0]), b), 0.5), 0)

    def test_exact_alignment_rejects_independent_sound(self):
        rng = np.random.default_rng(372)
        x = rng.integers(-100, 100, (60000, 2), dtype=np.int16)
        self.assertEqual(align(x[:40000], x[17557:]), (17557, 22443))
        self.assertIsNone(align(x[:20000], x[30000:]))

    def test_signal_cut(self):
        fs = 60000
        y = np.random.default_rng(88).normal(0, 0.01, fs * 5)
        y[fs * 4 - 1350 : fs * 4 - 1347] = 0.8
        full = stream(y, fs)
        trunc = stream(y[: fs * 4], fs)
        np.testing.assert_array_equal(trunc, full[:4000])
        self.assertEqual(raw_cue(full, [], 4 * U), raw_cue(trunc, [], 4 * U))

    def test_planted_lag(self):
        # Move the response relative to precisely the same cue.
        a = (0, U // 5, U // 2)
        c = SimpleNamespace(
            other={"s": [(a, 1)]},
            times=[U // 10, U // 4, 3 * U // 4],
            idx=["s"] * 3,
            x=[0, 0, 0],
        )
        np.testing.assert_array_equal(classification(c), [1, 1, 2])
        np.testing.assert_array_equal(classification(c, 2), [1, 2, 2])
        np.testing.assert_array_equal(classification(c, 3, 300), [1, 1, 1])
        np.testing.assert_array_equal(classification(c, shift=8), [0, 0, 0])

    def test_earlier_outside_coda_is_not_a_recent_one(self):
        c = SimpleNamespace(
            other={"s": [((0, U, 2 * U), 1)]}, times=[2 * U + 1], idx=["s"], x=[0]
        )
        self.assertEqual(classification(c)[0], 0)

    def test_broad_timing_can_change_winner(self):
        c = SimpleNamespace(
            other={"s": [((0, U // 10, U // 5), 1)]}, times=[U // 5], idx=["s"], x=[0]
        )
        self.assertEqual(list(interval_sets(c, 0)[:, 0]), [False, True, False])
        self.assertEqual(list(interval_sets(c, 1)[:, 0]), [False, True, True])

    def test_blind_coverage(self):
        y = np.arange(459, dtype=np.int16)
        self.assertTrue(
            np.array_equal(
                y, np.concatenate([a[20 : 20 + n] for _, n, a in slices(y, 10)])
            )
        )


if __name__ == "__main__":
    unittest.main()
