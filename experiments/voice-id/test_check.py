import runpy
import unittest
from pathlib import Path

c = runpy.run_path(str(Path(__file__).with_name("check.py")))


class Independent(unittest.TestCase):
    def test_steps(self):
        dp = c["dp"]
        self.assertEqual(dp([(2, 5, 10, 10), (4, 1, 3, 1)]), 1)
        # The shared corrected value 4 lies in (2,7.5); reversing both targets conflicts.
        self.assertEqual(dp([(2, 5, 10, 5), (2, 1, 3, 3)]), 2)
        self.assertEqual(dp([(2, 5, 10, 10), (2, 1, 3, 1)]), 1)
        self.assertEqual(dp([(2, 5, 10, 10), (2, 9, 13, 9)]), 2)
        self.assertEqual(dp([(2, 8, 8, 8)]), 0)

    def test_labels(self):
        self.assertEqual(c["choose"](110000, 230000, 130000), ("A", "A"))
        self.assertEqual(c["choose"](110000, 230000, 170000), ("=", "-"))
        self.assertEqual(c["choose"](110000, 230000, 170001), ("B", "-"))


if __name__ == "__main__":
    unittest.main()
