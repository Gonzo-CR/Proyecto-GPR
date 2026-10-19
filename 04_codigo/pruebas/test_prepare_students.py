"""Tests for non-destructive academic-year enrollment preparation.

Run: python 04_codigo/pruebas/test_prepare_students.py
"""
import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "limpieza/prepare_students.py"
spec = importlib.util.spec_from_file_location("prepare_students", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class StudentPreparationTests(unittest.TestCase):
    def test_integer_enrollment_parsing(self):
        self.assertEqual(module.parse_count("879,000000"), 879)
        self.assertEqual(module.parse_count("744"), 744)
        with self.assertRaises(ValueError):
            module.parse_count("1,5")
        with self.assertRaises(ValueError):
            module.parse_count("-2")
        with self.assertRaises(ValueError):
            module.parse_count("NaN")

    def test_read_all_original_student_rows(self):
        rows, exceptions, observations, duplicate_keys = module.parse_records(
            module.SOURCE.glob("*.csv")
        )
        self.assertEqual(len(rows), 1173)
        self.assertEqual(exceptions, [])
        self.assertEqual(len(duplicate_keys), 1)
        self.assertEqual({row["curso_academico"] for row in rows},
                         {f"{year}-{str(year+1)[-2:]}" for year in range(2015, 2025)})

    def test_repeated_candidate_key_is_not_deleted(self):
        rows, _, _, duplicates = module.parse_records(module.SOURCE.glob("*.csv"))
        duplicate = duplicates[0]
        matching = [row for row in rows
                    if (row["curso_academico"], row["cod_ruct"], row["centro"]) ==
                    (duplicate["curso_academico"], duplicate["cod_ruct"], duplicate["centro"])]
        self.assertEqual(len(matching), duplicate["repeticiones"])
        self.assertEqual(len(matching), 2)

    def test_no_invented_campus_or_calendar_year(self):
        rows, _, _, _ = module.parse_records(module.SOURCE.glob("*.csv"))
        self.assertTrue(rows)
        self.assertTrue(all(set(row) == set(module.COLUMNS) for row in rows))
        self.assertTrue(all("campus" not in row and "anio" not in row for row in rows))


if __name__ == "__main__":
    unittest.main()
