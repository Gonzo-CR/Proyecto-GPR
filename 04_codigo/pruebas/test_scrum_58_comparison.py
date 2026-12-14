"""SCRUM-58 unit tests; run with python 04_codigo/pruebas/test_scrum_58_comparison.py."""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "04_codigo/indicadores/analyze_absolute_normalized.py"
spec = importlib.util.spec_from_file_location("scrum58", SOURCE)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def row(course, energy, matriculas):
    from decimal import Decimal
    return {"curso_academico": course, "energia_upv_kwh": str(energy),
            "matriculas": str(matriculas),
            "kwh_por_matricula": str(Decimal(energy) / Decimal(matriculas)),
            "meses_energia": "12", "criterio_temporal": "septiembre-agosto"}


class ComparisonTests(unittest.TestCase):
    def test_index_and_changes(self):
        _, table = module.analyze([row("2020-21", 1000, 10), row("2021-22", 1200, 20)])
        self.assertEqual(table[0]["indice_energia_base_100"], "100.00")
        self.assertEqual(table[1]["indice_energia_base_100"], "120.00")
        self.assertEqual(table[1]["indice_matriculas_base_100"], "200.00")
        self.assertEqual(table[1]["indice_kwh_por_matricula_base_100"], "60.00")
        self.assertEqual(table[1]["variacion_kwh_por_matricula_anual_pct"], "-40.00")

    def test_invalid_and_missing_years(self):
        with self.assertRaises(ValueError):
            module.analyze([row("2020-21", 1000, 10)])
        with self.assertRaisesRegex(ValueError, "consecutive"):
            module.analyze([row("2020-21", 1000, 10), row("2022-23", 1000, 10)])
        with self.assertRaisesRegex(ValueError, "Stored KPI"):
            rows = [row("2020-21", 1000, 10), row("2021-22", 1000, 10)]
            rows[1]["kwh_por_matricula"] = "999"
            module.analyze(rows)

    def test_temporal_coverage(self):
        rows = [row("2020-21", 1000, 10), row("2021-22", 1000, 10)]
        rows[1]["meses_energia"] = "11"
        with self.assertRaisesRegex(ValueError, "Not 12"):
            module.analyze(rows)

    def test_current_data_regression(self):
        with module.SOURCE.open(encoding="utf-8-sig", newline="") as handle:
            import csv
            data = list(csv.DictReader(handle))
        records, table = module.analyze(data)
        self.assertEqual(len(records), 10)
        self.assertEqual(records[0]["course"], "2015-16")
        self.assertEqual(records[-1]["course"], "2024-25")
        self.assertEqual(table[-1]["energia_upv_gwh"], "47.047")
        self.assertEqual(table[-1]["kwh_por_matricula"], "1523.74")
        self.assertEqual(table[-1]["indice_energia_base_100"], "106.86")
        self.assertEqual(table[-1]["indice_matriculas_base_100"], "133.00")
        self.assertEqual(table[-1]["indice_kwh_por_matricula_base_100"], "80.35")


if __name__ == "__main__":
    unittest.main()
