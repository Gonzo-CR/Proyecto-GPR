"""Regresion de periodos. Ejecuta tambien la auditoria y regenera su informe."""

from pathlib import Path
import runpy
import unittest

import pandas as pd

source = Path(__file__).resolve().parents[1] / "auditoria/audit_datasets.py"
extract_periods = runpy.run_path(str(source))["extract_periods"]


class AuditPeriodsTest(unittest.TestCase):
    def test_academic_course_preserved_and_codes_ignored(self):
        df = pd.DataFrame({"CURSO": ["2024-25", "2024-25"], "COD_RUCT": ["2094", "2010"], "VALOR": ["2072", "2022"]})
        self.assertEqual(extract_periods(df), "2024-25")

    def test_decimal_years_normalized(self):
        df = pd.DataFrame({"PERIODO": ["2024,000000", "2023.0", None, "2024,000000"]})
        self.assertEqual(extract_periods(df), "2023, 2024")

    def test_missing_period_not_inferred(self):
        self.assertEqual(extract_periods(pd.DataFrame({"COD_RUCT": ["2024"]})), "")

    def test_full_course_and_invalid_values(self):
        df = pd.DataFrame({"CURSO": ["2023/2024", "no consta", "2023.5"]})
        self.assertEqual(extract_periods(df), "2023/2024")


if __name__ == "__main__":
    unittest.main()
