"""Home, sources and roadmap for the classroom demo."""
from base64 import b64encode
import streamlit as st

from componentes.ui import ASSETS, EMISSIONS_URL, ENROLLMENT_URL, RESOURCE_URL, heading


def home(energy_page, campus_page, environment_page):
    photo = ASSETS / "campus.png"
    background = f'<img class="hero-image" src="data:image/png;base64,{b64encode(photo.read_bytes()).decode()}" alt="">' if photo.is_file() else ""
    with st.container(key="hero-area", gap=None):
        st.html(f"""
        <section class="hero">
          {background}
          <div class="hero-content">
            <p class="hero-kicker"><span></span> SPRINT 1 / VERSIÓN EXPLORATORIA</p>
            <h1>UPV Green Campus<br>Analytics</h1>
            <p class="hero-description">Explora la evolución energética y ambiental de la UPV.</p>
          </div>
          <span class="photo-credit">Imagen ilustrativa</span>
        </section>
        """)
        with st.container(key="hero-action", width="content"):
            st.page_link(energy_page, label="Explorar la energía", icon=":material/arrow_forward:")
    st.html("""
    <div class="coverage">
      <div><span>COBERTURA ENERGÉTICA</span><strong>2015–2025</strong></div>
      <div><span>CAMPUS</span><strong>Vera, Gandia y Alcoi</strong></div>
      <div><span>FRECUENCIA</span><strong>Mensual y anual</strong></div>
      <div><span>PROYECTO</span><strong>Gestión de Proyectos</strong></div>
    </div>
    <div class="home-intro">
      <p class="eyebrow">OBSERVATORIO ESTUDIANTIL / GPR</p>
      <h2>Explora los datos</h2>
      <p>Series históricas de consumo energético e indicadores ambientales elaborados a partir de datos abiertos de la UPV.</p>
    </div>
    """)
    with st.container(key="jump-grid"):
        destinations = (
            (energy_page, "01 / CONSUMO", "Energía UPV"),
            (campus_page, "02 / TERRITORIO", "Campus"),
            (environment_page, "03 / INDICADORES", "Medio ambiente"),
        )
        for column, (page, category, label) in zip(st.columns(3), destinations):
            with column:
                st.caption(category)
                st.page_link(page, label=label, icon=":material/arrow_forward:", width="stretch")


def sources():
    heading("05 / TRAZABILIDAD", "Fuentes y metodología",
            "Del dato abierto de la UPV a las series preparadas por el equipo.")
    st.markdown(f"""
### Archivos y cobertura

| Archivo preparado | Observaciones y periodo | Qué se muestra |
| --- | --- | --- |
| `energia_mensual_upv_normalizada.csv` | 132 meses, 2015–2025 | Consumo de la UPV en kWh |
| `energia_mensual_campus_normalizada.csv` | 396 registros, 132 por campus, de 2015 a 2025 | Consumo de Vera, Gandia y Alcoi en kWh |
| `dataset_anual_campus.csv` | 33 registros anuales, 11 por campus, de 2015 a 2025 | Consumo anual y seis indicadores con cobertura variable |
| `dataset_maestro_upv_anual.csv` | 10 cursos, del 2015-16 al 2024-25 | Curso y número de matrículas, contrastados con el Excel maestro |

### Catálogos originales

- [Consumo de recursos · Portal de Transparencia UPV]({RESOURCE_URL})
- [Emisiones atmosféricas · Portal de Transparencia UPV]({EMISSIONS_URL})
- [Matrículas de grado y máster · UPVTransparent]({ENROLLMENT_URL})

El equipo preparó estos CSV a partir de los datos del portal. Las dos series mensuales conservan el nombre del archivo de origen. La serie mensual por campus conserva también el número de fila. El contrato F3 del repositorio documenta la preparación y las unidades de los archivos anuales.

### Qué se conserva

El eje mensual utiliza el año y el mes del registro. Al filtrar y ordenar las filas, los gráficos conservan las unidades, los valores y las ausencias de cada serie. Los ceros registrados se mantienen.

### Qué queda fuera

No se integran fuentes en la aplicación ni se generan totales, ratios, variaciones, correlaciones o predicciones. No se interpretan asociaciones como causas. Las matrículas no se equiparan a personas únicas.
""")


def roadmap():
    heading("06 / EVOLUCIÓN", "Próximos pasos", "De la visualización del Sprint 1 al análisis previsto para el Sprint 2.")
    current, future = st.columns(2, gap="large")
    with current:
        st.markdown("""
### Sprint 1 · Versión exploratoria

- Series históricas mensuales y anuales.
- Comparación visual de campus y vistas individuales.
- Indicadores ambientales ya disponibles.
- Filtros, tablas, unidades y procedencia.
- Matrículas como serie académica independiente.

La demo permite explorar los datos y consultar su procedencia.
""")
    with future:
        st.markdown("""
### Sprint 2 · Desarrollo previsto

- Validar integración y alineación temporal de fuentes.
- Revisar denominadores y viabilidad de energía por matrícula.
- Calcular indicadores acordados y comparar series compatibles.
- Evaluar análisis estadístico y, si procede, una previsión sencilla.
- Refinar el dashboard, validar y preparar conclusiones.

La selección final depende de los datos, la revisión del equipo y la capacidad disponible.
""")
