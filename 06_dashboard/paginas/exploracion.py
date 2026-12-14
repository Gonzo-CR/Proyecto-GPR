"""Views for energy, campuses, environment and enrollments."""
from pandas import isna
import streamlit as st

from componentes.evolucion import evolution_panel
from componentes.formato import format_frame
from componentes.ui import EMISSIONS_URL, ENROLLMENT_URL, RESOURCE_URL, chart, heading
from data import ANNUAL_FILE, CAMPUS_FILE, CAMPUSES, CAMPUS_LABEL, MASTER_FILE, UPV_FILE, YEARS, select

RENEWABLE = "renovable_kwh_trabajador"
INDIRECT = "emisiones_indirectas_tco2e_trabajador"
ENVIRONMENT_REPORT = "https://www.upv.es/entidades/amapuoc/download/21605/"
CARBON_2019 = "https://www.upv.es/entidades/amapuoc/hc2019/"

INDICATORS = {
    RENEWABLE: (
        "Energía renovable generada por trabajador", "kWh/trabajador", RESOURCE_URL,
        "De 2023 a 2025 hay registros para los tres campus. Cambia el periodo para consultar el histórico de cada uno.",
        "El indicador mide energía generada por trabajador."),
    "energia_total_kwh_m2": (
        "Consumo energético total por superficie construida", "kWh/m²", RESOURCE_URL,
        "Compara el consumo total por metro cuadrado entre campus. Hay registros desde 2019.",
        "El archivo ya contiene el valor en kWh/m²."),
    "energia_red_kwh_m2": (
        "Consumo de electricidad de la red por superficie construida", "kWh/m²", RESOURCE_URL,
        "Consulta cuánta electricidad de la red se consumió por metro cuadrado de superficie construida.",
        "La serie cubre solo la electricidad procedente de la red. El consumo total tiene su propia gráfica."),
    INDIRECT: (
        "Emisiones indirectas de gases de efecto invernadero por trabajador", "t CO₂e/trabajador", EMISSIONS_URL,
        "En 2018 los tres campus registraron emisiones indirectas por consumo eléctrico.",
        "El CSV recoge las emisiones indirectas por trabajador, dentro del alcance declarado para el consumo eléctrico."),
    "emisiones_directas_tco2e_trabajador": (
        "Emisiones directas de gases de efecto invernadero por trabajador", "t CO₂e/trabajador", EMISSIONS_URL,
        "Compara las emisiones que proceden del consumo de combustibles. La unidad es toneladas de CO₂ equivalente por trabajador.",
        "Las emisiones indirectas asociadas a la electricidad se consultan en su propio apartado."),
}


