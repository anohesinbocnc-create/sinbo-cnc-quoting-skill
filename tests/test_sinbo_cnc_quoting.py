"""Tests for scripts/sinbo_cnc_quoting.py — python -m unittest discover -s tests"""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import sinbo_cnc_quoting as sq  # noqa: E402


class TestBlank(unittest.TestCase):
    def test_blank_dims_and_mass(self):
        r = sq.blank(120, 80, 30, "al6061", 4.5)
        self.assertEqual(r["blank_lwh_mm"], [125.0, 85.0, 33.0])
        self.assertAlmostEqual(r["mass_kg"], 0.947, places=2)
        self.assertAlmostEqual(r["material_cost_per_part"], 4.26, places=1)

    def test_blank_no_price(self):
        r = sq.blank(100, 100, 10, "ss304")
        self.assertNotIn("material_cost_per_part", r)
        self.assertEqual(r["material"], "ss304")

    def test_unknown_material(self):
        with self.assertRaises(SystemExit):
            sq.blank(1, 1, 1, "unobtanium")


class TestTime(unittest.TestCase):
    def test_time_default_mrr(self):
        r = sq.time_est(120000, "al6061")
        self.assertAlmostEqual(r["roughing_minutes"], 4.8)

    def test_time_override(self):
        r = sq.time_est(100000, "al6061", 20)
        self.assertAlmostEqual(r["roughing_minutes"], 5.0)

    def test_steel_slower(self):
        self.assertGreater(sq.time_est(100000, "steel")["roughing_minutes"],
                           sq.time_est(100000, "al6061")["roughing_minutes"])


class TestCost(unittest.TestCase):
    def test_unit_cost(self):
        r = sq.unit_cost(1.8, 35, 30, 1.5, 10, 3, 35)
        self.assertAlmostEqual(r["machining_cost"], 17.5)
        self.assertAlmostEqual(r["setup_cost_per_part"], 4.5)
        self.assertAlmostEqual(r["cost_per_part"], 26.8)
        self.assertAlmostEqual(r["price_per_part"], 36.18)

    def test_breaks_setup_amortised(self):
        rows = sq.breaks(1.8, 35, 30, 1.5, 3, 35, [1, 100])
        self.assertEqual(len(rows), 2)
        self.assertGreater(rows[0]["price_per_part"], rows[1]["price_per_part"])
        self.assertAlmostEqual(rows[1]["cost_per_part"], 22.75)

    def test_qty_zero(self):
        with self.assertRaises(SystemExit):
            sq.unit_cost(0, 10, 30, 0, 0)


class TestCLI(unittest.TestCase):
    def test_cost_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sq.main(["cost", "--material-cost", "1.8", "--machining-min", "35",
                          "--rate", "30", "--setup-hours", "1.5", "--qty", "10",
                          "--finish", "3", "--margin", "35", "--json"])
        self.assertEqual(rc, 0)
        self.assertAlmostEqual(json.loads(buf.getvalue())["price_per_part"], 36.18)

    def test_breaks_cli(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sq.main(["breaks", "--machining-min", "35", "--rate", "30",
                          "--setup-hours", "1.5", "--qty", "1,10,100"])
        self.assertEqual(rc, 0)
        self.assertIn("100", buf.getvalue())

    def test_checklist(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sq.main(["checklist"])
        self.assertEqual(rc, 0)
        self.assertIn("STEP", buf.getvalue())


if __name__ == "__main__":
    unittest.main()