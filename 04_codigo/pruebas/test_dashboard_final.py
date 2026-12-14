"""SCRUM-79/80/95/97: numerical contracts, plots and final interactive pages."""
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
import unittest

import numpy as np
import pandas as pd
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "06_dashboard"))
import resultados as r
from componentes.resultados import (
    course_figure, heatmap_figure, area_figure, relationship_figure, forecast_figure,
)
from data import read_monthly_data


class FinalDataTests(unittest.TestCase):
    def test_academic_totals_reconcile_months_and_calendar(self):
        academic, months = r.read_academic(), r.read_academic_months()
        self.assertEqual(len(months), 120)
        source = read_monthly_data()[1].set_index(["anio", "mes"])
        for row in months.itertuples():
            self.assertEqual(row.energia_kwh, source.loc[(row.anio, row.mes), "energia_kwh"])
        self.assertEqual(months.loc[months.curso_academico.eq("2023-24"), "anio"].tolist(),
                         [2023] * 4 + [2024] * 8)
        np.testing.assert_allclose(months.groupby("curso_academico").energia_kwh.sum(), academic.energia_upv_kwh)

    def test_comparison_formulas_and_reference_values(self):
        data, academic = r.read_comparison(), r.read_academic()
        self.assertEqual(data.matriculas.tolist(), academic.matriculas.tolist())
        values = [academic.energia_upv_kwh, academic.matriculas, academic.kwh_por_matricula]
        for original, index, change in zip(values, r.INDEX_FIELDS, r.CHANGE_FIELDS):
            np.testing.assert_allclose(data[index], original / original.iloc[0] * 100, atol=.0051, rtol=0)
            np.testing.assert_allclose(data[change].iloc[1:], original.pct_change().iloc[1:] * 100, atol=.0051, rtol=0)
        self.assertEqual(data.kwh_por_matricula.iloc[0], 1896.47)
        self.assertEqual(data.kwh_por_matricula.iloc[-1], 1523.74)
        self.assertAlmostEqual(data.indice_kwh_por_matricula_base_100.iloc[-1] - 100, -19.65)
        self.assertEqual(data.energia_upv_kwh.iloc[-1], 47047043)

    def test_surface_values_and_warnings_preserved(self):
        data, audit = r.read_area(), r.read_area(audit=True)
        self.assertEqual(set(data.anio_natural), set(range(2019, 2025)))
        expected = {"ALCOI": (89, 75, -15.73), "GANDIA": (46, 44, -4.35), "VERA": (75, 69, -8)}
        for campus, (start, end, delta) in expected.items():
            values = data.loc[data.campus.eq(campus), "energia_total_kwh_m2"]
            self.assertEqual((values.iloc[0], values.iloc[-1]), (start, end))
            self.assertAlmostEqual((end / start - 1) * 100, delta, delta=.005)
        vera = audit.loc[audit.campus.eq("VERA")].iloc[0]
        self.assertEqual((vera.energia_total_kwh_m2, vera.energia_red_kwh_m2), (7.3, 58.8))
        self.assertEqual(vera.incluir_en_tendencia_principal, "no")
        gandia = data.loc[data.campus.eq("GANDIA") & data.anio_natural.eq(2020)].iloc[0]
        self.assertEqual((gandia.energia_total_kwh_m2, gandia.energia_red_kwh_m2), (34, 34.08))
        self.assertTrue(pd.notna(gandia.alerta_calidad))

    def test_statistics_match_series_not_rounded_gwh(self):
        series, stats = r.read_relationships()
        for name, xcol, ycol in [("niveles_por_curso", "matriculas", "energia_upv_gwh"),
                                 ("cambios_entre_cursos", "delta_matriculas", "delta_energia_upv_gwh")]:
            pairs = series.dropna(subset=[xcol, ycol])
            row = stats.loc[stats.comparacion.eq(name)].iloc[0]
            corr = np.corrcoef(pairs[xcol], pairs[ycol])[0, 1]
            self.assertAlmostEqual(corr, row.pearson_r, delta=.00000051)
            self.assertAlmostEqual(corr ** 2, row.r_cuadrado, delta=.00000051)
            slope, intercept = np.polyfit(pairs[xcol], pairs[ycol], 1)
            self.assertAlmostEqual(slope, row.regresion_pendiente_gwh_por_matricula, delta=.00000000051)
            self.assertAlmostEqual(intercept, row.regresion_intercepto_gwh, delta=.00000051)
            self.assertEqual(len(pairs), row.n)

    def test_backtest_metrics_and_forecast_sum(self):
        forecast, metrics = r.read_forecast()
        history = read_monthly_data()[1]
        self.assertEqual(forecast.prevision_kwh.tolist(), history.loc[history.anio.eq(2025), "energia_kwh"].tolist())
        self.assertEqual(forecast.prevision_kwh.sum(), 49090662)
        self.assertTrue(forecast.observado.isna().all())
        backtest = r.read_backtest()
        for row in metrics.itertuples():
            data = backtest.loc[backtest.modelo.eq(row.modelo)]
            error = (data.observado_kwh - data.predicho_kwh).abs()
            np.testing.assert_allclose(error, data.error_absoluto_kwh, atol=.0051, rtol=0)
            self.assertAlmostEqual(error.mean(), row.mae_kwh, delta=.0051)
            self.assertAlmostEqual(error.sum() / data.observado_kwh.sum() * 100, row.wape_pct, delta=.0051)

    def check_bad_copy(self, name, mutate, reader):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(ROOT / "03_datos_procesados", root / "03_datos_procesados")
            shutil.copytree(ROOT / "05_resultados/tablas", root / "05_resultados/tablas")
            data = pd.read_csv(root / name)
            mutate(data).to_csv(root / name, index=False)
            with self.assertRaises((ValueError, KeyError)):
                reader(root)

    def test_reject_duplicate_course(self):
        self.check_bad_copy(r.ACADEMIC, lambda d: pd.concat([d, d.iloc[[0]]]), r.read_academic)

    def test_reject_zero_enrollment(self):
        self.check_bad_copy(r.ACADEMIC, lambda d: d.assign(matriculas=0), r.read_academic)

    def test_reject_missing_column(self):
        self.check_bad_copy(r.ACADEMIC, lambda d: d.drop(columns="energia_upv_kwh"), r.read_academic)

    def test_reject_null_value(self):
        self.check_bad_copy(r.ACADEMIC, lambda d: d.assign(energia_upv_kwh=float("nan")), r.read_academic)

    def test_reject_wrong_month_assignment(self):
        self.check_bad_copy(r.MONTH_AUDIT, lambda d: d.assign(mes=1), r.read_academic_months)

    def test_reject_misaligned_comparison(self):
        self.check_bad_copy(r.COMPARISON, lambda d: d.assign(matriculas=d.matriculas * 2), r.read_comparison)

    def test_reject_forecast_as_observed(self):
        self.check_bad_copy(r.FORECAST, lambda d: d.assign(observado=1), r.read_forecast)

    def test_reject_surface_2025_in_main(self):
        self.check_bad_copy(r.AREA, lambda d: d.assign(anio_natural=2025), r.read_area)


