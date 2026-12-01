"""SCRUM-65 regression tests; run python 04_codigo/pruebas/test_scrum_65_relations.py"""
import csv
import importlib.util
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[2]
SPEC=importlib.util.spec_from_file_location("scrum65",ROOT/"04_codigo/indicadores/analyze_indicator_relationships.py")
module=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)

def row(y,energy,enrollment):
    return {"curso_academico":f"{y}-{str(y+1)[-2:]}","energia_upv_kwh":str(energy),
            "matriculas":str(enrollment),"kwh_por_matricula":str(energy/enrollment),
            "criterio_temporal":"septiembre-agosto","meses_energia":"12"}

class RelationTests(unittest.TestCase):
    def test_exact_linear_relation(self):
        x=[10,20,40]
        y=[4,7,13]
        m=module.relation(x,y)
        self.assertAlmostEqual(m["r"],1)
        self.assertAlmostEqual(m["slope"],.3)
        self.assertAlmostEqual(m["intercept"],1)
        self.assertAlmostEqual(m["r2"],1)

    def test_reject_calendar_and_bad_coverage(self):
        records=[row(2015,1000,10),row(2016,1200,12),row(2017,1400,14)]
        records[1]["criterio_temporal"]="enero-diciembre"
        with self.assertRaises(ValueError):
            module.analyze(records)
        records[1]["criterio_temporal"]="septiembre-agosto"
        records[1]["meses_energia"]="11"
        with self.assertRaises(ValueError):
            module.analyze(records)

    def test_reject_invalid_ratio_and_constant(self):
        records=[row(2015,1000,10),row(2016,1200,12),row(2017,1400,14)]
        records[2]["kwh_por_matricula"]="999"
        with self.assertRaises(ValueError):
            module.analyze(records)
        with self.assertRaisesRegex(ValueError,"constant"):
            module.relation([1,1,1],[1,2,3])

    def test_real_series_regression(self):
        with module.SOURCE.open(encoding="utf-8-sig",newline="") as stream:
            data,levels,changes=module.analyze(list(csv.DictReader(stream)))
        self.assertEqual(len(data),10)
        self.assertEqual([data[0]["course"],data[-1]["course"]],["2015-16","2024-25"])
        self.assertAlmostEqual(levels["r"],0.43864667499,places=7)
        self.assertAlmostEqual(changes["r"],0.08999371574,places=7)
        self.assertEqual(changes["n"],9)
        self.assertIn("<svg",module.svg_chart(data,levels))

if __name__=="__main__":
    unittest.main()
