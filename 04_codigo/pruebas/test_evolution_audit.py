"""Independent edge cases and real-data regressions for the final audit."""
import json
from pathlib import Path
import sys
import unittest

import numpy as np
import pandas as pd
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "06_dashboard"))
from evolucion import annual_changes, academic_comparison
from componentes.formato import number, percent, format_frame
from componentes.evolucion import badge
from componentes.resultados import variation_figure
from resultados import read_academic, read_comparison, read_area, CHANGE_FIELDS
from data import read_annual_campus


class AnnualChangeTests(unittest.TestCase):
    def changes(self, values, years=None):
        return annual_changes(pd.DataFrame({"anio": years or list(range(2019, 2019 + len(values))), "value": values}), "anio", "value")

    def test_increase_decrease_and_unchanged(self):
        data = self.changes([100, 110, 88, 88])
        np.testing.assert_allclose(data.variacion_interanual_pct.iloc[1:], [10, -20, 0])
        np.testing.assert_allclose(data.variacion_acumulada_pct, [0, 10, -12, -12])
        np.testing.assert_allclose(data.diferencia_absoluta.iloc[1:], [10, -22, 0])

    def test_first_period_has_no_previous_and_zero_cumulative(self):
        row = self.changes([100]).iloc[0]
        self.assertTrue(pd.isna(row.variacion_interanual_pct))
        self.assertTrue(pd.isna(row.diferencia_absoluta))
        self.assertEqual(row.variacion_acumulada_pct, 0)
        self.assertIn("sin periodo anterior", row.estado_interanual)

    def test_zero_to_positive_does_not_invent_percent(self):
        data = self.changes([0, 10])
        self.assertTrue(data.variacion_interanual_pct.isna().all())
        self.assertTrue(data.variacion_acumulada_pct.isna().all())
        self.assertEqual(data.diferencia_absoluta.iloc[1], 10)
        self.assertIn("Base cero", data.estado_interanual.iloc[1])

    def test_zero_to_zero_is_undefined_not_zero_percent(self):
        data = self.changes([10, 0, 0])
        self.assertEqual(data.variacion_interanual_pct.iloc[1], -100)
        self.assertTrue(pd.isna(data.variacion_interanual_pct.iloc[2]))
        self.assertEqual(data.diferencia_absoluta.iloc[2], 0)
        self.assertEqual(data.variacion_acumulada_pct.iloc[2], -100)

    def test_null_interrupts_comparison_without_imputation(self):
        data = self.changes([100, None, 120, 132])
        self.assertTrue(data.variacion_interanual_pct.iloc[:3].isna().all())
        self.assertEqual(data.variacion_interanual_pct.iloc[-1], 10)
        self.assertEqual(data.variacion_acumulada_pct.iloc[2], 20)
        self.assertTrue(pd.isna(data.valor.iloc[1]))

    def test_missing_year_does_not_bridge_yoy(self):
        data = self.changes([100, 200, 220], [2019, 2021, 2022])
        self.assertTrue(pd.isna(data.variacion_interanual_pct.iloc[1]))
        self.assertEqual(data.variacion_acumulada_pct.iloc[1], 100)
        self.assertEqual(data.variacion_interanual_pct.iloc[2], 10)

    def test_first_available_value_is_base_not_first_null(self):
        data = self.changes([None, 20, 30])
        self.assertEqual(data.periodo_base.unique().tolist(), ["2020"])
        self.assertTrue(pd.isna(data.variacion_acumulada_pct.iloc[0]))
        self.assertEqual(data.variacion_acumulada_pct.iloc[2], 50)

    def test_all_null_series(self):
        data = self.changes([None, None])
        self.assertTrue(data.variacion_interanual_pct.isna().all())
        self.assertTrue(data.variacion_acumulada_pct.isna().all())

    def test_each_campus_has_its_own_previous_and_base(self):
        source = pd.DataFrame({"anio": [2020, 2019, 2020, 2019], "campus": ["A", "B", "B", "A"], "v": [150, 200, 100, 100]})
        data = annual_changes(source, "anio", "v", group="campus")
        self.assertEqual(data.query("campus == 'A'").variacion_interanual_pct.iloc[-1], 50)
        self.assertEqual(data.query("campus == 'B'").variacion_interanual_pct.iloc[-1], -50)
        pd.testing.assert_frame_equal(source, pd.DataFrame({"anio": [2020, 2019, 2020, 2019], "campus": ["A", "B", "B", "A"], "v": [150, 200, 100, 100]}))

    def test_academic_period_order_and_previous(self):
        data = annual_changes(pd.DataFrame({"curso": ["2020-21", "2019-20"], "v": [110, 100]}), "curso", "v", temporal="academic")
        self.assertEqual(data.curso.tolist(), ["2019-20", "2020-21"])
        self.assertEqual(data.periodo_anterior.iloc[-1], "2019-20")
        self.assertEqual(data.variacion_interanual_pct.iloc[-1], 10)

    def test_reject_incompatible_academic_label(self):
        with self.assertRaises(ValueError):
            annual_changes(pd.DataFrame({"curso": ["2020-22"], "v": [1]}), "curso", "v", temporal="academic")

    def test_reject_calendar_label_as_course(self):
        with self.assertRaises(ValueError):
            annual_changes(pd.DataFrame({"curso": [2020], "v": [1]}), "curso", "v", temporal="academic")

    def test_reject_duplicates(self):
        with self.assertRaises(ValueError):
            self.changes([10, 20], [2020, 2020])

    def test_reject_negative_infinite_and_invalid_year(self):
        for values, years in [([-1], [2020]), ([float("inf")], [2020]), ([1], [2020.5])]:
            with self.subTest(values=values, years=years), self.assertRaises(ValueError):
                self.changes(values, years)

    def test_unrounded_small_change(self):
        data = self.changes([3, 4])
        self.assertAlmostEqual(data.variacion_interanual_pct.iloc[-1], 100 / 3)
        self.assertEqual(percent(data.variacion_interanual_pct.iloc[-1]), "+33,33 %")