class FinalFigureTests(unittest.TestCase):
    def test_course_nulls_remain_gaps_and_units_separate(self):
        data = r.read_comparison()
        plot = course_figure(data, [(r.CHANGE_FIELDS[0], "Energía")], "%", bars=True)
        self.assertIsNone(plot.data[0].y[0])
        self.assertEqual(plot.layout.yaxis.title.text, "%")
        self.assertEqual(list(plot.data[0].x), list(r.COURSES))

    def test_heatmap_preserves_months_and_exact_hover_values(self):
        data = r.read_academic_months()
        plot = heatmap_figure(data)
        self.assertEqual(list(plot.data[0].x), ["Sep", "Oct", "Nov", "Dic", "Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago"])
        self.assertEqual(plot.data[0].customdata[0][0], data.energia_kwh.iloc[0])
        self.assertEqual(plot.data[0].z[0][0], data.energia_kwh.iloc[0] / 1e6)

    def test_surface_filter_matches_values(self):
        data = r.read_area().query("campus == 'GANDIA'")
        plot = area_figure(data, "energia_red_kwh_m2")
        self.assertEqual(len(plot.data), 1)
        self.assertEqual(list(plot.data[0].y), data.energia_red_kwh_m2.tolist())
        self.assertEqual(plot.layout.yaxis.title.text, "kWh/m²")

    def test_statistical_axes_and_versioned_line(self):
        data, stats = r.read_relationships()
        for differences, name in [(False, "niveles_por_curso"), (True, "cambios_entre_cursos")]:
            row = stats.loc[stats.comparacion.eq(name)].iloc[0]
            plot = relationship_figure(data, row, differences)
            self.assertEqual(len(plot.data[0].x), row.n)
            for x, y in zip(plot.data[1].x, plot.data[1].y):
                self.assertEqual(y, row.regresion_intercepto_gwh + row.regresion_pendiente_gwh_por_matricula * x)

    def test_forecast_dashed_separate_and_no_fake_confidence(self):
        forecast, _ = r.read_forecast()
        plot = forecast_figure(read_monthly_data()[1], forecast)
        self.assertEqual(len(plot.data[0].x), 132)
        self.assertEqual(len(plot.data[1].x), 12)
        self.assertEqual(plot.data[1].line.dash, "dash")
        self.assertEqual(plot.data[0].x[-1].year, 2025)
        self.assertEqual(plot.data[1].x[0].year, 2026)
        self.assertIsNone(plot.data[1].fill)


