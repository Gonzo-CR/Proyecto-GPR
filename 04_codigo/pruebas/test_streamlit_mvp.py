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
    ANNUAL_FIELDS, ANNUAL_FILE, CAMPUSES, CAMPUS_FILE, DATA_DIR, MASTER_FILE, UPV_FILE, YEARS,
    read_annual_campus, read_enrollment, read_monthly_data, select,
)
from componentes.charts import figure
from componentes.formato import format_frame
from paginas.exploracion import INDICATORS, INDIRECT, RENEWABLE


class StreamlitMVPTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.campus, cls.upv = read_monthly_data()
        cls.annual = read_annual_campus()

    def app(self, view):
        app = AppTest.from_file(str(DASH / "app.py"), default_timeout=20).run()
        if view != "inicio":
            app.switch_page(f"vistas/{view}.py").run()
        # Exercise the preserved Sprint 1 exploration explicitly; final modes have
        # separate numerical and interaction coverage in test_dashboard_final.py.
        if view == "energia":
            app.radio(key="energy-analysis").set_value("Serie mensual").run()
        elif view == "campus":
            app.radio(key="campus-analysis").set_value("Consumo registrado").run()
        elif view == "matriculas":
            app.radio(key="enrollment-analysis").set_value("Matrículas").run()
        self.assertFalse(app.exception, list(app.exception))
        self.assertFalse(app.error, list(app.error))
        return app

    def test_monthly_keys_and_values(self):
        self.assertEqual(len(self.campus), 396)
        self.assertEqual(len(self.upv), 132)
        self.assertEqual(tuple(self.upv.anio.unique()), YEARS)
        self.assertEqual(set(self.campus.campus), set(CAMPUSES))
        original = pd.read_csv(DATA_DIR / UPV_FILE).sort_values(["anio", "mes"]).reset_index(drop=True)
        pd.testing.assert_frame_equal(self.upv[original.columns], original)
        campus_source = pd.read_csv(DATA_DIR / CAMPUS_FILE, float_precision="round_trip")
        campus_source = campus_source.sort_values(["anio", "mes", "campus"]).reset_index(drop=True)
        pd.testing.assert_frame_equal(self.campus[campus_source.columns], campus_source)

    def test_annual_values_preserved_including_nulls(self):
        self.assertEqual(len(self.annual), 33)
        source = pd.read_csv(DATA_DIR / ANNUAL_FILE, float_precision="round_trip")
        pd.testing.assert_frame_equal(self.annual[source.columns], source)
        self.assertEqual(self.annual.loc[self.annual.energia_total_kwh_m2.notna(), "anio"].min(), 2019)
        self.assertEqual(self.annual.loc[self.annual.emisiones_indirectas_tco2e_trabajador.notna(), "anio"].min(), 2018)
        self.assertEqual(self.annual[RENEWABLE].notna().sum(), 19)
        self.assertEqual(self.annual[INDIRECT].notna().sum(), 24)
        self.assertEqual(self.annual.superficie_m2_trabajador.notna().sum(), 30)
        self.assertTrue(select(self.annual, year=2020).superficie_m2_trabajador.isna().all())

    def test_plotly_traces_preserve_columns_and_break_gaps(self):
        units = {field: details[1] for field, details in INDICATORS.items()}
        units.update(energia_anual_kwh="kWh", superficie_m2_trabajador="m²/trabajador")
        for field in ANNUAL_FIELDS:
            with self.subTest(field=field):
                unit = units[field]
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
        app = self.app("matriculas")
        trace = json.loads(app.get("plotly_chart")[0].proto.spec)["data"][0]
        self.assertEqual(trace["x"], data.curso_inicio.tolist())
        self.assertEqual(trace["y"], data.matriculas_inicio.tolist())
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            data.loc[0, "matriculas_inicio"] = 42
            data.to_csv(folder / MASTER_FILE, index=False)
            with self.assertRaisesRegex(ValueError, "no validados"):
                read_enrollment(folder)

    def test_navigation_and_charts(self):
        app = self.app("inicio")
        expected = {
            "energia": ("Consumo energético de la UPV", 2),
            "campus": ("Consumo por campus", 5),
            "ambiente": ("Indicadores ambientales", 1),
            "matriculas": ("Matrículas e indicadores normalizados", 1),
            "fuentes": ("Fuentes y metodología", 0),
            "hoja-de-ruta": ("Resultados y conclusiones", 0),
            "inicio": ("UPV Green Campus", 0),
        }
        for view, (heading, count) in expected.items():
            with self.subTest(view=view):
                app = self.app(view)
                self.assertFalse(app.exception, list(app.exception))
                self.assertFalse(app.error, list(app.error))
                self.assertTrue(any(heading in html.proto.body for html in app.get("html")))
                self.assertEqual(len(app.get("plotly_chart")), count)

    def test_legacy_bookmark_reaches_campus(self):
        app = AppTest.from_file(str(DASH / "app.py"), default_timeout=20)
        app.query_params["vista"] = "campus"
        app.run()
        self.assertFalse(app.exception, list(app.exception))
        self.assertEqual(app.radio(key="campus-analysis").value, "Por superficie")
        self.assertEqual(len(app.get("plotly_chart")), 1)

    def test_upv_year_filters_actual_chart(self):
        app = self.app("energia")
        app.selectbox(key="upv-year").set_value(2022).run()
        trace = json.loads(app.get("plotly_chart")[1].proto.spec)["data"][0]
        self.assertEqual(trace["y"], select(self.upv, year=2022).energia_kwh.tolist())
        self.assertEqual(len(trace["x"]), 12)

    def test_campus_and_empty_filters(self):
        app = self.app("campus")
        app.multiselect(key="campus-choice").set_value(["GANDIA"]).run()
        app.selectbox(key="campus-year").set_value(2022).run()
        monthly, annual, *individual = [
            json.loads(chart.proto.spec)["data"] for chart in app.get("plotly_chart")
        ]
        self.assertEqual([trace["name"] for trace in monthly], ["Gandia"])
        self.assertEqual(monthly[0]["y"], select(self.campus, year=2022, campuses=["GANDIA"]).energia_kwh.tolist())
        self.assertEqual(annual[0]["y"], select(self.annual, campuses=["GANDIA"]).energia_anual_kwh.tolist())
        for traces, campus in zip(individual, CAMPUSES):
            self.assertEqual(traces[0]["y"], select(self.campus, year=2022, campuses=[campus]).energia_kwh.tolist())
        app.multiselect(key="campus-choice").set_value([]).run()
        self.assertFalse(app.exception)
        self.assertEqual(len(app.info), 2)
        self.assertEqual(len(app.get("plotly_chart")), 3)

    def test_all_indicator_choices(self):
        app = self.app("ambiente")
        self.assertNotIn("Superficie por trabajador", app.selectbox(key="indicator").options)
        for field, (_, unit, *_) in INDICATORS.items():
            if field == INDIRECT:
                continue
            app.selectbox(key="indicator").set_value(field).run()
            self.assertFalse(app.exception)
            plot = json.loads(app.get("plotly_chart")[0].proto.spec)
            self.assertEqual(plot["layout"]["yaxis"]["title"]["text"], unit)

    def test_renewable_defaults_to_shared_years_and_preserves_historical_gaps(self):
        app = self.app("ambiente")
        self.assertEqual(app.selectbox(key="indicator").value, RENEWABLE)
        recent = json.loads(app.get("plotly_chart")[0].proto.spec)["data"]
        self.assertEqual([trace["name"] for trace in recent], ["Vera", "Gandia", "Alcoi"])
        for trace, campus in zip(recent, CAMPUSES):
            source = select(self.annual, campuses=[campus]).query("anio >= 2023")
            self.assertEqual(trace["x"], [2023, 2024, 2025])
            self.assertEqual(trace["y"], source[RENEWABLE].tolist())
        app.selectbox(key="renewable-period").set_value("Histórico completo (2015–2025)").run()
        app.multiselect(key="environment-campus").set_value(["GANDIA"]).run()
        trace, = json.loads(app.get("plotly_chart")[0].proto.spec)["data"]
        self.assertEqual(trace["name"], "Gandia")
        self.assertEqual(trace["x"], list(YEARS))
        self.assertEqual(trace["y"], [None] * 8 + [133.29, 142.87, 499.48])
        self.assertFalse(trace["connectgaps"])

    def test_indirect_emissions_summary_and_full_table(self):
        app = self.app("ambiente")
        app.selectbox(key="indicator").set_value(INDIRECT).run()
        app.multiselect(key="environment-campus").set_value(["ALCOI"]).run()
        self.assertFalse(app.exception)
        self.assertEqual(len(app.get("plotly_chart")), 0)
        summary = next(item.value for item in app.markdown if item.value.startswith("| Año"))
        self.assertIn("| 2024 | 0,00319 |", summary)
        self.assertIn("| 2025 | 0,004 |", summary)
        self.assertIn("| 2019 | 0 |", summary)
        self.assertNotIn("Gandia", summary)
        table = app.dataframe[0].value
        pd.testing.assert_frame_equal(table, format_frame(self.annual[["anio", "campus", INDIRECT]]))
        self.assertEqual(table[INDIRECT].eq("—").sum(), 9)
        self.assertEqual(table[INDIRECT].eq("0,00000").sum(), 19)


if __name__ == "__main__":
    unittest.main()
