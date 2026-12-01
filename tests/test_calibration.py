import unittest

from experiments.calibrate import combinatorics, lattice, number_theory


class CalibrationTests(unittest.TestCase):
    def test_scalar_multiples_are_deduplicated(self):
        result = number_theory()
        self.assertEqual(result["generated"], 128)
        self.assertEqual(len(result["candidates"]), 120)
        self.assertEqual(result["holdout_cases"], 198)

    def test_combinatorics_counts_empty_subset_and_last_layer(self):
        result = combinatorics()
        self.assertEqual(result["subsets_enumerated"], 8191)
        self.assertEqual(result["discovery_cases"] + result["holdout_cases"], 13)

    def test_lattice_includes_zero_and_signed_vectors(self):
        result = lattice()
        self.assertEqual(result["discovery_cases"], 81)
        self.assertEqual(result["holdout_cases"], 6480)
        row = next(row for row in result["candidates"] if row["candidate"] == (-1, 2))
        self.assertEqual(row["counterexample"], (0, 0, 0, 0))
