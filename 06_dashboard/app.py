"""Entry point for the final GPR dashboard."""
import pandas as pd
import streamlit as st

from componentes.ui import ASSETS, navigation

st.set_page_config(page_title="UPV Green Campus Analytics", layout="wide")

pages = {
    "inicio": st.Page("vistas/inicio.py", title="Inicio", default=True),
    "energia": st.Page("vistas/energia.py", title="Energía UPV"),
    "campus": st.Page("vistas/campus.py", title="Campus"),
    "ambiente": st.Page("vistas/ambiente.py", title="Medio ambiente"),
    "matriculas": st.Page("vistas/matriculas.py", title="Matrículas"),
    "fuentes": st.Page("vistas/fuentes.py", title="Fuentes"),
    "hoja-de-ruta": st.Page("vistas/hoja-de-ruta.py", title="Resultados y conclusiones"),
}
active = st.navigation(list(pages.values()), position="hidden")

# Keep bookmarks to the original query-string routes working.
legacy_view = st.query_params.get("vista")
if active.url_path == "" and legacy_view in pages and legacy_view != "inicio":
    st.switch_page(pages[legacy_view])

st.html(ASSETS / "dashboard.css")
navigation(pages.values())
try:
    active.run()
except (OSError, ValueError, KeyError, pd.errors.ParserError):
    st.error("Esta sección no se puede mostrar con los archivos disponibles.")
st.html('<footer class="project-footer">Proyecto académico de Gestión de Proyectos · '
        'Grado en Ciencia de Datos, UPV</footer>')