class SpanishFormatTests(unittest.TestCase):
    def test_thousands_decimals_and_signs(self):
        self.assertEqual(number(47047043, 0), "47.047.043")
        self.assertEqual(number(47047043 / 1e6, 3), "47,047")
        self.assertEqual(number(1523.741514), "1.523,74")
        self.assertEqual(percent(6.86), "+6,86 %")
        self.assertEqual(percent(-19.65), "-19,65 %")

    def test_half_up_rounding_and_negative_zero(self):
        self.assertEqual(number(2.225), "2,23")
        self.assertEqual(number(-.0001), "0,00")
        self.assertEqual(percent(0), "0,00 %")
        self.assertEqual(percent(None), "—")

    def test_badges_use_direction_and_escape_text(self):
        self.assertIn("↑ +10,00 %", badge(10))
        self.assertIn("↓ -5,00 %", badge(-5))
        self.assertIn("→ 0,00 %", badge(0))
        self.assertNotIn("<script>", badge(None, "<script>"))

    def test_frames_keep_years_and_small_emissions(self):
        source = pd.DataFrame({"anio": [2025], "emisiones_directas_tco2e_trabajador": [.00319], "mae_kwh": [393478.98]})
        result = format_frame(source)
        self.assertEqual(result.iloc[0].tolist(), ["2025", "0,00319", "393.478,98"])
        self.assertEqual(source.mae_kwh.iloc[0], 393478.98)


