"""Home, sources and roadmap for the classroom demo."""
from base64 import b64encode

import streamlit as st

from componentes.ui import ASSETS, EMISSIONS_URL, ENROLLMENT_URL, RESOURCE_URL, heading
from resultados import read_academic, read_area, read_forecast, read_relationships
from evolucion import annual_changes, academic_comparison
from componentes.evolucion import latest_changes
from componentes.formato import number

PHOTO_SOURCE = "https://commons.wikimedia.org/wiki/File:UPV_Campus_Vera_desde_el_Aire_este_a_oeste.jpg"
PHOTO_LICENSE = "https://creativecommons.org/licenses/by/3.0/"


def home(energy_page, campus_page, environment_page):
    photo = ASSETS / "campus-vera.jpg"
    with st.container(key="hero-area"):
        intro, picture = st.columns([1, 1.05], gap="large", vertical_alignment="center")
        with intro:
            st.html("""
            <div class="hero-copy">
              <p class="hero-kicker">Gestión de Proyectos · Producto final</p>
              <h1>UPV Green Campus Analytics</h1>
              <p class="hero-description">Consumo energético e indicadores ambientales de la Universitat Politècnica de València.</p>
              <p>¿Cómo ha evolucionado el consumo energético de la UPV y cómo cambia su interpretación
                cuando tenemos en cuenta el tamaño de la universidad? Hemos reunido datos oficiales,
                analizado su evolución y construido indicadores para comparar mejor los resultados.</p>
            </div>
            """)
            with st.container(key="hero-action", width="content"):
                st.page_link(energy_page, label="Explorar la energía", icon=":material/arrow_forward:")
        with picture:
            if photo.is_file():
                encoded = b64encode(photo.read_bytes()).decode("ascii")
                st.html(f"""
                <figure class="hero-figure">
                  <img class="hero-image" src="data:image/jpeg;base64,{encoded}"
                       width="1280" height="960"
                       alt="Vista aérea del campus de Vera desde el este, con edificios, pistas y huerta">
                  <figcaption>
                    <span>Campus de Vera desde el este, 2008</span>
                    <a href="{PHOTO_SOURCE}">Ndespujol · Wikimedia Commons</a> ·
                    <a href="{PHOTO_LICENSE}">CC BY 3.0</a>
                  </figcaption>
                </figure>
                """)
    results = academic_comparison(read_academic())
    last = results.iloc[-1]
    with st.container(key="result-cards"):
        cards = (("energia_upv_kwh", "Energía 2024-25 · GWh", number(last.energia_upv_kwh / 1e6, 3)),
                 ("matriculas", "Matrículas 2024-25 · registros", number(last.matriculas, 0)),
                 ("kwh_por_matricula", "Intensidad 2024-25 · kWh/matrícula", number(last.kwh_por_matricula)))
        for col, (field, label, value) in zip(st.columns(3), cards):
            with col:
                st.metric(label, value)
                latest_changes(annual_changes(results, "curso_academico", field, temporal="academic"),
                               "curso_academico", compact=True)
    st.html("""
    <dl class="coverage">
      <div><dt>Periodo de las series de energía</dt><dd>2015–2025</dd></div>
      <div><dt>Campus incluidos</dt><dd>Vera, Gandia y Alcoi</dd></div>
      <div><dt>Cursos con datos de matrícula</dt><dd>2015-16 a 2024-25</dd></div>
    </dl>
    <div class="home-intro">
      <h2>Qué puedes consultar</h2>
      <p>Las series mensuales muestran cuándo cambia el consumo. Los diez cursos completos permiten
        comparar energía y matrículas. Los indicadores por superficie contextualizan las diferencias
        entre campus. Completamos el recorrido con relaciones estadísticas y una previsión de referencia.</p>
    </div>
    """)
    with st.container(key="jump-grid"):
        destinations = (
            (energy_page, "Energía UPV"),
            (campus_page, "Campus"),
            (environment_page, "Medio ambiente"),
        )
        for column, (page, label) in zip(st.columns(3), destinations):
            with column:
                st.page_link(page, label=label, icon=":material/arrow_forward:", width="stretch")
    st.html("""
    <section class="about-project">
      <h2>Sobre el proyecto</h2>
      <p>Somos Jorge, Gonzalo y Hemma, estudiantes del Grado en Ciencia de Datos de la
        Universitat Politècnica de València. Esta web forma parte de nuestro trabajo de
        Gestión de Proyectos. Es un proyecto del alumnado, ajeno a los servicios institucionales de la UPV.</p>
      <p>Una reducción del consumo por matrícula describe un cambio de intensidad; por sí sola
        no demuestra una mejora de eficiencia energética.</p>
    </section>
    """)


