"""Cached, validated readers for the versioned Sprint 2 results.

No analysis is fitted here. Each table keeps its own temporal key and units.
Nulls are allowed only where the published contract explicitly requires them.
"""
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
COURSES = tuple(f"{y}-{str(y + 1)[-2:]}" for y in range(2015, 2025))
INTEGRATION = "03_datos_procesados/integracion/"
TABLES = "05_resultados/tablas/"
ACADEMIC = INTEGRATION + "dataset_upv_por_curso_academico.csv"
MONTH_AUDIT = INTEGRATION + "auditoria_energia_meses_por_curso.csv"
COMPARISON = TABLES + "SCRUM-58_comparacion_absoluta_normalizada.csv"
AREA = TABLES + "SCRUM-59_superficie_2019_2024.csv"
AREA_AUDIT = TABLES + "SCRUM-59_revision_2025.csv"
RELATIONS = TABLES + "SCRUM-65_series_comparables.csv"
STATISTICS = TABLES + "SCRUM-65_correlacion_regresion.csv"
BACKTEST = TABLES + "SCRUM-70_backtest_2022_2025.csv"
METRICS = TABLES + "SCRUM-70_metricas_modelos.csv"
FORECAST = TABLES + "SCRUM-70_prevision_mensual_2026.csv"
INDEX_FIELDS = ("indice_energia_base_100", "indice_matriculas_base_100",
                "indice_kwh_por_matricula_base_100")
CHANGE_FIELDS = ("variacion_energia_anual_pct", "variacion_matriculas_anual_pct",
                 "variacion_kwh_por_matricula_anual_pct")
MODELS = {"estacional_ingenua", "media_ultimos_12"}


def _read(root, name, keys, numeric, nullable=()):
    data = pd.read_csv(Path(root) / name, float_precision="round_trip")
    required = set(keys) | set(numeric)
    if not required.issubset(data.columns):
        raise ValueError(f"{name}: faltan columnas {sorted(required - set(data))}")
    if data[list(keys)].isna().any().any() or data.duplicated(list(keys)).any():
        raise ValueError(f"{name}: claves nulas o repetidas")
    for column in numeric:
        data[column] = pd.to_numeric(data[column], errors="raise")
        if np.isinf(data[column]).any():
            raise ValueError(f"{name}: valores infinitos")
        if column not in nullable and data[column].isna().any():
            raise ValueError(f"{name}: nulos inesperados en {column}")
    return data.sort_values(list(keys)).reset_index(drop=True)


def _courses(data):
    if tuple(data.curso_academico) != COURSES:
        raise ValueError("Cobertura académica distinta de los diez cursos completos")


@st.cache_data(show_spinner=False)
def read_academic(root=ROOT):
    data = _read(root, ACADEMIC, ["curso_academico"],
                 ["meses_energia", "energia_upv_kwh", "matriculas", "kwh_por_matricula"])
    _courses(data)
    if not {"inicio", "fin", "criterio_temporal"}.issubset(data.columns):
        raise ValueError("Faltan límites o criterio temporal del curso")
    if not data.criterio_temporal.eq("septiembre-agosto").all():
        raise ValueError("Criterio temporal académico incompatible")
    if not data.meses_energia.eq(12).all() or not data.matriculas.gt(0).all():
        raise ValueError("Curso incompleto o matrícula no positiva")
    if not data.matriculas.mod(1).eq(0).all() or not data.energia_upv_kwh.gt(0).all():
        raise ValueError("Recuentos o energía no válidos")
    for row, year in zip(data.itertuples(), range(2015, 2025)):
        if row.inicio != f"{year}-09" or row.fin != f"{year + 1}-08":
            raise ValueError("Límites de curso incompatibles con septiembre–agosto")
    if not np.allclose(data.energia_upv_kwh / data.matriculas, data.kwh_por_matricula,
                       rtol=0, atol=1e-8):
        raise ValueError("Indicador por matrícula inconsistente")
    return data


@st.cache_data(show_spinner=False)
def read_comparison(root=ROOT):
    fields = ["energia_upv_kwh", "energia_upv_gwh", "matriculas", "kwh_por_matricula",
              *INDEX_FIELDS, *CHANGE_FIELDS]
    data = _read(root, COMPARISON, ["curso_academico"], fields, CHANGE_FIELDS)
    _courses(data)
    academic = read_academic(root)
    for column in ("energia_upv_kwh", "matriculas"):
        if not np.allclose(data[column], academic[column], rtol=0, atol=1e-6):
            raise ValueError("Tabla comparativa incompatible con el dataset académico")
    if not np.allclose(data.kwh_por_matricula, academic.kwh_por_matricula, atol=.0051, rtol=0):
        raise ValueError("Ratio comparativo distinto de la referencia académica")
    for column in CHANGE_FIELDS:
        if not pd.isna(data[column].iloc[0]) or data[column].iloc[1:].isna().any():
            raise ValueError("Variaciones: solo el primer curso carece de precedente")
    return data


