"""Annual change contracts, independent of presentation and Streamlit.

Consecutive means one natural year or one complete academic course. Missing
values and zero denominators never become invented zero-percent changes.
"""
import re

import numpy as np
import pandas as pd


def _ordinal(value, temporal):
    if temporal == "academic":
        match = re.fullmatch(r"(\d{4})-(\d{2})", str(value))
        if not match or int(match[2]) != (int(match[1]) + 1) % 100:
            raise ValueError("Curso académico inválido")
        return int(match[1])
    if temporal != "calendar":
        raise ValueError("Debe indicarse año natural o curso académico")
    number = float(value)
    if not np.isfinite(number) or not number.is_integer() or not 1900 <= number <= 2200:
        raise ValueError("Año natural inválido")
    return int(number)


def annual_changes(data, period, field, *, group=None, temporal="calendar"):
    """Return source rows plus exact values, differences, percentages and reasons.

The cumulative base is the first non-null observation in each source series,
including a zero if it is the first observation. A missing year breaks YoY,
but does not silently rebase cumulative changes. Filtering should follow this
calculation if the full-series base is to be preserved.
"""
    keys = [*([group] if group else []), period]
    if not set([*keys, field]).issubset(data.columns):
        raise ValueError("Faltan claves o valores del indicador")
    if data[keys].isna().any().any() or data.duplicated(keys).any():
        raise ValueError("Claves nulas o repetidas en la evolución anual")
    result = data.copy()
    result["valor"] = pd.to_numeric(result[field], errors="raise")
    if np.isinf(result.valor).any() or result.valor.dropna().lt(0).any():
        raise ValueError("Indicador anual negativo o infinito")
    result["_orden"] = result[period].map(lambda v: _ordinal(v, temporal))
    result = result.sort_values([*([group] if group else []), "_orden"]).reset_index(drop=True)
    for column in ("diferencia_absoluta", "variacion_interanual_pct", "variacion_acumulada_pct", "valor_base"):
        result[column] = float("nan")
    result["periodo_base"] = ""
    result["periodo_anterior"] = ""
    result["estado_interanual"] = "Sin dato"
    result["estado_acumulada"] = "Sin dato"
    parts = result.groupby(group, sort=False) if group else [(None, result)]
    for _, rows in parts:
        valid = rows.loc[rows.valor.notna()]
        if valid.empty:
            continue
        base = valid.iloc[0]
        result.loc[rows.index, "periodo_base"] = str(base[period])
        result.loc[rows.index, "valor_base"] = base.valor
        previous = None
        for index, row in rows.iterrows():
            if pd.notna(row.valor):
                result.at[index, "estado_acumulada"] = "Base cero: porcentaje no definido"
                if base.valor != 0:
                    result.at[index, "variacion_acumulada_pct"] = (row.valor - base.valor) / base.valor * 100
                    result.at[index, "estado_acumulada"] = "Año base" if index == base.name else "Comparable"
                result.at[index, "estado_interanual"] = "Sin periodo anterior comparable"
                if index == base.name:
                    result.at[index, "estado_interanual"] = "Año base · sin periodo anterior"
                elif previous is not None and row._orden - previous._orden == 1 and pd.notna(previous.valor):
                    result.at[index, "periodo_anterior"] = str(previous[period])
                    result.at[index, "diferencia_absoluta"] = row.valor - previous.valor
                    if previous.valor == 0:
                        result.at[index, "estado_interanual"] = "Base cero: porcentaje no definido"
                    else:
                        result.at[index, "variacion_interanual_pct"] = (row.valor - previous.valor) / previous.valor * 100
                        result.at[index, "estado_interanual"] = "Comparable"
            previous = row
    return result.drop(columns="_orden")


def academic_comparison(academic):
    """Full precision display calculations; published SCRUM-58 remains untouched."""
    data = academic.sort_values("curso_academico").reset_index(drop=True).copy()
    data["energia_upv_gwh"] = data.energia_upv_kwh / 1e6
    specifications = (
        ("energia_upv_kwh", "indice_energia_base_100", "variacion_energia_anual_pct"),
        ("matriculas", "indice_matriculas_base_100", "variacion_matriculas_anual_pct"),
        ("kwh_por_matricula", "indice_kwh_por_matricula_base_100", "variacion_kwh_por_matricula_anual_pct"),
    )
    for field, index, change in specifications:
        evolution = annual_changes(data, "curso_academico", field, temporal="academic")
        data[index] = evolution.variacion_acumulada_pct + 100
        data[change] = evolution.variacion_interanual_pct
        data["acumulada_" + field] = evolution.variacion_acumulada_pct
    return data
