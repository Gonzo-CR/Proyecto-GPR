"""Regression tests for F3 UPV and campus master datasets.

Run: python 04_codigo/pruebas/test_build_master_datasets.py
"""
import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "integracion/build_master_datasets.py"
spec = importlib.util.spec_from_file_location("build_master_datasets", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class MasterDatasetTests(unittest.TestCase):
    def test_campus_missing_values_are_blank_and_zero_preserved(self):
        energy = [{"anio": "2020", "campus": "VERA", "energia_kwh": "100"}]
        indicators = {name: [] for name in module.INDICATORS}
        indicators["emisiones_indirectas_tco2e_trabajador"] = [
            {"anio": "2020", "campus": "VERA", "valor": "0.0"}
        ]
        rows = module.build_campus(energy, indicators)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["emisiones_indirectas_tco2e_trabajador"], 0.0)
        self.assertEqual(rows[0]["superficie_m2_trabajador"], "")

    def test_upv_scenarios_and_difference(self):
        campus = [{"anio": 2020, "campus": "VERA", "energia_anual_kwh": 200.0},
                  {"anio": 2020, "campus": "ALCOI", "energia_anual_kwh": 100.0}]
        scenarios = [
            {"anio": "2020", "escenario_alineacion": "inicio", "curso_academico": "2020-21",
             "energia_upv_kwh": "300.0", "matriculas": "10",
             "kwh_por_matricula": "30.0", "comparacion_comun": "True"},
            {"anio": "2020", "escenario_alineacion": "fin", "curso_academico": "2019-20",
             "energia_upv_kwh": "300.0", "matriculas": "20",
             "kwh_por_matricula": "15.0", "comparacion_comun": "True"},
        ]
        rows = module.build_upv(campus, scenarios)
        self.assertEqual(rows[0]["energia_upv_kwh"], 300.0)
        self.assertEqual(rows[0]["diferencia_kwh_por_matricula_fin_menos_inicio"], -15.0)
        self.assertAlmostEqual(rows[0]["diferencia_relativa_pct_fin_vs_inicio"], -50.0)

    def test_reject_duplicated_campus_year(self):
        energy = [{"anio": "2020", "campus": "VERA", "energia_kwh": "100"}] * 2
        with self.assertRaises(ValueError):
            module.build_campus(energy, {name: [] for name in module.INDICATORS})

    def test_current_input_coverage(self):
        paths = [module.ENERGY_FILE, module.SENS_FILE, module.IND_AUDIT,
                 module.ENERGY_AUDIT, module.SENS_AUDIT]
        if not all(path.exists() for path in paths):
            self.skipTest("Generate prerequisite intermediate outputs first")
        module.validate_reports()
        indicators = {name: module.load_csv(module.IND_DIR / f"{name}.csv")
                      for name in module.INDICATORS}
        campus = module.build_campus(module.load_csv(module.ENERGY_FILE), indicators)
        upv = module.build_upv(campus, module.load_csv(module.SENS_FILE))
        self.assertEqual(len(campus), 33)
        self.assertEqual(len(upv), 11)
        self.assertEqual([row["anio"] for row in upv if row["comparacion_comun"]],
                         list(range(2016, 2025)))
        self.assertEqual(sum(row["renovable_kwh_trabajador"] != "" for row in campus), 19)
        self.assertEqual(sum(row["superficie_m2_trabajador"] != "" for row in campus), 30)
        self.assertEqual(sum(row["emisiones_indirectas_tco2e_trabajador"] == 0.0
                             for row in campus), 19)


if __name__ == "__main__":
    unittest.main()
