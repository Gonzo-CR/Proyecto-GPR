"""Sprint 1 Streamlit data tests; run from repository root:

python -m unittest discover -s 04_codigo/pruebas -p "test_*.py"
"""
import importlib.util
import unittest
from pathlib import Path
import pandas as pd

SCRIPT = Path(__file__).resolve().parents[2] / "06_dashboard/data.py"
spec = importlib.util.spec_from_file_location("mvp_data", SCRIPT)
mvp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mvp)


class StreamlitMVPTests(unittest.TestCase):
    def test_versioned_datasets_reconcile(self):
        campus, upv = mvp.read_monthly_data()
        self.assertEqual(len(campus), 396)
        self.assertEqual(len(upv), 132)
        self.assertEqual(sorted(upv["anio"].unique().tolist()), list(range(2015, 2026)))
        self.assertEqual(campus.groupby(["anio", "mes"]).size().unique().tolist(), [3])

    def test_upv_annual_aggregation(self):
        campus, upv = mvp.read_monthly_data()
        annual = mvp.annual_totals(mvp.filter_monthly(campus, upv, "All campuses"))
        self.assertEqual(len(annual), 11)
        self.assertAlmostEqual(
            annual.loc[annual["anio"] == 2024, "energia_kwh"].iloc[0],
            46736115.0,
        )

    def test_campus_filter_and_monthly_chart(self):
        campus, upv = mvp.read_monthly_data()
        vera = mvp.filter_monthly(campus, upv, "VERA")
        self.assertEqual(len(vera), 132)
        months = mvp.monthly_for_year(vera, 2025)
        self.assertEqual(len(months), 12)
        self.assertAlmostEqual(months["energia_kwh"].sum(), 45211742.0)

    def test_reject_invalid_campus_selection(self):
        with self.assertRaises(ValueError):
            mvp.filter_monthly(pd.DataFrame(), pd.DataFrame(), "unknown")


if __name__ == "__main__":
    unittest.main()
