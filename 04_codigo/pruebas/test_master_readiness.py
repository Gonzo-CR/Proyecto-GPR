"""Focused regression tests for SCRUM-25 audit helpers.

Run: python 04_codigo/pruebas/test_master_readiness.py
"""
from pathlib import Path
import importlib.util
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "auditoria/audit_master_readiness.py"
spec = importlib.util.spec_from_file_location("audit_master_readiness", SCRIPT)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


class ParserTests(unittest.TestCase):
    def test_spanish_decimal(self):
        self.assertEqual(audit.decimal_number("34890558,000000"), 34890558.0)
        self.assertEqual(audit.decimal_number("0,072000"), 0.072)
        self.assertEqual(audit.decimal_number("1.234,50"), 1234.5)

    def test_numeric_year_and_month(self):
        self.assertEqual(audit.integer_number("2024,000000"), 2024)
        self.assertEqual(audit.integer_number("12,000000"), 12)
        with self.assertRaises(ValueError):
            audit.integer_number("1,500000")

    def test_campus_mapping_does_not_guess(self):
        self.assertEqual(audit.campus_name("ALCOI"), "ALCOI")
        self.assertEqual(audit.campus_name("Alcoy"), "ALCOI")
        self.assertEqual(audit.campus_name("Gandía"), "GANDIA")
        self.assertEqual(audit.campus_name("Vera (Valencia)"), "VERA")
        self.assertIsNone(audit.campus_name("UNKNOWN CAMPUS"))


class RealDatasetAuditTests(unittest.TestCase):
    def test_energy_coverage_and_reconciliation(self):
        report = audit.audit()
        expected = {"monthly_upv": 132, "monthly_campus": 396,
                    "annual_upv": 11, "annual_campus": 33}
        for name, count in expected.items():
            family = report["energy_families"][name]
            self.assertEqual(family["record_count"], count, name)
            self.assertEqual(family["issues"], [], name)
            self.assertEqual(family["duplicate_keys"], [], name)

        self.assertEqual([row["year"] for row in report["energy_year_coverage"]],
                         list(range(2015, 2026)))
        for row in report["energy_year_coverage"]:
            self.assertEqual(row["monthly_upv_rows"], 12)
            self.assertEqual(row["monthly_campus_rows"], 36)
            self.assertEqual(row["annual_upv_rows"], 1)
            self.assertEqual(row["annual_campus_rows"], 3)
        for row in report["energy_annual_reconciliation"]:
            self.assertTrue(row["match_within_1_kwh"], row)


if __name__ == "__main__":
    unittest.main()
