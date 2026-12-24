import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import choose as c


class Challenge(unittest.TestCase):
    def test_count_by_receiver_not_reference(self):
        mat = np.array([[1.0, 0.15, 0.2], [0.08, 1.0, 0.07], [0.0, 0.16, 1.0]])
        self.assertEqual(c.rivals(mat), [2, 0, 1])
        mat[0, 0] = 0.15
        with self.assertRaises(ValueError):
            c.rivals(mat)

    def test_choice_uses_isolated_counts(self):
        self.assertEqual(c.pick([0, 0, 179], [0, 1, 1]), 7)
        self.assertEqual(c.pick([0, 1], [0, 0]), 12)
        self.assertIsNone(c.pick([0, 1], [2, 0]))

    def test_both_windows_three_sensors_not_necessarily_same_three(self):
        x = np.full((2, 4, 2), 0.15)
        x[0, 0, :] = x[1, 3, :] = 0
        x[1, 1, 1] = np.nextafter(0.15, 0.0)
        self.assertEqual(c.combine(x, 3).tolist(), [0.15, x[1, 1, 1]])
        x[1, 3, 0] = float("nan")
        with self.assertRaises(ValueError):
            c.combine(x, 3)

    def test_peaks_self_boundary_inversion_and_shift(self):
        x = np.random.default_rng(45).standard_normal((2, 100000))
        bank = c.bank(x)
        for offset in (-400, 400):
            y = -2 * np.roll(x[0], offset)
            self.assertEqual(c.scan.hits(c.match(bank, [y], 0)), [0])
            self.assertEqual(c.scan.hits(c.match(bank, [y], 13700)), [])
