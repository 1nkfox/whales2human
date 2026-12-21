"""python3 -m unittest experiments/test_next_click.py"""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import next_click as n


def train(rng, count, gap):
    """A wandering click train with 10 ms steps, like the real ones."""
    g = np.empty(count)
    g[0] = gap
    for i in range(1, count):
        g[i] = g[i - 1] + .02 * (gap - g[i - 1]) + rng.normal(0, .01)
    return np.cumsum(g)


class Check(unittest.TestCase):
    def test_timing_finds_a_planted_answer_only_on_the_right_clock(self):
        rng = np.random.default_rng(0)
        a, b = train(rng, 12000, .50), train(rng, 12000, .53)
        sent, lags = n.partner(a), np.arange(-1, 3.1, .5)
        null = np.array([n.timing(n.listener(b), sent, s, lags) for s in range(120, 720, 20)])
        planted = n.listener(n.plant(b, sent, 0, .008, 1., rng))
        self.assertGreater(n.timing(planted, sent, 0, lags), null.max() + 3 * null.std())
        self.assertLess(n.timing(planted, sent, 300, lags), null.max() + 3 * null.std())

    def test_timing_uses_only_partner_clicks_already_heard(self):
        rng = np.random.default_rng(1)
        a, b = train(rng, 3000, .5), train(rng, 3000, .52)
        cut = b[1500]
        late = np.r_[a[a <= cut], a[a > cut] + .2]
        t, change = n.listener(b)
        early = t <= cut
        heard = t[early], change[early]
        self.assertEqual(n.timing(heard, n.partner(a), 0, [0.]), n.timing(heard, n.partner(late), 0, [0.]))

    def test_pauses_and_joins(self):
        a = np.r_[np.arange(0, 20, .5), np.arange(30, 50, .5)]
        b = np.r_[np.arange(0, 25, .5), np.arange(35, 60, .5)]
        self.assertEqual(n.pauses(a).tolist(), [19.5])
        self.assertEqual(n.pauses(b).tolist(), [24.5])
        many = np.arange(5) * 0. + 19.5
        self.assertEqual(n.joins(b, n.pauses(b), many, 0), 1)
        self.assertEqual(n.joins(b, n.pauses(b), many, 0, 0, 4), 0)

    def test_follow_sign_and_direction(self):
        rng = np.random.default_rng(2)
        a = rng.normal(0, .05, 2000)
        b = np.r_[np.zeros(2), a[:-2]] + rng.normal(0, .02, 2000)
        self.assertGreater(n.follow(b, a, 0), .8)
        self.assertLess(abs(n.follow(a, b, 0)), .1)


if __name__ == "__main__":
    unittest.main()