def sources():
    heading(
        "Fuentes y metodología",
        "Consulta qué datos utilizamos, cómo se construyen los indicadores y qué límites tienen las conclusiones."
    )

    with st.expander('Fuentes originales', expanded=True):
        st.markdown(f"""
## Fuentes originales

La fuente principal es el **Portal de Transparencia de la Universitat Politècnica de València (UPV)**:

- [Consumo de recursos]({RESOURCE_URL}): consumo energético y ratios por superficie construida.
- [Matrículas de grado y máster]({ENROLLMENT_URL}): registros oficiales de matrícula por curso académico.
- [Emisiones atmosféricas]({EMISSIONS_URL}): fuente consultada durante la auditoría; la comparación de emisiones absolutas y por trabajador quedó **fuera de alcance** por limitaciones de comparabilidad.

Esta web es un prototipo académico del equipo GPR; no representa un servicio oficial de la UPV.

        """)
    with st.expander('Qué periodo representa cada indicador', expanded=False):
        st.markdown(f"""
## Qué periodo representa cada indicador

| Análisis | Unidad y cobertura | Periodo de referencia |
| --- | --- | --- |
| Energía UPV total | GWh, 2015-16 a 2024-25 | **Curso académico**, septiembre–agosto |
| Matrículas oficiales | Registros de matrícula, 2015-16 a 2024-25 | **Curso académico** |
| Energía por matrícula | kWh/matrícula, 2015-16 a 2024-25 | **Curso académico**, energía de septiembre–agosto |
| Energía total por superficie construida | kWh/m², tres campus, 2019–2024 | **Año natural**, enero–diciembre |
| Electricidad de red por superficie construida | kWh/m², tres campus, 2019–2024 | **Año natural**, enero–diciembre |

**Importante:** los cursos académicos y los años naturales **no son equivalentes**. Las dos familias de resultados se interpretan por separado y no se cruzan por una columna llamada «año».

        """)
    with st.expander('Cómo calculamos los indicadores', expanded=False):
        st.markdown(f"""
## Cómo calculamos los indicadores

### Consumo absoluto y kWh por matrícula — SCRUM-58

Para cada curso académico, el consumo de energía UPV se obtiene sumando doce meses: de septiembre del primer año hasta agosto del siguiente. La intensidad energética se expresa como:

**kWh/matrícula = energía UPV del curso (kWh) / número de registros de matrícula del curso.**

Una matrícula es un registro de inscripción, **no necesariamente una persona única**; tampoco mide presencia física en el campus. La interpretación es descriptiva y no permite inferir mejoras causales de eficiencia. La convención temporal septiembre–agosto está documentada, aunque su correspondencia exacta con las definiciones históricas institucionales sigue pendiente de confirmación.

### Consumo por superficie — SCRUM-59

Se utilizan **indicadores oficiales existentes**, no superficies inferidas mediante divisiones:

- **Energía total por superficie construida (kWh/m²):** incluye electricidad convencional y alternativa y combustibles. La fuente original expresada en MWh/m² se convirtió a kWh/m² multiplicando por 1000.
- **Electricidad de red por superficie construida (kWh/m²):** solo electricidad de la red; no debe confundirse con energía total.

Los resultados se comparan por campus (Vera, Gandía y Alcoy), exclusivamente entre **años naturales 2019–2024**. No promediamos simplemente sus ratios para representar toda la UPV. El consumo absoluto anual por campus aparece en el dataset original, pero **no se ha verificado** que tenga el mismo alcance que el numerador del indicador oficial de energía total por m².

        """)
    with st.expander('Calidad de datos y limitaciones', expanded=False):
        st.markdown(f"""
## Calidad de datos y limitaciones

- **Vera 2025:** energía total **7,3 kWh/m²** frente a electricidad de red **58,8 kWh/m²**. Dato original conservado, pendiente de verificación. **2025 queda fuera de las tendencias principales por superficie**.
- **Gandía 2020:** total **34,00 kWh/m²** frente a electricidad de red **34,08 kWh/m²**. Posible efecto de redondeo, **no confirmado**.
- La evolución de los indicadores **no demuestra por sí sola causas** como clima, horarios, presencialidad o mejora de la eficiencia energética.
- **SCRUM-60 (emisiones):** fuera del análisis comparativo por falta de valores absolutos y denominadores de trabajadores verificados.
- Los valores originales no se corrigen ni imputan sin evidencia; los problemas detectados se señalan.
- **Versiones de fuentes:** el [informe ambiental 2025, p. 44](https://www.upv.es/entidades/amapuoc/download/21605/#page=44) presenta 74 y 43 kWh/m² en Alcoi y Gandia para 2024, frente a 75 y 44 en el CSV versionado. Para Vera 2025 muestra 72 kWh/m², frente a 7,30 en el CSV. El informe indica que aún faltaban facturas de diciembre de 2025 y que se usaron datos de 2024 para estimarlas. Son versiones no conciliadas: mantenemos el CSV como fuente de esta serie y no sustituimos datos entre documentos sin confirmación.

        """)
    with st.expander('Resultados documentados y reproducibles', expanded=False):
        st.markdown(f"""
## Resultados documentados y reproducibles

Los archivos siguientes están versionados en el repositorio del proyecto:

- [SCRUM-58 — tabla de energía absoluta y kWh/matrícula](https://github.com/Gonzo-CR/Proyecto-GPR/blob/SCRUM-NN-Sprint-2/05_resultados/tablas/SCRUM-58_comparacion_absoluta_normalizada.csv).
- [SCRUM-59 — tabla por superficie, 2019–2024](https://github.com/Gonzo-CR/Proyecto-GPR/blob/SCRUM-NN-Sprint-2/05_resultados/tablas/SCRUM-59_superficie_2019_2024.csv).
- [SCRUM-59 — revisión de calidad 2025](https://github.com/Gonzo-CR/Proyecto-GPR/blob/SCRUM-NN-Sprint-2/05_resultados/tablas/SCRUM-59_revision_2025.csv).
- [SCRUM-61 — principales hallazgos y limitaciones](https://github.com/Gonzo-CR/Proyecto-GPR/blob/SCRUM-NN-Sprint-2/05_resultados/analisis/SCRUM-61_hallazgos_consolidados.md).
- [SCRUM-59 — metodología](https://github.com/Gonzo-CR/Proyecto-GPR/blob/SCRUM-NN-Sprint-2/07_documentacion/metodologia/SCRUM-59_consumo_por_superficie.md).

Las comparaciones del Sprint 2 están integradas en la web. Matrículas utiliza el dataset académico validado, con clave `curso_academico`, y contrasta sus cálculos con la tabla comparativa de SCRUM-58. El maestro antiguo queda fuera de esta lectura. Los enlaces de GitHub requieren acceso al repositorio privado del equipo; las descargas siguientes permiten reproducir los gráficos sin ese acceso.

        """)
    with st.expander('Inventario de datos de la web', expanded=False):
        st.markdown(f"""
## Inventario de datos de la web

| Archivo preparado | Contenido |
| --- | --- |
| `energia_mensual_upv_normalizada.csv` | 132 observaciones mensuales de 2015 a 2025, en kWh |
| `energia_mensual_campus_normalizada.csv` | 396 observaciones mensuales por campus de 2015 a 2025 |
| `dataset_anual_campus.csv` | 33 registros anuales por campus, con cobertura variable según indicador |
| `dataset_upv_por_curso_academico.csv` | Diez cursos completos y sus matrículas, energía e intensidad |
| `auditoria_energia_meses_por_curso.csv` | Los 120 meses que forman los diez cursos |
| `SCRUM-58_comparacion_absoluta_normalizada.csv` | Niveles, índices base 100 y variaciones |
| `SCRUM-59_superficie_2019_2024.csv` | Ratios oficiales por superficie; revisión 2025 por separado |
| `SCRUM-65_series_comparables.csv`, `SCRUM-65_correlacion_regresion.csv` | Pares por curso, diferencias y coeficientes descriptivos |
| `SCRUM-70_prevision_mensual_2026.csv`, `SCRUM-70_metricas_modelos.csv`, `SCRUM-70_backtest_2022_2025.csv` | Previsión ilustrativa, métricas y evaluación temporal |

En las gráficas existentes, un hueco representa un dato ausente; el cero es un valor registrado. La metodología de los indicadores del Sprint 2 y los archivos originales son la referencia para una interpretación rigurosa.
        """)
    with st.expander("Relaciones estadísticas y previsión · SCRUM-65/70"):
        st.markdown("""
La correlación de Pearson y la regresión son descriptivas: n = 10 cursos en niveles y n = 9 en diferencias absolutas. Una asociación no demuestra causalidad; clima, ocupación, horarios y superficie no están controlados.

La previsión 2026 se calculó con datos hasta 2025. El backtesting evalúa 2022–2025 con origen anual móvil y 48 meses por modelo, sin utilizar observaciones futuras al predecir cada año. MAE = media del error absoluto en kWh/mes. WAPE = suma de errores absolutos / suma del consumo observado × 100. No es un intervalo de confianza.

- [Series y coeficientes SCRUM-65](https://github.com/Gonzo-CR/Proyecto-GPR/blob/SCRUM-NN-Sprint-2/05_resultados/analisis/SCRUM-65_relaciones_indicadores.md).
- [Método de previsión SCRUM-70](https://github.com/Gonzo-CR/Proyecto-GPR/blob/SCRUM-NN-Sprint-2/05_resultados/analisis/SCRUM-70_prevision_energia.md).

Los coeficientes y métricas se leen de tablas versionadas. Los porcentajes de evolución se calculan dinámicamente desde los valores del indicador; las tablas de SCRUM-58/59 se conservan como controles de validación. No se recalculan modelos en cada visita. Las gráficas de Medio ambiente son series oficiales independientes; cero en la serie eléctrica declarada no significa impacto ambiental total nulo.
        """)

    with st.expander("Descargas de datos para reproducir los gráficos"):
        from resultados import ROOT, ACADEMIC, MONTH_AUDIT, COMPARISON, AREA, AREA_AUDIT, RELATIONS, STATISTICS, FORECAST, METRICS, BACKTEST
        st.caption("Tablas agregadas de fuentes públicas utilizadas por la web. No requieren acceso a GitHub.")
        for name in (ACADEMIC, MONTH_AUDIT, COMPARISON, AREA, AREA_AUDIT, RELATIONS, STATISTICS, FORECAST, METRICS, BACKTEST):
            path = ROOT / name
            st.download_button(path.name, path.read_bytes(), file_name=path.name, mime="text/csv", key="source-download-" + path.stem)
    with st.expander("Cómo leer las variaciones interanuales y acumuladas"):
        st.markdown("""
**Variación interanual** = (valor actual − valor del periodo anterior) / valor anterior × 100.
Solo se comparan años o cursos consecutivos, dentro del mismo indicador y campus.
**Variación acumulada** = (valor actual − primer dato disponible) / primer dato disponible × 100.
La base aparece en cada tabla; cambiar campus no mezcla ni promedia sus valores.

El primer dato indica «Año base · sin periodo anterior». Un hueco interrumpe la comparación interanual.
Cuando el denominador es cero, el porcentaje no está definido, incluso si ambos valores son cero.
El cero registrado se conserva y no se sustituye por un valor inventado. La diferencia absoluta sí puede calcularse si hay dos datos consecutivos.

Azul ↑ indica aumento; ocre ↓, disminución; gris →, ausencia de cambio. El color no valora si el resultado es bueno o malo.
Los porcentajes se redondean solo al mostrarlos, con un máximo de dos decimales. El cálculo académico usa los cocientes sin redondear.
Las emisiones por trabajador son series oficiales **exploratorias**, independientes; no constituyen la comparación absoluta/normalizada excluida por SCRUM-60.
        """)



