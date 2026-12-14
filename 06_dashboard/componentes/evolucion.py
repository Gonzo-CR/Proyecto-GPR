"""Small neutral direction badges and accessible annual evolution tables."""
from html import escape

import pandas as pd
import streamlit as st

from componentes.formato import number, percent
from evolucion import annual_changes


def badge(value, reason="Sin comparación"):
    if pd.isna(value):
        return f'<span class="change-badge change-neutral">— {escape(reason)}</span>'
    direction = "up" if value > 0 else "down" if value < 0 else "neutral"
    arrow = "↑" if value > 0 else "↓" if value < 0 else "→"
    return f'<span class="change-badge change-{direction}">{arrow} {percent(value)}</span>'


def latest_changes(evolution, period, *, compact=False):
    if evolution.empty:
        return
    row = evolution.iloc[-1]
    previous = row.periodo_anterior
    reference = (f"respecto al curso anterior ({previous})" if period == "curso_academico" else
                 f"respecto al año anterior ({previous})") if previous else row.estado_interanual
    st.html(f'<div class="change-summary{" compact" if compact else ""}">'
            f'<div>{badge(row.variacion_interanual_pct, row.estado_interanual)}'
            f'<span>{escape(str(row[period]))} · interanual · {escape(reference)}</span></div>'
            f'<div>{badge(row.variacion_acumulada_pct, row.estado_acumulada)}'
            f'<span>Acumulada desde {escape(row.periodo_base)}</span></div></div>')


def evolution_table(evolution, period, unit, title, *, decimals=2):
    if evolution.empty:
        return
    base = evolution.periodo_base.iloc[0]
    headers = ["Periodo", f"Valor · {unit}", f"Diferencia · {unit}", "Variación interanual", f"Acumulada desde {base}"]
    rows = []
    for _, row in evolution.iterrows():
        cells = [escape(str(row[period])), number(row.valor, decimals),
                 number(row.diferencia_absoluta, decimals, signed=True),
                 badge(row.variacion_interanual_pct, row.estado_interanual),
                 badge(row.variacion_acumulada_pct, row.estado_acumulada)]
        rows.append("<tr>" + "".join(f'<td data-label="{escape(label)}">{value}</td>' for label, value in zip(headers, cells)) + "</tr>")
    st.html('<div class="evolution-table-wrap"><table class="evolution-table">'
            f'<caption>{escape(title)} · base {escape(base)}</caption><thead><tr>'
            + "".join(f'<th scope="col">{escape(h)}</th>' for h in headers)
            + '</tr></thead><tbody>' + "".join(rows) + '</tbody></table></div>')


def evolution_panel(data, period, field, unit, title, *, group=None, temporal="calendar", decimals=2, visible_periods=None):
    evolution = annual_changes(data, period, field, group=group, temporal=temporal)
    if visible_periods is not None:
        evolution = evolution.loc[evolution[period].isin(visible_periods)]
    st.markdown("**Evolución anual · variación interanual y acumulada**")
    st.caption("↑ Azul: aumento · ↓ Ocre: disminución · → Gris: sin cambio. El color indica dirección, no si el cambio es bueno o malo. —: comparación no definida.")
    parts = evolution.groupby(group, sort=False) if group else [(None, evolution)]
    for name, rows in parts:
        label = f"{title} · {str(name).title()}" if name is not None else title
        latest_changes(rows, period)
        evolution_table(rows, period, unit, label, decimals=decimals)
    st.caption("Interanual = (actual − anterior) / anterior × 100, solo entre periodos consecutivos con datos. "
               "Acumulada = (actual − base) / base × 100. Base: primer dato disponible de la serie indicada. "
               "Con denominador cero el porcentaje no está definido; no se imputan huecos.")
    return evolution
