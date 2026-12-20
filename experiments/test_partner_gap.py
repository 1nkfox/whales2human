"""Small synthetic landmark and censoring tests. No external data needed."""
import math
import unittest
from partner_gap import Call, gaps


def call(i, role, start, gap=.2, duration=None):
    return Call(i, role, start, gap if duration is None else duration, gap)


class ForecastTests(unittest.TestCase):
    def setUp(self):
        self.h = [call(1, 1, 0, .10), call(2, 2, 1, .40), call(3, 1, 2, .20)]

    def cue(self, *future):
        return list(gaps(self.h + list(future)))[2]

    def test_three_losses_on_one_target(self):
        status, (errors, ids, _) = self.cue(call(4, 2, 3, .40))
        self.assertEqual(status, "scored")
        self.assertEqual(ids, (1, 2, 3, 4))
        self.assertAlmostEqual(errors[0], 0)
        self.assertAlmostEqual(errors[1], math.log(2) / 2)
        self.assertAlmostEqual(errors[2], math.log(2))

    def test_no_forecast_after_recipient_has_started(self):
        self.assertEqual(self.cue(call(4, 2, 2.20))[0], "next start by landmark")
        self.assertEqual(self.cue(call(4, 2, 2.10))[0], "next start by landmark")

    def test_censor_but_do_not_claim_silence(self):
        self.assertEqual(self.cue()[0], "issued: record ends")
        self.assertEqual(self.cue(call(4, 2, 7.201))[0], "issued: beyond five seconds")
        self.assertEqual(self.cue(call(4, 2, 7.20))[0], "scored")

    def test_cannot_jump_over_intervening_role_or_ambiguous_return(self):
        self.assertEqual(self.cue(call(4, 3, 3), call(5, 2, 4))[0], "issued: different role")
        self.assertEqual(self.cue(call(4, 2, 3), call(5, 1, 3))[0], "issued: ambiguous return")
        self.assertEqual(self.cue(call(4, 2, 3, 0))[0], "issued: ambiguous return")

    def test_late_caller_coda_end_cannot_leak_into_forecast(self):
        first = self.cue(call(4, 2, 3))
        self.h[2] = call(3, 1, 2, .20, 20)
        self.assertEqual(first, self.cue(call(4, 2, 3)))

    def test_incomplete_history_excluded(self):
        self.h[1] = call(2, 2, 1, .40, 1.1)
        self.assertEqual(self.cue(call(4, 2, 3))[0], "history incomplete or overlapping")


if __name__ == "__main__":
    unittest.main()