@st.cache_data(show_spinner=False)
def read_academic_months(root=ROOT):
    data = _read(root, MONTH_AUDIT, ["curso_academico", "orden_mes"],
                 ["anio", "mes", "energia_kwh"])
    if len(data) != 120 or data.duplicated(["anio", "mes"]).any() or not data.energia_kwh.gt(0).all():
        raise ValueError("Auditoría mensual incompleta o repetida")
    for year, course in zip(range(2015, 2025), COURSES):
        rows = data.loc[data.curso_academico.eq(course)]
        expected = [(year + (m < 9), m) for m in [9, 10, 11, 12, 1, 2, 3, 4, 5, 6, 7, 8]]
        if (rows.orden_mes.tolist() != list(range(1, 13))
                or list(zip(rows.anio, rows.mes)) != expected):
            raise ValueError("Asignación mensual incompatible con septiembre–agosto")
    totals = data.groupby("curso_academico").energia_kwh.sum()
    if not np.allclose(totals, read_academic(root).energia_upv_kwh, rtol=0, atol=1e-6):
        raise ValueError("Los meses no suman el consumo académico")
    return data


@st.cache_data(show_spinner=False)
def read_area(root=ROOT, audit=False):
    name = AREA_AUDIT if audit else AREA
    data = _read(root, name, ["anio_natural", "campus"],
                 ["energia_total_kwh_m2", "energia_red_kwh_m2"])
    expected = {(y, c) for y in ([2025] if audit else range(2019, 2025))
                for c in ("VERA", "GANDIA", "ALCOI")}
    if set(zip(data.anio_natural, data.campus)) != expected:
        raise ValueError("Cobertura por superficie incompatible")
    if not data[["energia_total_kwh_m2", "energia_red_kwh_m2"]].ge(0).all().all():
        raise ValueError("Ratio por superficie negativo")
    if "alerta_calidad" not in data:
        raise ValueError("Faltan alertas de calidad")
    return data


@st.cache_data(show_spinner=False)
def read_relationships(root=ROOT):
    series = _read(root, RELATIONS, ["curso_academico"],
                   ["matriculas", "energia_upv_gwh", "delta_matriculas", "delta_energia_upv_gwh"],
                   ["delta_matriculas", "delta_energia_upv_gwh"])
    _courses(series)
    academic = read_academic(root)
    if not np.allclose(series.matriculas, academic.matriculas, atol=0, rtol=0) or not np.allclose(
            series.energia_upv_gwh, academic.energia_upv_kwh / 1e6, atol=1e-8, rtol=0):
        raise ValueError("Pares estadísticos incompatibles con los cursos académicos")
    for delta, original in (("delta_matriculas", "matriculas"), ("delta_energia_upv_gwh", "energia_upv_gwh")):
        if not pd.isna(series[delta].iloc[0]) or not np.allclose(
                series[delta].iloc[1:], series[original].diff().iloc[1:], atol=1e-8, rtol=0):
            raise ValueError("Diferencias estadísticas incompletas o incompatibles")
    stats = _read(root, STATISTICS, ["comparacion"],
                  ["n", "pearson_r", "regresion_pendiente_gwh_por_matricula",
                   "regresion_intercepto_gwh", "r_cuadrado"])
    if set(stats.comparacion) != {"niveles_por_curso", "cambios_entre_cursos"}:
        raise ValueError("Comparaciones estadísticas incompletas")
    for _, row in stats.iterrows():
        expected = 10 if row.comparacion == "niveles_por_curso" else 9
        if row.n != expected or not -1 <= row.pearson_r <= 1 or not 0 <= row.r_cuadrado <= 1:
            raise ValueError("Resumen estadístico no válido")
    return series, stats


@st.cache_data(show_spinner=False)
def read_forecast(root=ROOT):
    forecast = _read(root, FORECAST, ["anio", "mes"], ["prevision_kwh", "observado"], ["observado"])
    metrics = _read(root, METRICS, ["modelo"], ["meses_evaluados", "mae_kwh", "wape_pct"])
    if "modelo" not in forecast:
        raise ValueError("Falta el identificador de modelo de previsión")
    if not metrics[["mae_kwh", "wape_pct"]].ge(0).all().all():
        raise ValueError("Errores de evaluación negativos")
    if (len(forecast) != 12 or not forecast.anio.eq(2026).all()
            or forecast.mes.tolist() != list(range(1, 13))
            or not forecast.observado.isna().all()
            or not forecast.prevision_kwh.gt(0).all()
            or not forecast.modelo.eq("estacional_ingenua").all()):
        raise ValueError("La previsión debe contener doce meses no observados de 2026")
    if set(metrics.modelo) != MODELS or not metrics.meses_evaluados.eq(48).all():
        raise ValueError("Evaluación de modelos incompleta")
    return forecast, metrics


@st.cache_data(show_spinner=False)
def read_backtest(root=ROOT):
    data = _read(root, BACKTEST, ["modelo", "anio", "mes"],
                 ["observado_kwh", "predicho_kwh", "error_absoluto_kwh"])
    expected = {(m, y, month) for m in MODELS for y in range(2022, 2026) for month in range(1, 13)}
    if set(zip(data.modelo, data.anio, data.mes)) != expected:
        raise ValueError("Backtesting incompleto")
    return data
