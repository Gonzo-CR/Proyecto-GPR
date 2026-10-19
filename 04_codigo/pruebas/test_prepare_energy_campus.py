"""SCRUM-26: regression tests for campus-energy preparation.

Run: python 04_codigo/pruebas/test_prepare_energy_campus.py
"""
import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "limpieza/prepare_energy_campus.py"
spec = importlib.util.spec_from_file_location("prepare_energy_campus", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TransformTests(unittest.TestCase):
    def test_decimal_and_integer_parsing(self):
        self.assertEqual(module.parse_number("1.234,50"), 1234.5)
        self.assertEqual(module.parse_int("2024,000000"), 2024)
        with self.assertRaises(ValueError):
            module.parse_int("5,250000")
        with self.assertRaises(ValueError):
            module.parse_number("-1,000000")

    def test_aggregation_does_not_remove_monthly_rows(self):
        rows = [
            {"anio": 2024, "mes": 1, "campus": "VERA", "energia_kwh": 10.0},
            {"anio": 2024, "mes": 2, "campus": "VERA", "energia_kwh": 25.0},
        ]
        annual, duplicate_keys = module.summarise_monthly(rows)
        self.assertEqual(annual, [{"anio": 2024, "campus": "VERA", "energia_kwh": 35.0}])
        self.assertEqual(duplicate_keys, [])

    def test_duplicate_candidate_key_is_reported(self):
        row = {"anio": 2024, "mes": 1, "campus": "VERA", "energia_kwh": 10.0}
        _, duplicates = module.summarise_monthly([row, row.copy()])
        self.assertEqual(duplicates, [(2024, 1, "VERA")])

    def test_mismatched_annual_sources_are_reported(self):
        annual = [{"anio": 2024, "campus": "VERA", "energia_kwh": 30.0}]
        findings = module.compare_annual(annual, {(2024, "VERA"): 40.0})
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["valor_anual_origen_kwh"], 40.0)

    def test_existing_energy_csvs(self):
        monthly, issues = module.load_monthly(module.SOURCE.glob("*.csv"))
        self.assertEqual(len(monthly), 396)
        self.assertEqual(issues, [])
        annual, duplicates = module.summarise_monthly(monthly)
        self.assertEqual(len(annual), 33)
        self.assertEqual(duplicates, [])
        reference, ref_issues = module.annual_reference(module.ANNUAL_SOURCE.glob("*.csv"))
        self.assertEqual(ref_issues, [])
        self.assertEqual(module.compare_annual(annual, reference), [])


if __name__ == "__main__":
    unittest.main()
