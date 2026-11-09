"""Shared presentation and chart evidence."""
from html import escape
from pathlib import Path

import streamlit as st

from componentes.charts import figure

ASSETS = Path(__file__).resolve().parents[1] / "recursos"
RESOURCE_URL = "https://www.upv.es/contenidos/PORTRANSV4/info/1157767normalv.html"
EMISSIONS_URL = "https://www.upv.es/contenidos/PORTRANSV4/info/1157852normalc.html"
ENROLLMENT_URL = "https://upvtransparent.upv.es/es/dataset/numero-alumnos-matriculados"

NAV = (
    ("inicio", "Inicio"), ("energia", "Energía UPV"), ("campus", "Campus"),
    ("ambiente", "Medio ambiente"), ("matriculas", "Matrículas"),
    ("fuentes", "Fuentes"), ("hoja-de-ruta", "Próximos pasos"),
)


def navigation(active):
    links = "".join(
        f'<a href="?vista={key}" target="_self"{" aria-current=page" if key == active else ""}>{label}</a>'
        for key, label in NAV
    )
    st.html(f"""
    <div class="masthead">
      <a class="brand" href="?vista=inicio" target="_self"><span class="brand-mark">GC</span>
        <span>GREEN CAMPUS<span class="brand-sub">ANALYTICS / UPV</span></span></a>
      <nav aria-label="Vistas del observatorio">{links}</nav>
    </div>
    """)


def heading(section, title, subtitle):
    st.html(f'<p class="eyebrow">{escape(section)}</p><h1 class="view-title">{escape(title)}</h1>'
            f'<p class="view-subtitle">{escape(subtitle)}</p>')


def chart(key, title, data, field, unit, filename, reading, limitation,
          *, source=RESOURCE_URL, x="anio", bars=False, height=355):
    st.subheader(title)
    available = data.loc[data[field].notna()]
    if available.empty:
        st.info("No hay observaciones disponibles para esta selección.")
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
            st.caption("Hay periodos o campus sin observación; no se imputan valores.")
        if "campus" in data:
            sparse = [str(campus).capitalize() for campus, count
                      in available["campus"].value_counts().items() if count < 3]
            absent = sorted(set(data["campus"]) - set(available["campus"]))
            if sparse:
                st.caption("Cobertura escasa: " + ", ".join(sparse) + ".")
            if absent:
                st.caption("Sin observaciones: " + ", ".join(c.title() for c in absent) + ".")
    st.markdown(f"**Lectura.** {reading}\n\n"
                f"**Fuente y límites.** `{filename}` · [Catálogo UPV]({source}). {limitation}")
    with st.expander("Datos del gráfico"):
        keys = [col for col in ("anio", "mes", "campus", "curso_inicio") if col in data]
        lineage = [col for col in ("campus_original", "archivo_origen", "fila_origen") if col in data]
        st.dataframe(data[[*keys, field, *lineage]], hide_index=True, width="stretch",
                     column_config={field: st.column_config.NumberColumn(f"{field} · {unit}",
                                                                         format="localized")})
