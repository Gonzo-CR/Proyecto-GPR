"""Views for energy, campuses, environment and enrollments."""
import streamlit as st

from componentes.ui import EMISSIONS_URL, ENROLLMENT_URL, RESOURCE_URL, chart, heading
from data import ANNUAL_FILE, CAMPUS_FILE, CAMPUSES, CAMPUS_LABEL, MASTER_FILE, UPV_FILE, YEARS, select

INDICATORS = {
    "energia_total_kwh_m2": (
        "Consumo energético total por superficie construida", "kWh/m²", RESOURCE_URL,
        "La serie contextualiza el consumo total respecto a la superficie construida.",
        "El valor en kWh/m² ya está preparado en el CSV; la cobertura comienza en 2019."),
    "energia_red_kwh_m2": (
        "Consumo de electricidad de la red por superficie construida", "kWh/m²", RESOURCE_URL,
        "La serie relaciona el consumo de electricidad de la red con la superficie construida.",
        "El indicador se limita a la electricidad procedente de la red."),
    "renovable_kwh_trabajador": (
        "Energía renovable generada por trabajador", "kWh/trabajador", RESOURCE_URL,
        "La serie muestra la generación renovable registrada por trabajador de cada campus.",
        "No es generación total ni un porcentaje renovable; la cobertura depende del campus."),
    "emisiones_indirectas_tco2e_trabajador": (
        "Emisiones indirectas de gases de efecto invernadero por trabajador", "t CO₂e/trabajador", EMISSIONS_URL,
        "La serie presenta emisiones indirectas asociadas a electricidad por trabajador.",
        "Hay datos desde 2018. No son emisiones totales ni emisiones por estudiante."),
    "emisiones_directas_tco2e_trabajador": (
        "Emisiones directas de gases de efecto invernadero por trabajador", "t CO₂e/trabajador", EMISSIONS_URL,
        "La serie muestra las emisiones directas derivadas de combustibles por trabajador.",
        "No se combina con las emisiones indirectas ni se estima un total."),
    "superficie_m2_trabajador": (
        "Superficie construida por trabajador", "m²/trabajador", RESOURCE_URL,
        "La serie da contexto sobre superficie construida en relación con el personal.",
        "El año 2020 no está disponible; se conserva el hueco."),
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
    heading("01 / ENERGÍA", "Consumo energético de la UPV",
            "Serie mensual del conjunto de la universidad.")
    chart("upv-history", "Evolución del consumo mensual de energía de la UPV (2015–2025)",
          upv, "energia_kwh", "kWh", UPV_FILE, x="fecha",
          reading="Cada punto es un mes natural en el eje horizontal y su consumo en kWh en el vertical. "
                  "La secuencia permite observar cambios en el tiempo.",
          limitation="No se suman campus ni se calculan tendencias o causas.")
    st.divider()
    year = st.selectbox("Año", YEARS, index=len(YEARS) - 1, key="upv-year", width=200)
    chart("upv-year-detail", "Consumo mensual de energía en el año seleccionado",
          select(upv, year=year), "energia_kwh", "kWh", UPV_FILE, x="mes", bars=True,
          reading="Cada barra corresponde al consumo de un mes del año seleccionado. "
                  "Los meses están en orden natural y las barras parten de cero.",
          limitation="Son doce valores mensuales del archivo, no un total anual calculado.")


def campuses(monthly, annual):
    heading("02 / TERRITORIO", "Consumo por campus",
            "Vera, Gandia y Alcoi, con los valores de cada serie conservados.")
    left, right = st.columns([1, 3])
    with left:
        year = st.selectbox("Año de la serie mensual", YEARS, index=len(YEARS) - 1, key="campus-year")
    with right:
        chosen = campus_selector("campus-choice")
    chart("campus-monthly", "Evolución mensual del consumo energético por campus",
          select(monthly, year=year, campuses=chosen), "energia_kwh", "kWh", CAMPUS_FILE, x="mes",
          reading="Los meses están en el eje horizontal. Las líneas comparan el consumo registrado "
                  "en kWh para los campus seleccionados en una escala común.",
          limitation="El tamaño de los campus no se normaliza ni se usa para explicar diferencias.")
    st.divider()
    chart("campus-annual", "Consumo energético anual por campus",
          select(annual, campuses=chosen), "energia_anual_kwh", "kWh", ANNUAL_FILE,
          reading="Cada punto corresponde a un año natural y al consumo anual ya registrado para un campus.",
          limitation="El selector de año solo afecta a las vistas mensuales. No se suman meses en esta vista.")
    st.divider()
    st.subheader("Explora cada campus por separado")
    st.caption(f"{year} · Escalas verticales independientes: no compares alturas entre paneles.")
    for column, campus in zip(st.columns(3), CAMPUSES):
        with column:
            chart(f"small-{campus}", CAMPUS_LABEL[campus],
                  select(monthly, year=year, campuses=[campus]), "energia_kwh", "kWh",
                  CAMPUS_FILE, x="mes", height=246,
                  reading=f"Consumo en kWh de {CAMPUS_LABEL[campus]} por mes del año {year}. "
                          "La escala propia hace visibles las oscilaciones dentro del campus.",
                  limitation="El filtro de campus se aplica a las dos gráficas comparativas.")


def environment(annual):
    heading("03 / MEDIO AMBIENTE", "Indicadores ambientales",
            "Consulta un indicador y su unidad para los campus seleccionados.")
    left, right = st.columns(2)
    with left:
        field = st.selectbox("Indicador", tuple(INDICATORS),
                             format_func=INDICATOR_LABELS.__getitem__, key="indicator")
    with right:
        chosen = campus_selector("environment-campus")
    title, unit, source, reading, limitation = INDICATORS[field]
    chart(f"env-{field}", title, select(annual, campuses=chosen), field, unit, ANNUAL_FILE,
          reading=f"El eje horizontal muestra el año natural y el vertical, el valor en {unit}. {reading}",
          limitation=f"{limitation} Los huecos no son ceros y no se conectan a través de ellos.",
          source=source)


def enrollment(data):
    heading("04 / CONTEXTO", "Matrículas registradas",
            "Serie académica independiente del consumo energético.")
    if data is None:
        st.warning("Serie de matrículas pendiente de validación para esta copia.")
        return
    chart("enrollments", "Evolución del número de matrículas registradas", data,
          "matriculas_inicio", "matrículas", MASTER_FILE, x="curso_inicio",
          reading="Cada punto representa las matrículas de grado y máster de un curso académico.",
          limitation="Son matrículas por titulación y centro, no personas únicas. "
                     "No se asignan por campus ni se cruzan con energía.",
          source=ENROLLMENT_URL)
