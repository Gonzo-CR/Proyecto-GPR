"""Final product pages, reusing the original exploration and visual identity."""
import streamlit as st

from componentes.ui import heading, RESOURCE_URL, ENROLLMENT_URL
from componentes.resultados import (
    area_figure, course_figure, forecast_figure, heatmap_figure, relationship_figure,
)
from data import CAMPUSES, CAMPUS_LABEL, read_annual_campus, read_monthly_data
from paginas.exploracion import energy, campuses, campus_selector
from resultados import (
    ACADEMIC, COMPARISON, MONTH_AUDIT, AREA, AREA_AUDIT, RELATIONS, STATISTICS,
    FORECAST, METRICS, BACKTEST, INDEX_FIELDS, CHANGE_FIELDS,
    read_academic, read_academic_months, read_comparison, read_area,
    read_relationships, read_forecast, read_backtest,
)

REPO = "https://github.com/Gonzo-CR/Proyecto-GPR/blob/SCRUM-NN-Sprint-2/"


def number(value, decimals=2):
    return f"{value:,.{decimals}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def evidence_chart(key, title, fig, data, files, reading, coverage, limitation,
                   source=RESOURCE_URL):
    st.subheader(title)
    st.markdown(reading)
    st.caption(coverage)
    st.plotly_chart(fig, theme=None, width="stretch", key=key,
                    config={"displaylogo": False, "scrollZoom": False})
    st.caption(f"Fuente: datos oficiales UPV · {coverage}")
    with st.expander("Datos y método del gráfico"):
        st.markdown(limitation)
        st.markdown(" · ".join(f"[Tabla versionada {i + 1}]({REPO}{name})"
                              for i, name in enumerate(files)) + f" · [Fuente UPV]({source})")
        st.dataframe(data, hide_index=True, width="stretch")


def energy_final():
    mode = st.radio("Análisis de energía", ("Por curso académico", "Serie mensual",
                                            "Estacionalidad", "Previsión 2026"),
                    horizontal=True, key="energy-analysis")
    if mode == "Serie mensual":
        energy(read_monthly_data()[1])
        return
    heading("Consumo energético de la UPV",
            "Diez cursos completos para interpretar la evolución; la previsión se consulta por años naturales.")
    if mode == "Por curso académico":
        data, comparison = read_academic(), read_comparison()
        displayed = data.assign(energia_gwh=data.energia_upv_kwh / 1e6)
        evidence_chart("academic-energy", "Energía por curso académico",
                       course_figure(displayed, [("energia_gwh", "Energía UPV")], "GWh", bars=True),
                       data, [ACADEMIC],
                       "Cada barra suma los doce meses de septiembre a agosto. El total exacto en kWh está en la tabla.",
                       "2015-16 a 2024-25 · 10 cursos · GWh",
                       "2023-24 comprende septiembre de 2023 a agosto de 2024. No equivale al año natural 2024.")
        evidence_chart("academic-changes", "Variación del consumo entre cursos",
                       course_figure(comparison, [(CHANGE_FIELDS[0], "Energía")], "%", bars=True),
                       comparison[["curso_academico", CHANGE_FIELDS[0]]], [COMPARISON],
                       "Los valores negativos indican una reducción frente al curso anterior; los positivos, un aumento.",
                       "2016-17 a 2024-25 · 9 variaciones · %",
                       "El primer curso no tiene precedente: su variación es ausente, no cero.")
    elif mode == "Estacionalidad":
        data = read_academic_months()
        evidence_chart("seasonality", "Consumo mensual dentro de cada curso", heatmap_figure(data),
                       data, [MONTH_AUDIT],
                       "Lee cada fila de septiembre a agosto. El color muestra el consumo mensual y permite comparar el patrón de los cursos.",
                       "2015-16 a 2024-25 · 120 meses · GWh/mes",
                       "Septiembre–diciembre pertenece al primer año del curso; enero–agosto, al siguiente. El tooltip conserva kWh exactos.")
    else:
        forecast, metrics = read_forecast()
        history = read_monthly_data()[1]
        st.metric("Previsión ilustrativa 2026 · GWh", number(forecast.prevision_kwh.sum() / 1e6, 3))
        evidence_chart("forecast", "Histórico observado y previsión de referencia",
                       forecast_figure(history, forecast), forecast[["anio", "mes", "prevision_kwh", "modelo"]],
                       [FORECAST, METRICS],
                       "La línea continua contiene observaciones hasta diciembre de 2025. La línea discontinua es una proyección para 2026, sin consumos reales de ese año.",
                       "2015–2025 observado · 2026 previsto · GWh/mes",
                       "Modelo estacional ingenuo: cada mes repite el valor del mismo mes de 2025. No se han calculado intervalos de confianza.")
        st.subheader("Previsión mensual de 2026")
        st.dataframe(forecast[["mes", "prevision_kwh"]].rename(columns={"mes": "Mes", "prevision_kwh": "Previsión · kWh"}),
                     hide_index=True, width="stretch")
        st.subheader("Comparación de modelos · backtesting 2022–2025")
        st.dataframe(metrics.rename(columns={"modelo": "Modelo", "meses_evaluados": "Meses evaluados",
                                             "mae_kwh": "MAE · kWh/mes", "wape_pct": "WAPE · %"}),
                     hide_index=True, width="stretch")
        st.markdown("**MAE** es el error absoluto medio mensual, en kWh. **WAPE** divide la suma de errores absolutos "
                    "entre el consumo observado acumulado y la expresa en porcentaje. Un valor menor indica menos error en esta evaluación.")
        st.markdown("Se evaluaron 48 meses por modelo, con origen anual móvil: cada año se predijo utilizando solo datos "
                    "hasta diciembre del año anterior. La referencia estacional obtuvo menor error que la media de los últimos doce meses.")
        st.info("La previsión es orientativa: no incorpora clima, ocupación ni cambios estructurales. El WAPE histórico no es una probabilidad ni un intervalo de confianza para 2026.")
        with st.expander("Evaluación temporal y errores mensuales"):
            st.markdown(f"[Backtesting versionado]({REPO}{BACKTEST}) · [Método de SCRUM-70]({REPO}05_resultados/analisis/SCRUM-70_prevision_energia.md)")
            st.dataframe(read_backtest(), hide_index=True, width="stretch")


