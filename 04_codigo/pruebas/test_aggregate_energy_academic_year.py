"""Regression tests for September-August UPV energy aggregation."""
import importlib.util
from pathlib import Path
import unittest

PATH = Path(__file__).resolve().parents[1] / "integracion/aggregate_energy_academic_year.py"
spec = importlib.util.spec_from_file_location("academic_energy", PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class AcademicYearTests(unittest.TestCase):
    def setUp(self):
        self.energy = [
            {"anio": str(y), "mes": str(m), "energia_kwh": str(m)}
            for y, months in ((2020, range(9, 13)), (2021, range(1, 9)))
            for m in months
        ]
        self.enrollments = [{"curso_inicio": "2020-21", "matriculas_inicio": "10",
                             "kwh_por_matricula_inicio": "999"}]

    def test_months(self):
        self.assertEqual(module.course_months("2020-21"),
                         [(2020, m) for m in range(9, 13)] +
                         [(2021, m) for m in range(1, 9)])

    def test_total_and_ratio(self):
        row = module.aggregate(self.energy, self.enrollments)[0]
        self.assertEqual(float(row["energia_upv_kwh"]), 78)
        self.assertEqual(float(row["kwh_por_matricula"]), 7.8)
        self.assertEqual(row["meses_energia"], 12)

    def test_missing_month_rejected(self):
        with self.assertRaisesRegex(ValueError, "Missing months"):
            module.aggregate(self.energy[:-1], self.enrollments)

    def test_duplicate_month_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            module.aggregate(self.energy + [self.energy[0]], self.enrollments)

    def test_invalid_course_and_denominator(self):
        with self.assertRaises(ValueError):
            module.course_months("2020-22")
        with self.assertRaises(ValueError):
            module.aggregate(self.energy, [{"curso_inicio": "2020-21",
                                            "matriculas_inicio": "0"}])


if __name__ == "__main__":
    unittest.main()
