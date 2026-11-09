"""Home, sources and roadmap for the classroom demo."""
from base64 import b64encode
import streamlit as st

from componentes.ui import ASSETS, EMISSIONS_URL, ENROLLMENT_URL, RESOURCE_URL, heading


def home():
    photo = ASSETS / "campus.png"
    background = f'<img class="hero-image" src="data:image/png;base64,{b64encode(photo.read_bytes()).decode()}" alt="">' if photo.is_file() else ""
    st.html(f"""
    <section class="hero">
      {background}
      <div class="hero-content">
        <p class="hero-kicker"><span></span> SPRINT 1 / VERSIÓN EXPLORATORIA</p>
        <h1>UPV Green Campus<br>Analytics</h1>
        <p class="hero-description">Explorando la evolución energética y ambiental de la UPV.</p>
        <a class="hero-cta" href="?vista=energia" target="_self">Explorar la energía <span aria-hidden="true">→</span></a>
      </div>
      <span class="photo-credit">Imagen ilustrativa</span>
    </section>
    <div class="coverage">
      <div><span>COBERTURA ENERGÉTICA</span><strong>2015–2025</strong></div>
      <div><span>CAMPUS</span><strong>Vera, Gandia y Alcoi</strong></div>
      <div><span>FRECUENCIA</span><strong>Mensual y anual</strong></div>
      <div><span>PROYECTO</span><strong>Gestión de Proyectos</strong></div>
    </div>
    <div class="home-intro">
      <p class="eyebrow">OBSERVATORIO ESTUDIANTIL / GPR</p>
      <h2>Explora los datos</h2>
      <p>Series históricas de consumo e indicadores ambientales preparados a partir de datos abiertos de la UPV.</p>
    </div>
    <div class="jump-grid">
      <a href="?vista=energia" target="_self"><small>01 / CONSUMO</small><strong>Energía UPV</strong><span aria-hidden="true">→</span></a>
      <a href="?vista=campus" target="_self"><small>02 / TERRITORIO</small><strong>Campus</strong><span aria-hidden="true">→</span></a>
      <a href="?vista=ambiente" target="_self"><small>03 / INDICADORES</small><strong>Medio ambiente</strong><span aria-hidden="true">→</span></a>
    </div>
    """)


def sources():
    heading("05 / TRAZABILIDAD", "Fuentes y metodología",
            "Del dato abierto de la UPV a las series preparadas por el equipo.")
    st.markdown(f"""
### Archivos y cobertura

| Archivo preparado | Observaciones y periodo | Qué se muestra |
| --- | --- | --- |
| `energia_mensual_upv_normalizada.csv` | 132 meses, 2015–2025 | Consumo de la UPV en kWh |
| `energia_mensual_campus_normalizada.csv` | 396 meses por campus, 2015–2025 | Consumo de Vera, Gandia y Alcoi en kWh |
| `dataset_anual_campus.csv` | 33 campus-año, 2015–2025 | Consumo anual y seis indicadores con cobertura variable |
| `dataset_maestro_upv_anual.csv` | 10 cursos, 2015-16 a 2024-25 | Matrículas; solo dos columnas verificadas frente al Excel |

### Catálogos originales

- [Consumo de recursos · Portal de Transparencia UPV]({RESOURCE_URL})
- [Emisiones atmosféricas · Portal de Transparencia UPV]({EMISSIONS_URL})
- [Matrículas de Grado y Máster · UPVTransparent]({ENROLLMENT_URL})

Los CSV son **archivos preparados por el equipo**, no descargas directas del portal. Los mensuales conservan el nombre del archivo de procedencia; el campus mensual conserva también la fila. El contrato F3 del repositorio documenta la preparación de los archivos anuales y sus unidades.

### Qué se conserva

El eje mensual se construye con año y mes; la interfaz filtra y ordena filas. Los gráficos conservan las unidades de las columnas preparadas. Normalizar un formato no equivale a calcular un indicador normalizado. Una ausencia no se sustituye por cero; un cero publicado se mantiene.

### Qué queda fuera

No se integran fuentes en la aplicación ni se generan totales, ratios, variaciones, correlaciones o predicciones. No se interpretan asociaciones como causas. Las matrículas no se equiparan a personas únicas.
""")


def roadmap():
    heading("06 / EVOLUCIÓN", "Próximos pasos", "Dos alcances distintos para el proyecto GPR.")
    current, future = st.columns(2, gap="large")
    with current:
        st.markdown("""
### Sprint 1 · Versión exploratoria

- Series históricas mensuales y anuales.
- Comparación visual de campus y vistas individuales.
- Indicadores ambientales ya disponibles.
- Filtros, tablas, unidades y procedencia.
- Matrículas como serie académica independiente.

El alcance de la demo es descriptivo. No equivale a la aceptación docente ni al cierre de tareas.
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
