"""Regression checks for the non-destructive SCRUM-25 indicator audit.

Run: python 04_codigo/pruebas/test_other_families.py
"""
import importlib.util
import sys
import unittest
from pathlib import Path

AUDIT_DIR = Path(__file__).resolve().parents[1] / "auditoria"
sys.path.insert(0, str(AUDIT_DIR))
spec = importlib.util.spec_from_file_location(
    "audit_other_families", AUDIT_DIR / "audit_other_families.py"
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class IndicatorAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = module.audit_all()["families"]

    def test_all_six_families_present(self):
        self.assertEqual(set(self.result), set(module.FAMILIES))

    def test_known_reporting_coverage(self):
        self.assertEqual(self.result["renewable_energy_per_employee"]["record_count"], 19)
        self.assertEqual(self.result["built_area_per_employee"]["record_count"], 30)
        self.assertEqual(self.result["indirect_emissions_per_employee"]["first_observed_year"], 2018)
        self.assertEqual(self.result["total_energy_per_area"]["first_observed_year"], 2019)

    def test_area_missing_2020_reported_not_filled(self):
        area = self.result["built_area_per_employee"]
        missing = area["missing_year_campus_within_observed_span"]
        self.assertEqual({entry["campus"] for entry in missing if entry["year"] == 2020},
                         set(module.CAMPUSES))
        self.assertNotIn(2020, area["observed_years"])

    def test_zeros_preserved_as_observations(self):
        emissions = self.result["indirect_emissions_per_employee"]
        self.assertTrue(emissions["zero_observations"])
        self.assertEqual(emissions["record_count"], 24)

    def test_no_technical_parse_errors_in_current_sources(self):
        for name, family in self.result.items():
            self.assertEqual(family["issues"], [], name)
            self.assertEqual(family["candidate_key_duplicates"], [], name)


if __name__ == "__main__":
    unittest.main()
