"""Tests for traceable September-August UPV energy aggregation."""
import importlib.util
from decimal import Decimal
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
PATH = ROOT / "04_codigo/integracion/aggregate_energy_academic_year.py"
spec = importlib.util.spec_from_file_location("academic_energy", PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class AcademicYearTests(unittest.TestCase):
    def setUp(self):
        self.energy = [
            {"anio": str(y), "mes": str(m), "energia_kwh": str(m),
             "archivo_origen": f"energia_{y}.csv"}
            for y, months in ((2020, range(9, 13)), (2021, range(1, 9)))
            for m in months
        ]
        self.students = [
            {"curso_academico": "2020-21", "matriculas": "4"},
            {"curso_academico": "2020-21", "matriculas": "6"},
        ]

    def test_course_months_and_order(self):
        self.assertEqual(module.course_months("2020-21"),
                         [(2020, m) for m in range(9, 13)]
                         + [(2021, m) for m in range(1, 9)])

    def test_total_ratio_and_complete_audit(self):
        summary, detail = module.aggregate(self.energy, self.students)
        self.assertEqual(len(summary), 1)
        self.assertEqual(summary[0]["energia_upv_kwh"], "78")
        self.assertEqual(summary[0]["matriculas"], 10)
        self.assertEqual(Decimal(summary[0]["kwh_por_matricula"]), Decimal("7.8"))
        self.assertEqual(len(detail), 12)
        self.assertEqual(detail[0]["archivo_origen"], "energia_2020.csv")
        self.assertEqual(detail[-1]["archivo_origen"], "energia_2021.csv")
        self.assertEqual(detail[-1]["energia_acumulada_kwh"], summary[0]["energia_upv_kwh"])
        self.assertEqual([d["orden_mes"] for d in detail], list(range(1, 13)))
        self.assertEqual([d["bloque"] for d in detail],
                         ["septiembre-diciembre"] * 4 + ["enero-agosto"] * 8)

    def test_missing_month_rejected(self):
        with self.assertRaisesRegex(ValueError, "Missing months"):
            module.aggregate(self.energy[:-1], self.students)

    def test_duplicate_month_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            module.aggregate(self.energy + [self.energy[0]], self.students)

    def test_invalid_course_and_denominator(self):
        with self.assertRaises(ValueError):
            module.course_months("2020-22")
        with self.assertRaisesRegex(ValueError, "Zero total"):
            module.aggregate(self.energy, [{"curso_academico": "2020-21",
                                            "matriculas": "0"}])
        with self.assertRaisesRegex(ValueError, "Negative enrollment"):
            module.aggregate(self.energy, [{"curso_academico": "2020-21",
                                            "matriculas": "-1"}])

    def test_missing_source_rejected(self):
        rows = [dict(r) for r in self.energy]
        rows[0]["archivo_origen"] = ""
        with self.assertRaisesRegex(ValueError, "Missing source"):
            module.aggregate(rows, self.students)

    def test_previous_calendar_master_is_not_required(self):
        self.assertFalse(hasattr(module, "MASTER"))
        self.assertIn("alumnos_matriculados_normalizados.csv", str(module.STUDENTS))

    def test_real_original_enrollments_match_reference(self):
        """Read original CSVs through audited parser, not old scenario table."""
        script = ROOT / "04_codigo/limpieza/prepare_students.py"
        prep_spec = importlib.util.spec_from_file_location("student_prep", script)
        prep = importlib.util.module_from_spec(prep_spec)
        prep_spec.loader.exec_module(prep)
        rows, exceptions, _, _ = prep.parse_records(prep.SOURCE.glob("*.csv"))
        self.assertEqual(exceptions, [])
        self.assertEqual(len(rows), 1173)
        totals = module.enrollment_totals(rows)
        expected = {
            "2015-16": 23215, "2016-17": 23835, "2017-18": 23985,
            "2018-19": 24425, "2019-20": 25269, "2020-21": 25740,
            "2021-22": 25989, "2022-23": 27658, "2023-24": 29130,
            "2024-25": 30876,
        }
        self.assertEqual(totals, expected)
        summary, detail = module.aggregate(module.read_rows(module.MONTHLY), rows)
        self.assertEqual(len(summary), 10)
        self.assertEqual(len(detail), 120)
        self.assertEqual({r["meses_energia"] for r in summary}, {12})
        self.assertEqual(summary[5]["energia_upv_kwh"], "38960251.0")
        self.assertEqual(summary[-1]["energia_upv_kwh"], "47047043.0")


if __name__ == "__main__":
    unittest.main()
