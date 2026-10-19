"""SCRUM-26 tests for unit-safe, non-destructive annual indicator preparation.

Run: python 04_codigo/pruebas/test_prepare_normalized_indicators.py
"""
import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "limpieza/prepare_normalized_indicators.py"
spec = importlib.util.spec_from_file_location("prepare_normalized_indicators", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class UnitAndParsingTests(unittest.TestCase):
    def test_spanish_decimal_and_invalid_values(self):
        self.assertEqual(module.number("0,075000"), 0.075)
        self.assertEqual(module.number("1.234,50"), 1234.5)
        self.assertEqual(module.year_number("2024,000000"), 2024)
        with self.assertRaises(ValueError):
            module.number("-0,5")
        with self.assertRaises(ValueError):
            module.number("NaN")
        with self.assertRaises(ValueError):
            module.year_number("2024,5")

    def test_known_campus_aliases_are_explicit(self):
        self.assertEqual(module.ALIASES["ALCOY"], "ALCOI")
        self.assertEqual(module.ALIASES["VERA (VALENCIA)"], "VERA")
        self.assertNotIn("UNKNOWN", module.ALIASES)

    def test_conversion_preserves_original_value(self):
        name = "energia_total_kwh_m2"
        source = module.RAW / module.FAMILIES[name][0]
        rows, exceptions, findings = module.process_family(name, source.glob("*.csv"))
        self.assertEqual(len(rows), 21)
        self.assertEqual(exceptions, [])
        for row in rows:
            self.assertAlmostEqual(row["valor"], row["valor_origen"] * 1000)
            self.assertEqual(row["unidad_origen"], "MWh/m2")
            self.assertEqual(row["unidad_salida"], "kWh/m2")

    def test_all_six_families_and_source_zero_values(self):
        expected = {
            "energia_total_kwh_m2": 21,
            "energia_red_kwh_m2": 33,
            "renovable_kwh_trabajador": 19,
            "emisiones_indirectas_tco2e_trabajador": 24,
            "emisiones_directas_tco2e_trabajador": 33,
            "superficie_m2_trabajador": 30,
        }
        for name, count in expected.items():
            source = module.RAW / module.FAMILIES[name][0]
            rows, exceptions, findings = module.process_family(name, source.glob("*.csv"))
            self.assertEqual(len(rows), count, name)
            self.assertEqual(exceptions, [], name)
            self.assertEqual([f for f in findings if f["kind"] == "duplicate_candidate_key"], [], name)
        emissions = module.RAW / module.FAMILIES["emisiones_indirectas_tco2e_trabajador"][0]
        rows, _, _ = module.process_family("emisiones_indirectas_tco2e_trabajador", emissions.glob("*.csv"))
        self.assertEqual(sum(row["valor"] == 0 for row in rows), 19)

    def test_missing_year_not_filled(self):
        source = module.RAW / module.FAMILIES["superficie_m2_trabajador"][0]
        rows, _, _ = module.process_family("superficie_m2_trabajador", source.glob("*.csv"))
        self.assertNotIn(2020, {row["anio"] for row in rows})


if __name__ == "__main__":
    unittest.main()
