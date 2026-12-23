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
from clock import marks, stream, raw_cue, histories, due_flag
from check_summary import clip_bootstrap
from budget import ordered, sweep, prices
from omissions import extremes
from calibration import shrink
from independent import controls
from continuous import envelope, S
from scipy.special import expit
from blind import slices


class Controls(unittest.TestCase):
    def test_exact_symmetric_due(self):
        # Synthetic values. 1.1, 2.6 and 4.6 need not have exact float representations.
        prev, last = 11 * U // 10, 26 * U // 10
        due = 2 * last - prev
        for t in (due - U // 2, due, due + U // 2):
            self.assertTrue(due_flag(prev, last, t))
        for t in (due - U // 2 - 1, due + U // 2 + 1):
            self.assertFalse(due_flag(prev, last, t))
        self.assertTrue(due_flag(0, 8 * U, 16 * U))
        self.assertFalse(due_flag(0, 8 * U + 1, 16 * U))
        self.assertFalse(due_flag(0, 3 * U // 2 - 1, 3 * U))
        self.assertFalse(due_flag(prev, last, due - U // 2, True))
        self.assertTrue(due_flag(prev, last, due - U // 2 + 1, True))
        self.assertTrue(due_flag(prev, last, due, True))
        self.assertFalse(due_flag(prev, last, due + 1, True))

    def test_click_count_only_from_latest_before_tick(self):
        b = ([U, 3 * U], [(U, U + 3, 2 * U), (3 * U, 4 * U, 5 * U)])
        self.assertAlmostEqual(histories(b, 4 * U)[12], np.log1p(1))
        self.assertAlmostEqual(histories(b, 5 * U)[12], np.log1p(2))
        self.assertAlmostEqual(histories(b, 5 * U + 1)[12], np.log1p(3))

    def test_bootstrap_ordering_weight_and_ties(self):
        # Two ordered mixed draws tie. Resampling multisets uniformly gives 2/3 instead of 3/4.
        sample = [
            dict(record="a_1", n=2, sum_gain=-1),
            dict(record="b_1", n=3, sum_gain=1),
        ]
        out = clip_bootstrap(sample)
        self.assertEqual(
            (out["compositions"], out["draws"], out["nonpositive"]), (3, 4, 3)
        )
        self.assertEqual((out["low"], out["high"]), (-0.5, 1 / 3))
        strat = clip_bootstrap(sample, within_tag=True)
        self.assertEqual((strat["low"], strat["high"], strat["draws"]), (0, 0, 1))

    def test_bootstrap_ratio_against_all_ordered_draws(self):
        sample = [(1, -1), (12, 4), (15, 4), (20, 4)]
        clips = [
            dict(record=str(i), n=n, sum_gain=x) for i, (n, x) in enumerate(sample)
        ]
        values = sorted(
            sum(d for n, d in s) / sum(n for n, d in s)
            for s in product(sample, repeat=4)
        )
        dist = clip_bootstrap(clips)
        self.assertEqual(dist["nonpositive"], 1)
        self.assertEqual((dist["low"], dist["high"]), (values[6], values[249]))
        self.assertGreater(dist["low"], 0)
        self.assertLess(sum(x / n for n, x in sample), 0)
        with self.assertRaises(ValueError):
            clip_bootstrap([dict(record="a", n=0, sum_gain=1)])

    def test_current_start_never_contributes_to_own_history(self):
        rows = [(U, U + U // 10), (4 * U, 4 * U + U // 10), (7 * U,)]

        def history(k):
            return histories(([x[0] for x in rows[:k]], rows[:k]), 7 * U)

        self.assertEqual(history(2), history(3))
        self.assertEqual(history(3)[11], 1)
        self.assertTrue(history(3)[14])

    def test_window_cost_and_edge(self):
        x = [0, U - 1, U, 2 * U]
        ix = ordered(["A"] * 4, x)
        self.assertEqual(list(sweep(ix, np.ones(4), 3)), [2, 3, 4])
        # A previously unmarked train can change two distinct winners at once.
        p = np.array([0.5, 0.5, 0.5, 0.5])
        z = np.array([1, 0, 1, 0])
        f = np.array([0, 2])
        w = prices(p, z, f, 0.5)
        self.assertEqual(w.tolist(), [1.0, 0.25, 1.0, 0.25])
        self.assertEqual(next(sweep(ordered(["A", "B", "A", "C"], [0] * 4), w, 1)), 2.0)

    def test_changing_sample_size(self):
        # Extremizing a sum need not extremize a per-tick score.
        rows = [np.array([[10, 4, 0.9], [90, 4, 1.1]]), np.array([[1, 0, 0]])]
        report = extremes(rows, 2)
        self.assertAlmostEqual(report["min"], 1.1 / 91)
        self.assertAlmostEqual(report["max"], 0.9 / 11)

    def test_updates_inhibit_shrinking(self):
        rows = [
            np.array([[1, 1, 0, 0, 0.1, 0.4, 0, 0], [1, 1, 0, 0, -0.2, 0.1, 1, 0]]),
            np.array([[1, 0, 0, 0, 0.1, 0.5, 0, 0]]),
        ]
        self.assertTrue(shrink(rows)["fails_all_positive_steps"])
        self.assertEqual(shrink(rows)["witness"]["additions"], 1)
        self.assertFalse(shrink([a[:1] for a in rows])["fails_all_positive_steps"])

    def test_envelopes_contain_true_clocks(self):
        # Includes a B straddling the exact target and A3 straddling its deadline.
        # All uncertain B onsets are separated by more than the uncertainty.
        rng = np.random.default_rng(5163)
        lag = S // 50
        t = 20 * S
        probed = active = 0
        for i in range(180):
            a, b = rng.normal(0, 0.3, (2, 17))
            a[-1] = 0
            beta = np.array([a, b, b - a])
            time = [1, 2, 7, 8][i % 4]
            starts = [16 * S, 12 * S, 8 * S, 3 * S, 2 * S, S, S // 2, 0, -S // 5]
            starts = [w for w in starts if w > time * S or w == time * S or w <= 0]
            chosen = [
                (1, (t - s, t - s + 3 * S // 10), int(rng.integers(2)) * lag)
                for s in starts
            ]
            chosen += [
                (0, (t - 4 * S // 5, t - S // 2, t - lag), lag),
                (0, (t - lag, t + S // 5, t + S), lag),
            ]
            bounds = envelope(chosen, t, beta)
            deriv = envelope(chosen, t, beta, True)
            for _ in range(12):
                raw = []
                for role, pulses, h in chosen:
                    offset = int(rng.integers(-4, 5)) * h // 4
                    series = [F(z + offset, S) for z in pulses]
                    raw.append((series[0], role, series))
                features = controls(sorted(raw), F(20), F)
                probed += 1
                if features is None:
                    self.assertEqual(bounds[0], 0)
                    self.assertLessEqual(bounds[2], 0)
                    self.assertGreaterEqual(bounds[3], 0)
                    continue
                active += 1
                y = int(any(r == 1 and 20 <= u < F(101, 5) for u, r, _ in raw))
                p, q = expit(beta[:2] @ features)
                self.assertEqual(bounds[1], 1)
                for val, interval in [
                    ((p - y) ** 2 - (q - y) ** 2, bounds),
                    (2 * (y - p) * (q - p), deriv),
                ]:
                    self.assertLessEqual(interval[2] - 1e-10, val)
                    self.assertGreaterEqual(interval[3] + 1e-10, val)
                self.assertGreaterEqual(bounds[4] + 1e-10, (p - y) ** 2 * features[-1])
                self.assertGreaterEqual(
                    bounds[5] + 1e-10, (p - y) ** 2 * features[-1] * y
                )
        self.assertEqual(probed, 2160)
        self.assertTrue(0 < active < probed)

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