class RealEvolutionTests(unittest.TestCase):
    def test_consolidated_results_and_dynamic_precision(self):
        data = academic_comparison(read_academic())
        last = data.iloc[-1]
        self.assertEqual(number(last.acumulada_energia_upv_kwh, signed=True), "+6,86")
        self.assertEqual(number(last.acumulada_matriculas, signed=True), "+33,00")
        self.assertEqual(number(last.acumulada_kwh_por_matricula, signed=True), "-19,65")
        self.assertAlmostEqual(last.kwh_por_matricula, 47047043 / 30876)
        self.assertEqual(number(last.variacion_energia_anual_pct, signed=True), "+1,83")

    def test_published_comparison_with_rounding_tolerance(self):
        data, published = academic_comparison(read_academic()), read_comparison()
        for field in CHANGE_FIELDS:
            np.testing.assert_allclose(data[field].iloc[1:], published[field].iloc[1:], atol=.0051, rtol=0)

    def test_surface_changes_reconcile_both_official_indicators(self):
        source = read_area()
        for field, column in [("energia_total_kwh_m2", "variacion_total_m2_pct_vs_anterior"),
                              ("energia_red_kwh_m2", "variacion_red_m2_pct_vs_anterior")]:
            data = annual_changes(source, "anio_natural", field, group="campus")
            np.testing.assert_allclose(data.variacion_interanual_pct.dropna(), data.loc[data[column].notna(), column], atol=.0051, rtol=0)
            self.assertNotIn(2025, data.anio_natural.tolist())

    def test_renewable_gaps_and_emission_zeros(self):
        annual = read_annual_campus()
        data = annual_changes(annual, "anio", "renovable_kwh_trabajador", group="campus")
        gandia = data.query("campus == 'GANDIA'")
        self.assertEqual(gandia.periodo_base.iloc[-1], "2023")
        self.assertTrue(pd.isna(gandia.loc[gandia.anio.eq(2023), "variacion_interanual_pct"].iloc[0]))
        emissions = annual_changes(annual, "anio", "emisiones_indirectas_tco2e_trabajador", group="campus")
        self.assertTrue(pd.isna(emissions.query("campus == 'ALCOI' and anio == 2024").variacion_interanual_pct.iloc[0]))

    def test_variation_figures_have_zero_reference_and_exact_tooltips(self):
        data = academic_comparison(read_academic())
        fields = list(zip(CHANGE_FIELDS, ("Energía", "Matrículas", "Intensidad")))
        fig = variation_figure(data, fields)
        self.assertEqual(len(fig.data), 3)
        self.assertEqual(len(fig.layout.shapes), 3)
        self.assertTrue(all(shape.y0 == shape.y1 == 0 for shape in fig.layout.shapes))
        self.assertIn("Referencia", fig.data[0].hovertemplate)
        self.assertIsNone(fig.data[0].y[0])
        self.assertEqual(fig.layout.yaxis.tickformat, "+,.2f")


class AuditAppTests(unittest.TestCase):
    def app(self, page):
        app = AppTest.from_file(str(ROOT / "06_dashboard/app.py"), default_timeout=30).run()
        app.switch_page(f"vistas/{page}.py").run()
        return app

    def test_home_has_dynamic_yoy_and_accumulated_references(self):
        app = self.app("inicio")
        content = " ".join(item.proto.body for item in app.get("html"))
        self.assertIn("↑ +1,83 %", content)
        self.assertIn("↓ -19,65 %", content)
        self.assertIn("2023-24", content)
        self.assertIn("Acumulada desde 2015-16", content)

    def test_enrollment_cumulative_mode_and_table_filter(self):
        app = self.app("matriculas")
        app.radio(key="enrollment-analysis").set_value("Variaciones").run()
        app.radio(key="enrollment-change-kind").set_value("Acumulada").run()
        plot = json.loads(app.get("plotly_chart")[0].proto.spec)
        self.assertAlmostEqual(plot["data"][0]["y"][-1], (47047043 - 44026553) / 44026553 * 100, places=8)
        app.selectbox(key="enrollment-evolution-field").set_value("Matrículas").run()
        content = " ".join(item.proto.body for item in app.get("html"))
        self.assertIn("30.876", content)
        self.assertIn("+33,00 %", content)
        self.assertFalse(app.exception)

    def test_surface_keeps_each_campus_base_and_anomalies(self):
        app = self.app("campus")
        content = " ".join(item.proto.body for item in app.get("html"))
        self.assertIn("Acumulada desde 2019", content)
        self.assertIn("↓ -15,73 %", content)
        self.assertTrue(any("7,30" in item.value for item in app.warning))
        self.assertFalse(app.exception)

    def test_environment_explicitly_marks_exploratory_scope(self):
        app = self.app("ambiente")
        app.selectbox(key="indicator").set_value("emisiones_directas_tco2e_trabajador").run()
        self.assertTrue(any("exploratorio" in item.value for item in app.info))
        self.assertFalse(app.exception)


if __name__ == "__main__":
    unittest.main()