def campuses_final():
    mode = st.radio("Análisis de campus", ("Por superficie", "Consumo registrado"),
                    horizontal=True, key="campus-analysis")
    if mode == "Consumo registrado":
        campuses(read_monthly_data()[0], read_annual_campus())
        return
    heading("Consumo por campus", "Los indicadores por superficie contextualizan las diferencias de tamaño entre campus.")
    area_view()


def area_view(chosen=None, field=None, key="area"):
    data = read_area()
    labels = {"energia_total_kwh_m2": "Energía total por superficie",
              "energia_red_kwh_m2": "Electricidad de red por superficie"}
    if field is None:
        field = st.selectbox("Indicador por superficie", tuple(labels), format_func=labels.__getitem__, key=key + "-indicator")
    if chosen is None:
        chosen = campus_selector(key + "-campus")
    selected = data.loc[data.campus.isin(chosen)]
    st.markdown("**Años naturales 2019–2024.** La energía total incluye electricidad y combustibles según la definición oficial. "
                "La electricidad de red es solo una parte del suministro energético.")
    if selected.empty:
        st.info("Elige al menos un campus para consultar el indicador por superficie.")
    else:
        evidence_chart(key + "-plot", labels[field], area_figure(selected, field), selected,
                       [AREA], "Compara la evolución dentro de cada campus. Los valores son ratios oficiales; no se han inferido superficies.",
                       "2019–2024 · años naturales · kWh/m²",
                       "No se calcula una media simple de los ratios. El alcance del consumo absoluto anual no se ha verificado como equivalente al numerador del ratio oficial.")
        lines = []
        for campus in chosen:
            rows = selected.loc[selected.campus.eq(campus)]
            start, end = rows[field].iloc[0], rows[field].iloc[-1]
            lines.append(f"**{CAMPUS_LABEL[campus]}:** {number(start)} → {number(end)} kWh/m² ({number((end / start - 1) * 100)} %).")
        st.markdown("  \n".join(lines))
    st.warning("Gandia 2020: total 34,00 frente a red 34,08 kWh/m²; posible redondeo sin confirmar. "
               "Vera 2025: total 7,30 frente a red 58,80 kWh/m². Conservamos ambos datos; 2025 queda fuera de la tendencia principal.")
    with st.expander("Auditoría por superficie · 2025"):
        st.dataframe(read_area(audit=True), hide_index=True, width="stretch")
        st.markdown(f"[Archivo de revisión]({REPO}{AREA_AUDIT}). Los valores no se corrigen ni imputan sin evidencia.")
    st.caption("La reducción del indicador no demuestra por sí sola mayor eficiencia: influyen usos, ocupación y características de los edificios.")


