"""Local Sprint 1 application: streamlit run 06_dashboard/app.py."""
import pandas as pd
import streamlit as st

from componentes.ui import ASSETS, navigation
from data import read_annual_campus, read_enrollment, read_monthly_data
from paginas.contexto import home, roadmap, sources
from paginas.exploracion import campuses, energy, enrollment, environment

st.set_page_config(page_title="UPV Green Campus Analytics", layout="wide")
st.html(ASSETS / "dashboard.css")

pages = {
    "inicio": home,
    "energia": lambda: energy(read_monthly_data()[1]),
    "campus": lambda: campuses(read_monthly_data()[0], read_annual_campus()),
    "ambiente": lambda: environment(read_annual_campus()),
    "matriculas": lambda: enrollment(read_enrollment()),
    "fuentes": sources,
    "hoja-de-ruta": roadmap,
}
active = st.query_params.get("vista", "inicio")
if active not in pages:
    active = "inicio"
navigation(active)

try:
    pages[active]()
except (OSError, ValueError, KeyError, pd.errors.ParserError) as error:
    if active == "matriculas":
        enrollment(None)
    else:
        st.error("No se puede mostrar esta vista con los archivos disponibles.")
        st.caption(str(error))
st.html('<footer class="project-footer">UPV Green Campus Analytics · Proyecto estudiantil GPR · '
        'Jorge, Gonzalo y Hemma</footer>')
