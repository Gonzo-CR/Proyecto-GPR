"""Views for energy, campuses, environment and enrollments."""
import streamlit as st

from componentes.ui import EMISSIONS_URL, ENROLLMENT_URL, RESOURCE_URL, chart, heading
from data import ANNUAL_FILE, CAMPUS_FILE, CAMPUSES, CAMPUS_LABEL, MASTER_FILE, UPV_FILE, YEARS, select

INDICATORS = {
    "energia_total_kwh_m2": (
        "Consumo energético total por superficie construida", "kWh/m²", RESOURCE_URL,
        "Compara el consumo total por metro cuadrado entre campus. Hay registros desde 2019.",
        "El archivo ya contiene el valor en kWh/m²."),
    "energia_red_kwh_m2": (
        "Consumo de electricidad de la red por superficie construida", "kWh/m²", RESOURCE_URL,
        "Consulta cuánta electricidad de la red se consumió por metro cuadrado de superficie construida.",
        "La serie cubre solo la electricidad procedente de la red. El consumo total tiene su propia gráfica."),
    "renovable_kwh_trabajador": (
        "Energía renovable generada por trabajador", "kWh/trabajador", RESOURCE_URL,
        "Selecciona un campus para seguir los kWh de energía renovable generados por trabajador.",
        "El indicador mide energía por trabajador. Los años disponibles varían por campus."),
    "emisiones_indirectas_tco2e_trabajador": (
        "Emisiones indirectas de gases de efecto invernadero por trabajador", "t CO₂e/trabajador", EMISSIONS_URL,
        "Desde 2018 se pueden consultar las emisiones asociadas al consumo eléctrico, en toneladas de CO₂ equivalente por trabajador.",
        "Las cifras ya están expresadas por trabajador en el archivo."),
    "emisiones_directas_tco2e_trabajador": (
        "Emisiones directas de gases de efecto invernadero por trabajador", "t CO₂e/trabajador", EMISSIONS_URL,
        "Compara las emisiones que proceden del consumo de combustibles. La unidad es toneladas de CO₂ equivalente por trabajador.",
        "Las emisiones indirectas asociadas a la electricidad se consultan en su propia gráfica."),
    "superficie_m2_trabajador": (
        "Superficie construida por trabajador", "m²/trabajador", RESOURCE_URL,
        "Consulta los metros cuadrados construidos por trabajador. El hueco de 2020 se ve en los tres campus.",
        "El archivo carece de valores para 2020."),
}


INDICATOR_LABELS = dict(zip(INDICATORS, (
    "Energía total por superficie", "Electricidad de red por superficie",
    "Energía renovable por trabajador", "Emisiones indirectas por trabajador",
    "Emisiones directas por trabajador", "Superficie por trabajador",
)))


def campus_selector(key):
    return st.multiselect("Campus", CAMPUSES, default=list(CAMPUSES),
                          format_func=CAMPUS_LABEL.__getitem__, key=key)


def energy(upv):
    heading("Consumo energético de la UPV",
            "Consulta la serie de toda la universidad y elige un año para ver sus doce meses.")
    chart("upv-history", "Consumo mensual entre 2015 y 2025",
          upv, "energia_kwh", "kWh", UPV_FILE, x="fecha",
          reading="Cada punto recoge el consumo de un mes en kWh. Acerca la gráfica para comparar periodos concretos.",
          limitation="La serie procede del archivo del conjunto de la universidad.")
    st.divider()
    year = st.selectbox("Año", YEARS, index=len(YEARS) - 1, key="upv-year", width=200)
    chart("upv-year-detail", f"Los doce meses de {year}",
          select(upv, year=year), "energia_kwh", "kWh", UPV_FILE, x="mes", bars=True,
          reading="Cambia el año para comparar sus meses. Cada barra parte de cero y muestra el consumo en kWh.",
          limitation="Las barras muestran los doce registros mensuales del archivo.")


def campuses(monthly, annual):
    heading("Consumo por campus",
            "Compara Vera, Gandia y Alcoi en la misma escala o consulta el detalle de cada campus.")
    left, right = st.columns([1, 3])
    with left:
        year = st.selectbox("Año de la serie mensual", YEARS, index=len(YEARS) - 1, key="campus-year")
    with right:
        chosen = campus_selector("campus-choice")
    chart("campus-monthly", f"Consumo mensual en {year}",
          select(monthly, year=year, campuses=chosen), "energia_kwh", "kWh", CAMPUS_FILE, x="mes",
          reading="Elige uno o varios campus. Las líneas comparten escala y muestran el consumo de cada mes en kWh.",
          limitation="La comparación usa el consumo registrado de cada campus, sin ajustar por su superficie.")
    st.divider()
    chart("campus-annual", "Consumo anual entre 2015 y 2025",
          select(annual, campuses=chosen), "energia_anual_kwh", "kWh", ANNUAL_FILE,
          reading="Cada punto es el consumo anual en kWh de un campus. El selector de campus también se aplica aquí.",
          limitation="Se usa el consumo anual ya registrado. El selector de año solo cambia las series mensuales.")
    st.divider()
    st.subheader(f"Detalle mensual por campus en {year}")
    st.caption("Cada panel tiene su propia escala. Para comparar consumos entre campus, usa la gráfica mensual común.")
    for column, campus in zip(st.columns(3), CAMPUSES):
        with column:
            chart(f"small-{campus}", CAMPUS_LABEL[campus],
                  select(monthly, year=year, campuses=[campus]), "energia_kwh", "kWh",
                  CAMPUS_FILE, x="mes", height=246,
                  reading=f"Doce registros mensuales de {year}, en kWh.",
                  limitation="Este panel depende del año elegido y siempre muestra su campus.")


def environment(annual):
    heading("Indicadores ambientales",
            "Elige un indicador y los campus que quieras comparar. La cobertura cambia según la serie.")
    left, right = st.columns(2)
    with left:
        field = st.selectbox("Indicador", tuple(INDICATORS),
                             format_func=INDICATOR_LABELS.__getitem__, key="indicator")
    with right:
        chosen = campus_selector("environment-campus")
    title, unit, source, reading, limitation = INDICATORS[field]
    chart(f"env-{field}", title, select(annual, campuses=chosen), field, unit, ANNUAL_FILE,
          reading=reading, limitation=limitation,
          source=source)


def enrollment(data):
    heading("Matrículas registradas",
            "Datos de grado y máster del curso 2015-16 al 2024-25.")
    if data is None:
        st.warning("Serie de matrículas pendiente de validación para esta copia.")
        return
    chart("enrollments", "Matrículas por curso académico", data,
          "matriculas_inicio", "matrículas", MASTER_FILE, x="curso_inicio",
          reading="Cada punto es el recuento de matrículas de un curso. La serie nos da contexto antes de estudiar si puede compararse con los datos de energía.",
          limitation="La fuente cuenta matrículas por titulación y centro. Una persona puede figurar en más de una matrícula. "
                     "La serie se presenta para toda la UPV y por curso académico.",
          source=ENROLLMENT_URL)
