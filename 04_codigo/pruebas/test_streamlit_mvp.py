"""Regression tests for the Sprint 1 dashboard and its rendering boundary."""
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
import unittest

import pandas as pd
from streamlit.testing.v1 import AppTest

DASH = Path(__file__).resolve().parents[2] / "06_dashboard"
sys.path.insert(0, str(DASH))
from data import (
    ANNUAL_FIELDS, ANNUAL_FILE, CAMPUSES, DATA_DIR, MASTER_FILE, UPV_FILE, YEARS,
    read_annual_campus, read_enrollment, read_monthly_data, select,
)
from componentes.charts import figure
from paginas.exploracion import INDICATORS


class StreamlitMVPTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.campus, cls.upv = read_monthly_data()
        cls.annual = read_annual_campus()

    def app(self, view):
        app = AppTest.from_file(str(DASH / "app.py"), default_timeout=20)
        app.query_params["vista"] = view
        app.run()
        self.assertFalse(app.exception, list(app.exception))
        self.assertFalse(app.error, list(app.error))
        return app

    def test_monthly_keys_and_values(self):
        self.assertEqual(len(self.campus), 396)
        self.assertEqual(len(self.upv), 132)
        self.assertEqual(tuple(self.upv.anio.unique()), YEARS)
        self.assertEqual(set(self.campus.campus), set(CAMPUSES))
        original = pd.read_csv(DATA_DIR / UPV_FILE)
        pd.testing.assert_frame_equal(self.upv[original.columns], original)
        self.assertEqual(len(set(self.campus[["anio", "mes", "campus"]].itertuples(index=False, name=None))), 396)

    def test_annual_values_preserved_including_nulls(self):
        self.assertEqual(len(self.annual), 33)
        source = pd.read_csv(DATA_DIR / ANNUAL_FILE, float_precision="round_trip")
        pd.testing.assert_frame_equal(self.annual[source.columns], source)
        self.assertEqual(self.annual.loc[self.annual.energia_total_kwh_m2.notna(), "anio"].min(), 2019)
        self.assertEqual(self.annual.loc[self.annual.emisiones_indirectas_tco2e_trabajador.notna(), "anio"].min(), 2018)
        self.assertTrue(select(self.annual, year=2020).superficie_m2_trabajador.isna().all())

    def test_plotly_traces_preserve_columns_and_break_gaps(self):
        for field in ANNUAL_FIELDS:
            with self.subTest(field=field):
                unit = INDICATORS[field][1] if field in INDICATORS else "kWh"
                plot = figure(self.annual, field, unit)
                self.assertEqual(plot.layout.yaxis.title.text, unit)
                expected = [c for c in CAMPUSES if select(self.annual, campuses=[c])[field].notna().any()]
                self.assertEqual([t.name for t in plot.data], [c.title() for c in expected])
                for trace in plot.data:
                    rows = select(self.annual, campuses=[trace.name.upper()])
                    self.assertEqual(list(trace.x), rows.anio.tolist())
                    self.assertEqual(list(trace.y), [None if pd.isna(v) else v for v in rows[field]])
                    self.assertFalse(trace.connectgaps)

    def test_duplicate_is_rejected(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name in ("energia_mensual_campus_normalizada.csv", UPV_FILE):
                shutil.copyfile(DATA_DIR / name, folder / name)
            data = pd.read_csv(folder / UPV_FILE)
            data.iloc[-1] = data.iloc[0]
            data.to_csv(folder / UPV_FILE, index=False)
            with self.assertRaisesRegex(ValueError, "claves repetidas"):
                read_monthly_data(folder)

    def test_only_enrollment_columns_and_no_marker(self):
        data = read_enrollment()
        self.assertEqual(data.columns.tolist(), ["curso_inicio", "matriculas_inicio"])
        self.assertEqual(len(data), 10)
        self.assertEqual(data.curso_inicio.iloc[-1], "2024-25")
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            data.loc[0, "matriculas_inicio"] = 42
            data.to_csv(folder / MASTER_FILE, index=False)
            with self.assertRaisesRegex(ValueError, "no validados"):
                read_enrollment(folder)

    def test_navigation_and_charts(self):
        for view, count in {"inicio": 0, "energia": 2, "campus": 5, "ambiente": 1,
                            "matriculas": 1, "fuentes": 0, "hoja-de-ruta": 0}.items():
            with self.subTest(view=view):
                app = self.app(view)
                self.assertEqual(len(app.get("plotly_chart")), count)

    def test_upv_year_filters_actual_chart(self):
        app = self.app("energia")
        app.selectbox(key="upv-year").set_value(2022).run()
        trace = json.loads(app.get("plotly_chart")[1].proto.spec)["data"][0]
        self.assertEqual(trace["y"], select(self.upv, year=2022).energia_kwh.tolist())
        self.assertEqual(len(trace["x"]), 12)

    def test_campus_and_empty_filters(self):
        app = self.app("campus")
        app.multiselect(key="campus-choice").set_value(["GANDIA"]).run()
        trace = json.loads(app.get("plotly_chart")[0].proto.spec)["data"]
        self.assertEqual([t["name"] for t in trace], ["Gandia"])
        app.multiselect(key="campus-choice").set_value([]).run()
        self.assertFalse(app.exception)
        self.assertEqual(len(app.info), 2)
        self.assertEqual(len(app.get("plotly_chart")), 3)

    def test_all_indicator_choices(self):
        app = self.app("ambiente")
        for field, (_, unit, *_) in INDICATORS.items():
            app.selectbox(key="indicator").set_value(field).run()
            self.assertFalse(app.exception)
            plot = json.loads(app.get("plotly_chart")[0].proto.spec)
            self.assertEqual(plot["layout"]["yaxis"]["title"]["text"], unit)


if __name__ == "__main__":
    unittest.main()
