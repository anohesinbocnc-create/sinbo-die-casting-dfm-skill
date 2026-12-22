"""Tests for scripts/sinbo_diecasting_dfm.py — python -m unittest discover -s tests"""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import sinbo_diecasting_dfm as sdc  # noqa: E402


class TestWall(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(sdc.wall_check("al", 2.5)["verdict"], "ok")

    def test_thin(self):
        self.assertEqual(sdc.wall_check("al", 0.5)["verdict"], "thin")

    def test_thick_zn(self):
        self.assertEqual(sdc.wall_check("zn", 3.0)["verdict"], "thick")


class TestDraftFillet(unittest.TestCase):
    def test_draft_shallow_inside(self):
        self.assertEqual(sdc.draft_check(25, "inside", "al")["recommended_draft_deg"], 2.5)

    def test_draft_deep_inside(self):
        self.assertEqual(sdc.draft_check(30, "inside", "al")["recommended_draft_deg"], 3.0)

    def test_draft_outside_zn(self):
        self.assertEqual(sdc.draft_check(25, "outside", "zn")["recommended_draft_deg"], 1.0)

    def test_fillet_ok(self):
        self.assertEqual(sdc.fillet_check(2.5, 1.25)["verdict"], "ok")

    def test_fillet_too_sharp(self):
        self.assertEqual(sdc.fillet_check(2.5, 0.5)["verdict"], "too sharp")


class TestRibBoss(unittest.TestCase):
    def test_rib_ok(self):
        self.assertEqual(sdc.rib_check(2.5, 1.5)["warnings"], [])

    def test_rib_too_thick(self):
        self.assertTrue(sdc.rib_check(2.5, 2.4)["warnings"])

    def test_rib_too_tall(self):
        r = sdc.rib_check(2.5, 1.5, height=8)
        self.assertTrue(any("height" in w for w in r["warnings"]))

    def test_boss_ok(self):
        self.assertEqual(sdc.boss_check(2.5, 1.5)["warnings"], [])

    def test_boss_too_thick(self):
        self.assertTrue(sdc.boss_check(2.5, 2.4)["warnings"])


class TestHoleTolerance(unittest.TestCase):
    def test_hole_ok(self):
        self.assertEqual(sdc.hole_check(4, 6, "al")["verdict"], "ok")

    def test_hole_caution(self):
        self.assertEqual(sdc.hole_check(4, 12, "al")["verdict"], "caution")

    def test_hole_too_deep(self):
        self.assertEqual(sdc.hole_check(4, 16, "al")["verdict"], "too deep")

    def test_hole_too_small(self):
        r = sdc.hole_check(1.5, 1.5, "al")
        self.assertEqual(r["verdict"], "too small")

    def test_tolerance(self):
        self.assertEqual(sdc.casting_tolerance(25)["deviation"], 0.15)
        self.assertEqual(sdc.casting_tolerance(100)["deviation"], 0.25)
        self.assertEqual(sdc.casting_tolerance(300)["deviation"], 0.40)
        self.assertEqual(sdc.casting_tolerance(500)["deviation"], 0.60)


class TestCLI(unittest.TestCase):
    def test_wall_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sdc.main(["wall", "--material", "al", "--thickness", "2.5", "--json"])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(buf.getvalue())["verdict"], "ok")

    def test_checklist(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sdc.main(["checklist"])
        self.assertEqual(rc, 0)
        self.assertIn("DC-01", buf.getvalue())


if __name__ == "__main__":
    unittest.main()