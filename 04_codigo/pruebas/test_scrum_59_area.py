"""SCRUM-59 regression checks: no academic-year crosswalks or mixed energy types."""
import csv
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "04_codigo/indicadores/analyze_energy_by_area.py"
spec = importlib.util.spec_from_file_location("scrum59", SRC)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def sample():
    return [
        {"anio": str(y), "campus": campus, "energia_anual_kwh": "1000000",
         "energia_total_kwh_m2": "75" if campus != "VERA" or y != 2025 else "7.3",
         "energia_red_kwh_m2": "50" if campus != "VERA" or y != 2025 else "58.8"}
        for y in range(2019, 2026) for campus in module.CAMPUSES
    ]


class AreaAnalysisTests(unittest.TestCase):
    def test_only_calendar_years_and_separate_2025(self):
        main, review = module.analyze(sample())
        self.assertEqual(len(main), 18)
        self.assertEqual(len(review), 3)
        self.assertEqual({r["anio_natural"] for r in main}, set(range(2019, 2025)))
        self.assertEqual({r["anio_natural"] for r in review}, {2025})
        self.assertTrue(all(r["compatibilidad_absoluto_total"] == "no_verificada" for r in main))
        self.assertEqual({r["incluir_en_tendencia_principal"] for r in review}, {"no"})

    def test_vera_anomaly_not_overwritten(self):
        _, review = module.analyze(sample())
        vera = next(r for r in review if r["campus"] == "VERA")
        self.assertEqual(vera["energia_total_kwh_m2"], "7.30")
        self.assertEqual(vera["energia_red_kwh_m2"], "58.80")
        self.assertEqual(vera["alerta_calidad"], "total_inferior_a_red_revision_obligatoria")

    def test_gandia_small_rounding_anomaly(self):
        rows = sample()
        gandia = next(x for x in rows if x["anio"] == "2020" and x["campus"] == "GANDIA")
        gandia["energia_total_kwh_m2"], gandia["energia_red_kwh_m2"] = "34", "34.08"
        main, _ = module.analyze(rows)
        row = next(x for x in main if x["anio_natural"] == 2020 and x["campus"] == "GANDIA")
        self.assertEqual(row["alerta_calidad"], "ligera_diferencia_posible_redondeo_revisar")

    def test_duplicate_or_missing_campus_year_fails(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            module.analyze(sample() + [sample()[0]])
        with self.assertRaisesRegex(ValueError, "Missing campus"):
            module.analyze(sample()[:-1])

    def test_real_data_and_no_academic_year_inputs(self):
        with module.SOURCE.open(encoding="utf-8-sig", newline="") as stream:
            main, review = module.analyze(csv.DictReader(stream))
        self.assertEqual(len(main), 18)
        self.assertEqual(len(review), 3)
        self.assertEqual(next(r for r in review if r["campus"] == "VERA")["energia_total_kwh_m2"], "7.30")
        self.assertTrue(any(r["alerta_calidad"] for r in main))
        self.assertNotIn("curso_academico", module.MAIN_FIELDS)
        self.assertNotIn("matriculas", module.MAIN_FIELDS)


if __name__ == "__main__":
    unittest.main()
