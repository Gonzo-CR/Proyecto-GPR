"""Shared presentation and chart evidence."""
from html import escape
from pathlib import Path

import streamlit as st

from componentes.charts import figure

ASSETS = Path(__file__).resolve().parents[1] / "recursos"
RESOURCE_URL = "https://www.upv.es/contenidos/PORTRANSV4/info/1157767normalv.html"
EMISSIONS_URL = "https://www.upv.es/contenidos/PORTRANSV4/info/1157852normalc.html"
ENROLLMENT_URL = "https://upvtransparent.upv.es/es/dataset/numero-alumnos-matriculados"

def navigation(pages):
    with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center",
                      gap="small", key="masthead"):
        st.html("""
        <div class="brand">
          <span>Green Campus<span class="brand-sub">Proyecto GPR · UPV</span></span>
        </div>
        """, width="content")
        with st.container(horizontal=True, gap=None, width="content", key="site-nav"):
            for page in pages:
                st.page_link(page, width="content")


def heading(title, subtitle):
    st.html(f'<header class="view-heading"><h1 class="view-title">{escape(title)}</h1>'
            f'<p class="view-subtitle">{escape(subtitle)}</p></header>')


def chart(key, title, data, field, unit, filename, reading, limitation,
          *, source=RESOURCE_URL, x="anio", bars=False, height=355):
    st.subheader(title)
    st.markdown(reading)
    available = data.loc[data[field].notna()]
    if available.empty:
        st.info("La selección actual no tiene datos.")
    else:
        observed_periods = available["curso_inicio"] if x == "curso_inicio" else available["anio"]
        first, last = observed_periods.min(), observed_periods.max()
        coverage = str(first) if first == last else f"{first}–{last}"
        st.caption(f"{coverage} · {len(available)} observaciones disponibles · {unit}")
        st.plotly_chart(figure(data, field, unit, x=x, bars=bars, height=height),
                        theme=None, width="stretch", key=key,
                        config={"displaylogo": False, "scrollZoom": False,
                                "modeBarButtonsToRemove": ["lasso2d", "select2d"]})
        if len(available) < len(data):
            st.caption("Los huecos indican periodos o campus sin datos.")
        if "campus" in data:
            sparse = [str(campus).capitalize() for campus, count
                      in available["campus"].value_counts().items() if count < 3]
            absent = sorted(set(data["campus"]) - set(available["campus"]))
            if sparse:
                st.caption("Con menos de tres registros: " + ", ".join(sparse) + ".")
            if absent:
                st.caption("Sin observaciones: " + ", ".join(c.title() for c in absent) + ".")
    with st.expander("Datos del gráfico"):
        st.markdown(f"{limitation}\n\nArchivo preparado: `{filename}`. [Fuente original de la UPV]({source}).")
        keys = [col for col in ("anio", "mes", "campus", "curso_inicio") if col in data]
        lineage = [col for col in ("campus_original", "archivo_origen", "fila_origen") if col in data]
        st.dataframe(data[[*keys, field, *lineage]], hide_index=True, width="stretch",
                     column_config={field: st.column_config.NumberColumn(f"{field} · {unit}",
                                                                         format="localized")})