def roadmap():
    heading("Resultados y conclusiones", "Qué hemos observado y hasta dónde permiten llegar los datos.")
    data = academic_comparison(read_academic())
    first, last = data.iloc[0], data.iloc[-1]
    st.subheader("El tamaño de la universidad cambia la lectura del consumo")
    st.markdown(
        f"Entre 2015-16 y 2024-25, la energía pasó de {number(first.energia_upv_kwh / 1e6, 3)} a "
        f"{number(last.energia_upv_kwh / 1e6, 3)} GWh (**{number(last.indice_energia_base_100 - 100, signed=True)} %**), "
        f"mientras que las matrículas aumentaron de {number(first.matriculas, 0)} a {number(last.matriculas, 0)} "
        f"(**{number(last.indice_matriculas_base_100 - 100, signed=True)} %**). El consumo por matrícula bajó de "
        f"{number(first.kwh_por_matricula)} a {number(last.kwh_por_matricula)} kWh/matrícula "
        f"(**{number(last.indice_kwh_por_matricula_base_100 - 100, signed=True)} %**).")
    st.markdown("Un consumo total mayor puede coexistir con una intensidad menor. Esta normalización aporta contexto, "
                "pero no prueba por sí sola una mejora de eficiencia ni atribuye causas al cambio.")
    st.subheader("Campus y superficie")
    area = annual_changes(read_area(), "anio_natural", "energia_total_kwh_m2", group="campus")
    summaries = [f"{campus.title()}: {number(rows.variacion_acumulada_pct.iloc[-1], signed=True)} %"
                 for campus, rows in area.groupby("campus")]
    st.markdown("Entre los años naturales 2019 y 2024, el cambio acumulado del indicador de energía total por superficie fue: "
                + "; ".join(summaries) + ". Los usos y tamaños de los campus son diferentes. "
                "No promediamos ratios ni inferimos superficies a partir de consumos de alcance no verificado.")
    _, statistics = read_relationships()
    levels = statistics.loc[statistics.comparacion.eq("niveles_por_curso")].iloc[0]
    changes = statistics.loc[statistics.comparacion.eq("cambios_entre_cursos")].iloc[0]
    st.subheader("Una relación descriptiva limitada")
    st.markdown(f"La correlación entre matrículas y energía es r = {number(levels.pearson_r, 3)} "
                f"(R² = {number(levels.r_cuadrado, 3)}; n = 10). Entre sus cambios absolutos, r = "
                f"{number(changes.pearson_r, 3)} (n = 9). La muestra es pequeña y no controla factores externos.")
    forecast, _ = read_forecast()
    st.subheader("Una previsión sencilla como referencia")
    st.markdown(f"El modelo estacional prevé {number(forecast.prevision_kwh.sum(), 0)} kWh para 2026 "
                "con datos hasta 2025. Obtuvo menos error histórico que la media de doce meses. "
                "Es una proyección ilustrativa sin intervalos calculados, no un consumo observado.")
    st.subheader("Límites que acompañan a los resultados")
    st.markdown("""
- Cursos septiembre–agosto y años naturales enero–diciembre se interpretan por separado. La correspondencia histórica institucional de la convención académica requiere confirmación.
- Las matrículas son registros; no equivalen a estudiantes únicos ni a ocupación diaria.
- Vera 2025 (7,30 total frente a 58,80 red kWh/m²) queda fuera de la tendencia principal por superficie. Gandia 2020 (34,00 frente a 34,08) conserva su alerta.
- Faltan controles de clima, horarios, usos y presencialidad; no se hacen afirmaciones causales.
- La comparación de emisiones absolutas y por trabajador quedó fuera del alcance (SCRUM-60). Los indicadores exploratorios mantienen sus límites declarados.
    """)
    st.markdown("[Hallazgos consolidados · SCRUM-61](https://github.com/Gonzo-CR/Proyecto-GPR/blob/SCRUM-NN-Sprint-2/05_resultados/analisis/SCRUM-61_hallazgos_consolidados.md) · "
                "[Interpretación y limitaciones · SCRUM-74](https://github.com/Gonzo-CR/Proyecto-GPR/blob/SCRUM-NN-Sprint-2/05_resultados/analisis/SCRUM-74_interpretacion_limitaciones_dashboard.md)")
