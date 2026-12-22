"""Synthetic boundary tests. Run with python3 -I .../test_score.py."""
import runpy
import unittest
from decimal import Decimal as D
from pathlib import Path

s = runpy.run_path(str(Path(__file__).with_name('score.py')))


def call(i, role, times):
    return s['Call'](i, 'sw061b_test', '2015-03-02', role, tuple(map(D, times.split())))


class Timing(unittest.TestCase):
    b = call(2, 1, '-2 -1.9 -1.8')
    a = call(3, 2, '0 .3 .6 .7')

    def test_issue_inclusive_and_future_removed(self):
        later = call(4, 1, '.601 .7 .8')
        key = s['prefix'](self.a, [self.b, self.a, later])
        self.assertEqual(key[0], 3)
        short = call(3, 2, '0 .3 .6')
        self.assertEqual(key, s['prefix'](short, [self.b, short]))

    def test_competing_onset(self):
        for start in ('0', '.6'):
            self.assertIsInstance(s['prefix'](self.a, [self.b, self.a, call(4, 3, start)]), str)

    def test_previous_role_already_active(self):
        earlier = call(2, 1, '-2 -1 -.5')
        self.assertIsInstance(s['prefix'](self.a, [earlier, self.a]), str)

    def test_wait_boundaries(self):
        for t, n in [('.74999', 0), ('.75', 1), ('10.7', 1), ('10.7001', 0)]:
            target = call(4, 1, t)
            self.assertEqual(len(s['pairs']([self.a, target], s['Counter'](), False)), n)

    def test_no_skipping_same_role(self):
        rows = [self.a, call(4, 2, '1'), call(5, 1, '2')]
        self.assertFalse(s['pairs'](rows, s['Counter'](), False))

    def test_overlap_can_reuse_a_target(self):
        rows = [self.a, call(4, 3, '.1 .2 .3'), call(5, 1, '1')]
        self.assertEqual(len(s['pairs'](rows, s['Counter'](), True)), 2)
        self.assertEqual(len(s['pairs'](rows, s['Counter'](), False)), 1)


if __name__ == '__main__':
    unittest.main()
