"""Synthetic T-853 recorder selection checks. Run beside the two replay files."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest


def load(name):
    spec = spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class RecorderRanking(unittest.TestCase):
    def check_winner(self, identities, expected):
        primary, independent = {}, {}
        for tag, ids in identities.items():
            primary[tag], independent[tag] = [], []
            for i, identity in enumerate(ids, 2):
                rec = {"IDN": str(identity), "REC": tag + "_001"}
                gaps = (900000, 950000, 940000, 920000)
                wearer = identity > 0  # Both input readers flag 9999 as focal.
                primary[tag].append((i, rec, list(gaps), wearer))
                independent[tag].append((i, rec, wearer, gaps))
        with self.subTest(replay="primary"):
            self.assertEqual(load("pulse_range").select_tag(sorted(primary), primary), expected)
        with self.subTest(replay="independent"):
            self.assertEqual(load("pulse_range_check").choose_receiver(independent), expected)

    def test_unknowns_cannot_outvote_known_wearers(self):
        # Counting all focal rows would elect a by three votes to two.
        self.check_winner({"sw001a": [11, 9999, 9999], "sw001b": [22, 22]}, "sw001b")

    def test_tie_after_excluding_unknowns(self):
        # Reverse insertion order to expose an accidental first-seen tie break.
        self.check_winner({"sw001b": [22, 9999], "sw001a": [11]}, "sw001a")


if __name__ == "__main__":
    unittest.main()
