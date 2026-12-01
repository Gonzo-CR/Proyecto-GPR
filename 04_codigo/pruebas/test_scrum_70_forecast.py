"""SCRUM-70: anti-leakage, complete calendar and backtest regression tests."""
import csv
import importlib.util
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[2]
SPEC=importlib.util.spec_from_file_location("scrum70",ROOT/"04_codigo/indicadores/forecast_monthly_energy.py")
module=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)

class ForecastTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with module.SOURCE.open(encoding="utf-8-sig",newline="") as stream:
            cls.series=module.load(list(csv.DictReader(stream)))

    def test_calendar_complete(self):
        self.assertEqual(len(self.series),132)
        self.assertEqual((min(self.series),max(self.series)),((2015,1),(2025,12)))

    def test_reject_future_leak(self):
        with self.assertRaisesRegex(ValueError,"Data leakage"):
            module.predict_from_history({(2025,m):1 for m in range(1,13)}|{(2026,1):1},
                                        2026,"estacional_ingenua")

    def test_seasonal_forecast_is_last_year(self):
        prediction=module.forecast_2026(self.series)
        self.assertEqual(len(prediction),12)
        self.assertEqual([x["prevision_kwh"] for x in prediction],
                         [self.series[2025,m] for m in range(1,13)])
        self.assertTrue(all(x["observado"]=="" for x in prediction))
        self.assertEqual(sum(r["prevision_kwh"] for r in prediction),49090662)

    def test_backtest_is_out_of_sample_and_valid(self):
        rows,scores=module.evaluate(self.series)
        self.assertEqual(len(rows),96)
        self.assertEqual({r["anio"] for r in rows},set(range(2022,2026)))
        for r in rows:
            self.assertEqual(r["observado_kwh"],self.series[r["anio"],r["mes"]])
        d={r["modelo"]:r for r in scores}
        self.assertEqual(d["estacional_ingenua"]["meses_evaluados"],48)
        self.assertLess(d["estacional_ingenua"]["mae_kwh"],d["media_ultimos_12"]["mae_kwh"])
        self.assertAlmostEqual(d["estacional_ingenua"]["wape_pct"],10.5372429285,places=5)

    def test_reject_missing_duplicate_or_negative(self):
        rows=[{"anio":y,"mes":m,"energia_kwh":"100"}
              for y in range(2015,2026) for m in range(1,13)]
        with self.assertRaisesRegex(ValueError,"Duplicate"):
            module.load(rows+[rows[0]])
        with self.assertRaisesRegex(ValueError,"Missing"):
            module.load(rows[:-1])
        rows[0]["energia_kwh"]="-5"
        with self.assertRaisesRegex(ValueError,"Invalid energy"):
            module.load(rows)

    def test_svg_is_exportable(self):
        self.assertIn("<svg",module.chart_svg(module.forecast_2026(self.series)))

if __name__=="__main__":
    unittest.main()
