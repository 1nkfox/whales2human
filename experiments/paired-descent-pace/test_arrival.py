"""Synthetic receiver checks and a minimal usage example. No archive inputs."""

import sys
import unittest
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from arrival import assess, corroborate, event_order, locate


class TimingTest(unittest.TestCase):
    def test_endpoint_stress(self):
        # A known path should survive even at the signed clock and path limits.
        grid = product(
            "AB",
            (-5000.0, 0.0, 10.0),
            (-50.0, 0.0, 50.0),
            (0.1, 0.6, 1.0),
            (-0.02, 0.0, 0.02),
            (10000.0, 50000.0),
        )
        for tag, base, drift, travel, error, start in grid:
            direction = 1 if tag == "A" else -1
            train = [
                (t + base + (t - start) * drift * 1e-6 + error - direction * travel, t, 0.1)
                for t in (start, start + 0.7, start + 1.55)
            ]
            earlier = [
                (t + base + (t - start) * drift * 1e-6 + error - direction, t)
                for t in (250, 500, 3500, 6000, start - 300)
            ]
            for fit in (assess(train, earlier), assess(train, earlier, clock=(base, base))):
                self.assertIn(tag, fit.paths)
                self.assertIn(fit.first, (tag, "?"))

    def test_closed_events(self):
        self.assertEqual(event_order([5, 6], [7, 9]), "before")
        self.assertEqual(event_order([5, 6], [6, 9]), "touch")
        self.assertEqual(event_order([5, 6], [2, 4]), "after")
        with self.assertRaises(ValueError):
            event_order([6, 5], [2, 4])

    def test_independent_clock(self):
        # The B instrument starts 10 s later, with ±2 ms calibration error.
        cue = [(20.0, 10.08, 0.04), (20.5, 10.58, 0.04)]
        self.assertEqual(assess(cue).first, "?")
        self.assertEqual(assess(cue).paths, "AB")
        fit = assess(cue, clock=(9.998, 10.002))
        self.assertEqual((fit.first, fit.paths), ("A", "A"))
        self.assertAlmostEqual(fit.delay[0], 0.057975)
        reverse = [(b, a, z) for a, b, z in cue]
        self.assertEqual(assess(reverse, clock=(-10.002, -9.998)).first, "B")
        self.assertEqual(assess(cue, clock=(9.9, 10.0)).first, "?")
        self.assertEqual(assess(cue, clock=(10.0, 10.0), error=0.1).first, "?")

    def test_guards(self):
        cue = [(10000.0, 10000.25, 0.1)]
        refs = [(100.0, 100.9), (200.0, 199.1)]
        self.assertEqual(assess(cue, refs, ppm=0).first, "A")
        self.assertEqual(assess(cue, refs).first, "?")
        self.assertEqual(assess(cue, refs + [(50.0, 70.0)]).first, "conflict")
        self.assertEqual(assess(cue, clock=(0, 0), cap=0.08).paths, "-")
        for bad in [(10000.0, 9000.0), (20.0, 10001.0), (10.0, float("nan"))]:
            with self.assertRaises(ValueError):
                assess(cue, [bad])
        # Each mark permits a left-to-right solution in isolation, but no common offset does.
        self.assertEqual(assess([(1.0, 1.0, 0.9), (2.0, 2.5, 0.9)]).paths, "-")
        self.assertEqual(assess([(1.0, 1.125, 0.0)], clock=(0, 0), error=0.125).first, "?")

    def test_placements(self):
        q = [0.5, 0.8, 1.4]
        t = [1.0, 1.3, 1.9, 2.0, 2.3, 2.301, 2.9]
        self.assertEqual(locate(q, t, [False] * 7), [(1.0, False), (2.0, True)])
        self.assertEqual(locate(q, t[:3], [False, True, False]), [(1.0, True)])
        self.assertEqual(locate(q, t[1:3], [False] * 2), [])
        with self.assertRaises(ValueError):
            locate([0.5, 0.503], t, [False] * 7)

    def test_context_cannot_hide_an_alternative(self):
        earlier = [("A", 1.0, False)]
        hits = [("A", 10.0, True), ("A", 10.008, False), ("B", 10.008, False)]
        self.assertEqual(corroborate(hits, earlier, 9.008), [("A", 10.008, True)])
        self.assertEqual(corroborate(hits[1:], earlier, 9.008), [("A", 10.008, False)])
        self.assertEqual(corroborate(hits, [], 9.008), [])
        self.assertEqual(locate([0.2, 0.3], [55.0, 55.102], [False, False]), [(55.0, False)])


if __name__ == "__main__":
    unittest.main()
