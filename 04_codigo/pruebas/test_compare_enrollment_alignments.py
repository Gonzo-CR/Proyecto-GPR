"""F3 regression tests for the two enrollment alignment scenarios.

Run: python 04_codigo/pruebas/test_compare_enrollment_alignments.py
"""
import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "integracion/compare_enrollment_alignments.py"
spec = importlib.util.spec_from_file_location("compare_enrollment_alignments", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class AlignmentTests(unittest.TestCase):
    def test_course_year_parsing(self):
        self.assertEqual(module.course_years("2019-20"), (2019, 2020))
        self.assertEqual(module.course_years("2024-25"), (2024, 2025))
        with self.assertRaises(ValueError):
            module.course_years("2020-22")

    def test_scenarios_and_shared_year(self):
        rows, common = module.make_scenarios(
            {2019: 1000.0, 2020: 900.0, 2021: 800.0},
            {"2019-20": 10, "2020-21": 20},
        )
        self.assertEqual(common, [2020])
        lookup = {(r["anio"], r["escenario_alineacion"]): r for r in rows}
        self.assertEqual(lookup[(2020, "inicio")]["curso_academico"], "2020-21")
        self.assertEqual(lookup[(2020, "fin")]["curso_academico"], "2019-20")
        self.assertEqual(lookup[(2020, "inicio")]["kwh_por_matricula"], 45.0)
        self.assertEqual(lookup[(2020, "fin")]["kwh_por_matricula"], 90.0)
        self.assertEqual(lookup[(2019, "fin")]["kwh_por_matricula"], "")

    def test_no_division_by_zero(self):
        rows, _ = module.make_scenarios({2020: 100.0}, {"2020-21": 0})
        self.assertEqual(rows[0]["kwh_por_matricula"], "")

    def test_energy_key_duplicates_rejected(self):
        rows = [{"anio": "2020", "campus": "VERA", "energia_kwh": "100"},
                {"anio": "2020", "campus": "VERA", "energia_kwh": "200"}]
        with self.assertRaises(ValueError):
            module.energy_totals(rows)

    def test_current_coverage_and_student_totals(self):
        enrollments = module.enrollment_totals(module.load_csv(module.STUDENTS)) if module.STUDENTS.exists() else None
        if enrollments is None:
            self.skipTest("Run prepare_students.py to generate intermediate CSV")
        self.assertEqual(len(enrollments), 10)
        self.assertEqual(set(enrollments), {
            f"{year}-{str(year + 1)[-2:]}" for year in range(2015, 2025)
        })
        if module.ENERGY.exists():
            energy = module.energy_totals(module.load_csv(module.ENERGY))
            rows, common = module.make_scenarios(energy, enrollments)
            self.assertEqual(common, list(range(2016, 2025)))
            self.assertEqual(len(rows), 22)


if __name__ == "__main__":
    unittest.main()
