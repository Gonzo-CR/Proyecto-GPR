"""Home, sources and roadmap for the classroom demo."""
from base64 import b64encode

import streamlit as st

from componentes.ui import ASSETS, EMISSIONS_URL, ENROLLMENT_URL, RESOURCE_URL, heading

PHOTO_SOURCE = "https://commons.wikimedia.org/wiki/File:UPV_Campus_Vera_desde_el_Aire_este_a_oeste.jpg"
PHOTO_LICENSE = "https://creativecommons.org/licenses/by/3.0/"


def home(energy_page, campus_page, environment_page):
    photo = ASSETS / "campus-vera.jpg"
    with st.container(key="hero-area"):
        intro, picture = st.columns([1, 1.05], gap="large", vertical_alignment="center")
        with intro:
            st.html("""
            <div class="hero-copy">
              <p class="hero-kicker">Gestión de Proyectos · Sprint 1</p>
              <h1>UPV Green Campus Analytics</h1>
              <p class="hero-description">Consumo energético y datos ambientales de la UPV.</p>
              <p>Queremos entender cómo cambia el consumo de energía en la universidad. Para empezar,
                hemos reunido datos abiertos de la UPV y de sus tres campus para consultar los
                registros y compararlos en el tiempo.</p>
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
    st.html("""
    <dl class="coverage">
      <div><dt>Periodo de las series de energía</dt><dd>2015–2025</dd></div>
      <div><dt>Campus incluidos</dt><dd>Vera, Gandia y Alcoi</dd></div>
      <div><dt>Cursos con datos de matrícula</dt><dd>2015-16 a 2024-25</dd></div>
    </dl>
    <div class="home-intro">
      <h2>Qué puedes consultar</h2>
      <p>Las series mensuales muestran cuándo cambia el consumo. Las series anuales permiten comparar
        los campus y consultar los indicadores ambientales disponibles. Las matrículas se presentan
        por curso, como una serie independiente.</p>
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
        Gestión de Proyectos. Es un prototipo del alumnado, ajeno a los servicios institucionales de la UPV.</p>
      <p>En la siguiente fase revisaremos qué series se pueden combinar y qué indicadores
        merece la pena calcular con los datos disponibles.</p>
    </section>
    """)


def sources():
    heading("Fuentes y metodología",
            "Los datos proceden del Portal de Transparencia de la UPV. Aquí puedes consultar los originales y los archivos que usamos en la web.")
    st.markdown(f"""
## Datos originales de la UPV

- [Consumo de recursos]({RESOURCE_URL})
- [Emisiones atmosféricas]({EMISSIONS_URL})
- [Matrículas de grado y máster]({ENROLLMENT_URL})
""")
    st.html("""
    <section class="source-index">
      <h2>Archivos que usamos en la web</h2>
      <dl>
        <div><dt>Consumo mensual de la UPV</dt><dd>132 meses entre 2015 y 2025, en kWh.<br>
          <code>energia_mensual_upv_normalizada.csv</code></dd></div>
        <div><dt>Consumo mensual de cada campus</dt><dd>396 registros en kWh, 132 para cada campus entre 2015 y 2025.<br>
          <code>energia_mensual_campus_normalizada.csv</code></dd></div>
        <div><dt>Consumo anual e indicadores ambientales</dt><dd>33 filas de 2015 a 2025, 11 por campus.
          La cobertura de los seis indicadores depende del indicador y del campus.<br>
          <code>dataset_anual_campus.csv</code></dd></div>
        <div><dt>Matrículas por curso académico</dt><dd>Diez cursos, del 2015-16 al 2024-25.
          Contrastamos el curso y el recuento con el Excel maestro.<br>
          <code>dataset_maestro_upv_anual.csv</code></dd></div>
      </dl>
    </section>
    """)
    st.markdown("""
## Cómo leer las series

Los gráficos usan los valores y unidades de estos archivos. Un hueco indica que falta un dato. Cuando el archivo registra un cero, se muestra como cero.

Las tablas de los gráficos mensuales identifican el archivo de origen. Las tablas mensuales por campus incluyen también la fila. El contrato F3 del repositorio recoge la preparación y las unidades de las series anuales.

Por ahora consultamos cada serie por separado. Cualquier cruce entre fuentes requiere comprobar que los periodos y las definiciones son compatibles.

## Datos complementarios para el Sprint 2

El archivo anual conserva la **superficie construida por trabajador** en m²/trabajador. Hay 30 registros de 33 posibles. Falta 2020 para Vera, Gandia y Alcoi. En el Sprint 2 podrá servir para contextualizar el tamaño de los campus.
""")


def roadmap():
    heading("Próximos pasos", "Primero hemos preparado los datos para consultarlos. Ahora toca decidir qué preguntas se pueden responder con ellos.")
    current, future = st.columns(2, gap="large")
    with current:
        with st.container(key="sprint-done"):
            st.markdown("""
## Sprint 1 · Qué hemos hecho

- Reunir y revisar los archivos de energía, medio ambiente y matrículas.
- Mostrar las series mensuales y anuales, con filtros por año, campus e indicador según la vista.
- Añadir tablas para consultar los valores y enlazar las fuentes de la UPV.
""")
    with future:
        with st.container(key="sprint-next"):
            st.markdown("""
## Sprint 2 · Qué queremos estudiar

1. Comprobar cómo se pueden alinear los años naturales y los cursos académicos.
2. Valorar si las matrículas pueden servir para calcular un indicador de consumo. El cálculo depende de que las series sean comparables.
3. Elegir los indicadores y análisis que permitan los datos. Revisaremos los resultados antes de sacar conclusiones.
""")
