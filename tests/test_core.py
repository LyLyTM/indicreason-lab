import unittest
from fractions import Fraction as F
from indicreason_lab.core import (census, internal_consistency, leader_gaps,
                                  standard_errors, mcnemar_z_bounds,
                                  mean_bounds, tier_pigeonhole,
                                  closing_remaining_gap, LEADERS)


class TestIndicReason(unittest.TestCase):
    def test_census(self):
        c = census()
        self.assertEqual(c["total_pairs"], 69420)
        self.assertEqual(c["indic_pairs"], 65949)
        self.assertEqual(c["answers_18_models"], 1249560)
        self.assertEqual(c["answers_both_modes"], 2499120)

    def test_consistency_exact(self):
        r = internal_consistency()
        self.assertEqual(r["differential_gain"], F(93, 10))
        self.assertEqual(r["differential_gain"], r["gap_reduction"])
        self.assertAlmostEqual(float(r["gain_ratio"]), 2.453, places=3)
        self.assertAlmostEqual(float(r["gap_remaining_frac"]), 0.5027, places=4)

    def test_leader_gaps(self):
        g = leader_gaps()
        self.assertEqual(g["gaps"], [F(73, 10), F(18, 10), F(5, 10)])
        self.assertEqual(g["span"], F(96, 10))
        self.assertEqual(g["error_ratio_last_first"], F(164, 100))
        self.assertAlmostEqual(float(g["odds_ratio_first_last"]), 1.849, places=3)
        self.assertAlmostEqual(float(g["odds_ratio_open_pair"]), 1.028, places=3)

    def test_se_clustering(self):
        se = standard_errors(F(85))
        self.assertAlmostEqual(se[65949], 0.139, places=3)
        self.assertAlmostEqual(se[3471], 0.606, places=3)
        self.assertAlmostEqual(se[19], 8.192, places=3)

    def test_open_pair_significance_undecidable(self):
        lo, hi = mcnemar_z_bounds(F(759, 10), F(754, 10), 65949)
        self.assertAlmostEqual(lo, 1.84, places=2)
        self.assertAlmostEqual(hi, 18.16, places=2)
        # clustered by unique question, worst case collapses
        lo_q, _ = mcnemar_z_bounds(F(759, 10), F(754, 10), 3471)
        self.assertLess(lo_q, 0.5)

    def test_leader_gap_decisive(self):
        lo, _ = mcnemar_z_bounds(F(85), F(777, 10), 3471)
        self.assertGreater(lo, 5)

    def test_mean_bounds(self):
        b = mean_bounds()
        self.assertEqual(b["i0_max"], F(749, 10))
        self.assertEqual(b["i1_max"], F(906, 10))
        self.assertEqual(b["e0_max"], F(936, 10))

    def test_tiers(self):
        t = tier_pigeonhole()
        self.assertEqual(t, {"min_largest": 7, "max_smallest": 6})

    def test_closing_toy(self):
        self.assertAlmostEqual(float(closing_remaining_gap()), 1.011, places=3)

    def test_denominator_forensics(self):
        # 85.0% of 65,949 is not an integer count
        self.assertNotEqual((F(85, 100) * 65949).denominator, 1)
        # 0.5 pt over the Indic pool is ~330 items, ~17.4 per language
        self.assertAlmostEqual(float(F(5, 1000) * 65949), 329.745, places=3)


if __name__ == "__main__":
    unittest.main()