INDICATOR_LABELS = dict(zip(INDICATORS, (
    "Energía renovable por trabajador", "Energía total por superficie",
    "Electricidad de red por superficie", "Emisiones indirectas por trabajador",
    "Emisiones directas por trabajador",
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
    evolution_panel(select(annual, campuses=chosen), "anio", "energia_anual_kwh", "kWh",
                    "Consumo anual registrado", group="campus", decimals=0)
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


def renewable(annual, chosen):
    period = st.selectbox("Periodo", ("2023–2025", "Histórico completo (2015–2025)"),
                          key="renewable-period")
    displayed = select(annual, campuses=chosen)
    if period == "2023–2025":
        displayed = displayed.loc[displayed["anio"].ge(2023)]

    missing = annual.loc[annual[RENEWABLE].isna()]
    coverage = []
    for campus in CAMPUSES:
        years = missing.loc[missing["campus"].eq(campus), "anio"]
        detail = ", ".join(map(str, years)) if not years.empty else "ninguno"
        coverage.append(f"- **{CAMPUS_LABEL[campus]}** · {detail}.")

    title, unit, source, reading, limitation = INDICATORS[RENEWABLE]
    notes = (
        f"{limitation}\n\n**Años sin dato en el histórico**\n\n" + "\n".join(coverage)
        + "\n\nLa UPV documenta la puesta en marcha de plantas fotovoltaicas en Vera en 2024, "
          "su primer año completo de producción en 2025 y la ampliación de la planta de Gandia en 2025. "
          "En Alcoi atribuye el descenso de generación de 2025 a problemas técnicos. "
          f"[Informe ambiental de la UPV, pp. 48–49]({ENVIRONMENT_REPORT}#page=48)."
    )
    chart(f"env-{RENEWABLE}", title, displayed, RENEWABLE, unit, ANNUAL_FILE,
          reading=reading, limitation=notes, source=source)
    st.caption("Ratio oficial: energía renovable generada / trabajadores, por año natural. No reconstruimos el denominador ni lo equiparamos a porcentaje renovable. Las variaciones son descriptivas: cada campus conserva su primera observación histórica como base aunque cambies el periodo visible; no se comparan como si sus bases fueran iguales. Los huecos no se enlazan interanualmente.")
    evolution_panel(select(annual, campuses=chosen), "anio", RENEWABLE, unit, "Renovable por trabajador", group="campus",
                    visible_periods=[2023, 2024, 2025] if period == "2023–2025" else None)


def indirect_emissions(annual, chosen):
    title, unit, source, reading, limitation = INDICATORS[INDIRECT]
    st.subheader(title)
    st.markdown(
        f"{reading} "
        "Entre 2019 y 2023 los tres campus registran cero en esta serie. "
        "Desde 2019, la UPV declara cero para la electricidad licitada con garantía de origen renovable. "
        f"[Huella de carbono de 2019 de la UPV]({CARBON_2019})."
    )
    if chosen:
        selected = select(annual, campuses=chosen)
        summary = selected.pivot(index="anio", columns="campus", values=INDIRECT)
        summary = summary.loc[[2018, 2019, 2024, 2025], list(chosen)]
        lines = ["| Año | " + " | ".join(CAMPUS_LABEL[campus] for campus in chosen) + " |",
                 "| --- | " + " | ".join("---:" for _ in chosen) + " |"]
        for year, values in summary.iterrows():
            cells = ["—" if isna(value) else f"{value:.5f}".rstrip("0").rstrip(".").replace(".", ",")
                     for value in values]
            lines.append(f"| {year} | " + " | ".join(cells) + " |")
        st.caption(f"Años de referencia · {unit}")
        st.markdown("\n".join(lines))
    else:
        st.info("Elige al menos un campus para ver los años de referencia.")

    st.markdown(
        "**La excepción de Alcoi.** En 2024 y 2025 se registran pequeñas emisiones por el suministro "
        "de la Casa del Alumno. La electricidad se paga con el alquiler del espacio y carece "
        f"de garantía de origen renovable. [Informe ambiental de la UPV, p. 95]({ENVIRONMENT_REPORT}#page=95)."
    )
    st.caption("El indicador solo cubre las emisiones indirectas declaradas por consumo eléctrico. Un cero no significa ausencia total de impacto ambiental. La comparación absoluta frente a normalizada queda fuera del alcance de SCRUM-60.")
    with st.expander("Tabla completa de emisiones indirectas"):
        st.markdown(
            "Incluye los tres campus y todos los años del CSV. En 2015–2017 faltan los datos "
            f"de los tres campus. Los ceros son valores declarados. {limitation} "
            f"Archivo preparado `{ANNUAL_FILE}`. [Fuente original de la UPV]({source})."
        )
        st.dataframe(format_frame(annual[["anio", "campus", INDIRECT]]), hide_index=True, width="stretch",
                     column_config={"anio": "Año", "campus": "Campus",
                                    INDIRECT: unit})
    evolution_panel(select(annual, campuses=chosen), "anio", INDIRECT, unit,
                    "Emisiones indirectas exploratorias", group="campus", decimals=5)


def environment(annual):
    heading("Indicadores ambientales",
            "Elige un indicador y los campus que quieras comparar. La cobertura cambia según la serie.")
    left, right = st.columns(2)
    with left:
        field = st.selectbox("Indicador", tuple(INDICATORS),
                             format_func=INDICATOR_LABELS.__getitem__, key="indicator")
    with right:
        chosen = campus_selector("environment-campus")
    if field in (INDIRECT, "emisiones_directas_tco2e_trabajador"):
        st.info("Indicador exploratorio oficial por trabajador, presentado como serie independiente. "
                "No es la comparación de emisiones absolutas frente a normalizadas excluida por SCRUM-60. "
                "El ratio usa el denominador de trabajadores de la fuente; no disponemos de una serie independiente para reconstruirlo ni verificar toda su comparabilidad histórica.")
    if field == RENEWABLE:
        renewable(annual, chosen)
        return
    if field == INDIRECT:
        indirect_emissions(annual, chosen)
        return
    if field in ("energia_total_kwh_m2", "energia_red_kwh_m2"):
        from paginas.resultados import area_view
        area_view(chosen=chosen, field=field, key="environment-area")
        return
    st.caption("Serie oficial independiente. La comparación de emisiones absolutas y normalizadas está fuera del alcance de SCRUM-60.")
    title, unit, source, reading, limitation = INDICATORS[field]
    chart(f"env-{field}", title, select(annual, campuses=chosen), field, unit, ANNUAL_FILE,
          reading=reading, limitation=limitation,
          source=source)
    evolution_panel(select(annual, campuses=chosen), "anio", field, unit,
                    "Emisiones directas exploratorias", group="campus", decimals=5)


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