def enrollment_final():
    heading("Matrículas e indicadores normalizados",
            "Comparamos diez cursos completos. Una matrícula es un registro de inscripción, no necesariamente una persona única.")
    mode = st.radio("Análisis de matrículas", ("Por matrícula", "Matrículas", "Base 100", "Variaciones", "Relación estadística"),
                    horizontal=True, key="enrollment-analysis")
    data = read_comparison()
    if mode == "Relación estadística":
        relationships_view()
        return
    if mode == "Base 100":
        fields = list(zip(INDEX_FIELDS, ("Energía", "Matrículas", "kWh/matrícula")))
        title, unit = "Energía, matrículas e intensidad · base 100", "Índice · 2015-16 = 100"
        reading = "La misma escala permite comparar el cambio relativo. Base 100 no significa kWh ni número de matrículas."
    elif mode == "Variaciones":
        fields = list(zip(CHANGE_FIELDS, ("Energía", "Matrículas", "kWh/matrícula")))
        title, unit = "Cambios frente al curso anterior", "%"
        reading = "Comparamos variaciones porcentuales, cada una calculada respecto al mismo indicador del curso previo. El primer curso no tiene precedente."
    elif mode == "Matrículas":
        fields, title, unit = [("matriculas", "Matrículas")], "Matrículas por curso académico", "registros de matrícula"
        reading = "Los registros de grado y máster aportan contexto sobre el tamaño de la universidad. No miden presencia física diaria."
    else:
        fields = [("kwh_por_matricula", "Energía por matrícula")]
        title, unit = "Consumo energético por matrícula", "kWh/matrícula"
        first, last = data.iloc[0], data.iloc[-1]
        reading = (f"El indicador pasa de {number(first.kwh_por_matricula)} en 2015-16 a {number(last.kwh_por_matricula)} kWh/matrícula "
                   f"en 2024-25 ({number(last.indice_kwh_por_matricula_base_100 - 100)} %). Describe intensidad energética por registro, sin demostrar una causa de eficiencia.")
    evidence_chart("enrollment-" + mode, title, course_figure(data, fields, unit, bars=mode == "Variaciones"),
                   data[["curso_academico", *(field for field, _ in fields)]], [COMPARISON, ACADEMIC],
                   reading, f"2015-16 a 2024-25 · {unit}",
                   "Energía de septiembre–agosto dividida entre matrículas del mismo curso. Los índices y variaciones se leen de SCRUM-58; no se usa el antiguo maestro por año natural.",
                   source=ENROLLMENT_URL)
    st.caption("Los niveles absolutos se consultan en Energía UPV y en Matrículas; las unidades se mantienen en gráficas separadas.")


def relationships_view():
    series, statistics = read_relationships()
    differences = st.selectbox("Comparación estadística", ("Niveles por curso", "Cambios entre cursos"), key="relationship-kind") == "Cambios entre cursos"
    name = "cambios_entre_cursos" if differences else "niveles_por_curso"
    stats = statistics.loc[statistics.comparacion.eq(name)].iloc[0]
    cols = st.columns(3)
    for col, label, value in zip(cols, ("Pearson r", "R² descriptivo", "Pares de datos · n"),
                                 (number(stats.pearson_r, 3), number(stats.r_cuadrado, 3), str(int(stats.n)))):
        col.metric(label, value)
    evidence_chart("relationship", "Relación entre matrículas y energía",
                   relationship_figure(series, stats, differences), series, [RELATIONS, STATISTICS],
                   "Cada punto corresponde a un curso. La recta resume la asociación observada; no demuestra que las matrículas causen el consumo.",
                   "2016-17 a 2024-25 · diferencias absolutas" if differences else "2015-16 a 2024-25 · niveles por curso",
                   "Se utilizan los coeficientes versionados de SCRUM-65, sin reajustar el modelo en la web. En cambios, X es Δmatrículas e Y es ΔGWh, no porcentajes.")
    st.markdown("La asociación en niveles es moderada y el ajuste describe alrededor del 19,2 % de la variabilidad observada. "
                "Al comparar cambios entre cursos la asociación es muy débil. Con diez cursos —nueve cambios— y sin controles por clima, "
                "superficie, presencialidad u horarios, no podemos explicar causas ni utilizar esta recta como predictor validado.")
