"""Explicit Spanish formatting for every displayed table and numeric label."""
from decimal import Decimal, ROUND_HALF_UP

import pandas as pd


def number(value, decimals=2, *, signed=False):
    if pd.isna(value):
        return "—"
    rounded = Decimal(str(value)).quantize(Decimal(1).scaleb(-decimals), rounding=ROUND_HALF_UP)
    if rounded == 0:
        rounded = abs(rounded)
    text = f"{rounded:,.{decimals}f}".replace(",", "_").replace(".", ",").replace("_", ".")
    return ("+" if signed and rounded > 0 else "") + text


def percent(value):
    return "—" if pd.isna(value) else number(value, signed=True) + " %"


def format_frame(data):
    """Display-only strings: the original numeric frame remains unchanged."""
    displayed = data.copy()
    for column in displayed:
        if not pd.api.types.is_numeric_dtype(data[column]):
            displayed[column] = data[column].fillna("—")
            continue
        name = column.lower()
        if name in {"anio", "anio_natural", "mes", "orden_mes", "meses_energia", "meses_evaluados", "n", "fila_origen"}:
            displayed[column] = data[column].map(lambda v: "—" if pd.isna(v) else str(int(v)))
        elif "wape" in name:
            displayed[column] = data[column].map(lambda v: number(v) + " %" if pd.notna(v) else "—")
        elif "pct" in name or "%" in name:
            displayed[column] = data[column].map(percent)
        else:
            decimals = (2 if "mae" in name else 9 if "pendiente" in name else 6 if "intercepto" in name or name in {"pearson_r", "r_cuadrado"}
                        else 5 if "tco2" in name else 0 if "matriculas" in name and "indice" not in name and "por" not in name
                        else 0 if "kwh" in name and "m2" not in name and "trabajador" not in name and "matricula" not in name
                        else 3 if "gwh" in name else 2)
            displayed[column] = data[column].map(lambda v: number(v, decimals))
    return displayed