class FinalAppTests(unittest.TestCase):
    def app(self, page):
        app = AppTest.from_file(str(ROOT / "06_dashboard/app.py"), default_timeout=30).run()
        app.switch_page(f"vistas/{page}.py").run()
        return app

    def assert_clean(self, app):
        self.assertFalse(app.exception, list(app.exception))
        self.assertFalse(app.error, list(app.error))

    def test_seven_default_pages(self):
        for page in ["inicio", "energia", "campus", "ambiente", "matriculas", "fuentes", "hoja-de-ruta"]:
            with self.subTest(page=page):
                self.assert_clean(self.app(page))

    def test_all_energy_modes_and_forecast_table(self):
        app = self.app("energia")
        for mode, count in [("Por curso académico", 2), ("Serie mensual", 2), ("Estacionalidad", 1), ("Previsión 2026", 1)]:
            app.radio(key="energy-analysis").set_value(mode).run()
            self.assert_clean(app)
            self.assertEqual(len(app.get("plotly_chart")), count)
        monthly = app.dataframe[1].value
        self.assertEqual(monthly["Previsión · kWh"].str.replace(".", "", regex=False).astype(int).sum(), 49090662)
        self.assertEqual(monthly["Previsión · kWh"].iloc[0], "4.722.257")

    def test_enrollment_modes_and_statistics_filter(self):
        app = self.app("matriculas")
        for mode in ["Por matrícula", "Matrículas", "Base 100", "Variaciones", "Relación estadística"]:
            app.radio(key="enrollment-analysis").set_value(mode).run()
            self.assert_clean(app)
        app.selectbox(key="relationship-kind").set_value("Cambios entre cursos").run()
        plot = json.loads(app.get("plotly_chart")[0].proto.spec)
        self.assertEqual(len(plot["data"][0]["x"]), 9)
        self.assertIn("Cambio", plot["layout"]["xaxis"]["title"]["text"])
        self.assert_clean(app)

    def test_area_filters_and_empty_state(self):
        app = self.app("campus")
        app.multiselect(key="area-campus").set_value(["VERA"]).run()
        app.selectbox(key="area-indicator").set_value("energia_red_kwh_m2").run()
        plot = json.loads(app.get("plotly_chart")[0].proto.spec)
        self.assertEqual(plot["data"][0]["x"], list(range(2019, 2025)))
        self.assertEqual(plot["data"][0]["y"][-1], 57)
        app.multiselect(key="area-campus").set_value([]).run()
        self.assert_clean(app)
        self.assertEqual(len(app.get("plotly_chart")), 0)
        self.assertTrue(app.info)


if __name__ == "__main__":
    unittest.main()
