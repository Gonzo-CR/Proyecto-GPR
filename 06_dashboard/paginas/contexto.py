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
    heading(
        "Fuentes y metodología",
        "Consulta qué datos utilizamos, cómo se construyen los indicadores y qué límites tienen las conclusiones."
    )

    st.markdown(f"""
## Fuentes originales

La fuente principal es el **Portal de Transparencia de la Universitat Politècnica de València (UPV)**:

- [Consumo de recursos]({RESOURCE_URL}): consumo energético y ratios por superficie construida.
- [Matrículas de grado y máster]({ENROLLMENT_URL}): registros oficiales de matrícula por curso académico.
- [Emisiones atmosféricas]({EMISSIONS_URL}): fuente consultada durante la auditoría; la comparación de emisiones absolutas y por trabajador quedó **fuera de alcance** por limitaciones de comparabilidad.

Esta web es un prototipo académico del equipo GPR; no representa un servicio oficial de la UPV.

## Qué periodo representa cada indicador

| Análisis | Unidad y cobertura | Periodo de referencia |
| --- | --- | --- |
| Energía UPV total | GWh, 2015-16 a 2024-25 | **Curso académico**, septiembre–agosto |
| Matrículas oficiales | Registros de matrícula, 2015-16 a 2024-25 | **Curso académico** |
| Energía por matrícula | kWh/matrícula, 2015-16 a 2024-25 | **Curso académico**, energía de septiembre–agosto |
| Energía total por superficie construida | kWh/m², tres campus, 2019–2024 | **Año natural**, enero–diciembre |
| Electricidad de red por superficie construida | kWh/m², tres campus, 2019–2024 | **Año natural**, enero–diciembre |

**Importante:** los cursos académicos y los años naturales **no son equivalentes**. Las dos familias de resultados se interpretan por separado y no se cruzan por una columna llamada «año».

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

## Calidad de datos y limitaciones

- **Vera 2025:** energía total **7,3 kWh/m²** frente a electricidad de red **58,8 kWh/m²**. Dato original conservado, pendiente de verificación. **2025 queda fuera de las tendencias principales por superficie**.
- **Gandía 2020:** total **34,00 kWh/m²** frente a electricidad de red **34,08 kWh/m²**. Posible efecto de redondeo, **no confirmado**.
- La evolución de los indicadores **no demuestra por sí sola causas** como clima, horarios, presencialidad o mejora de la eficiencia energética.
- **SCRUM-60 (emisiones):** excluido del análisis comparativo por falta de valores absolutos y denominadores de trabajadores verificados.
- Los valores originales no se corrigen ni imputan sin evidencia; los problemas detectados se señalan.

## Resultados documentados y reproducibles

Los archivos siguientes están versionados en el repositorio del proyecto:

- [SCRUM-58 — tabla de energía absoluta y kWh/matrícula](https://github.com/Gonzo-CR/Proyecto-GPR/blob/SCRUM-NN-Sprint-2/05_resultados/tablas/SCRUM-58_comparacion_absoluta_normalizada.csv).
- [SCRUM-59 — tabla por superficie, 2019–2024](https://github.com/Gonzo-CR/Proyecto-GPR/blob/SCRUM-NN-Sprint-2/05_resultados/tablas/SCRUM-59_superficie_2019_2024.csv).
- [SCRUM-59 — revisión de calidad 2025](https://github.com/Gonzo-CR/Proyecto-GPR/blob/SCRUM-NN-Sprint-2/05_resultados/tablas/SCRUM-59_revision_2025.csv).
- [SCRUM-61 — principales hallazgos y limitaciones](https://github.com/Gonzo-CR/Proyecto-GPR/blob/SCRUM-NN-Sprint-2/05_resultados/analisis/SCRUM-61_hallazgos_consolidados.md).
- [SCRUM-59 — metodología](https://github.com/Gonzo-CR/Proyecto-GPR/blob/SCRUM-NN-Sprint-2/07_documentacion/metodologia/SCRUM-59_consumo_por_superficie.md).

Las comparaciones del Sprint 2 **están preparadas y documentadas en estos archivos**, pero las visualizaciones exploratorias heredadas del Sprint 1 todavía no incorporan necesariamente esas tablas. En particular, la vista actual de matrículas utiliza el antiguo dataset maestro anual; **no se debe interpretar como la gráfica de kWh/matrícula de SCRUM-58**.

## Inventario del prototipo exploratorio

| Archivo preparado | Contenido |
| --- | --- |
| `energia_mensual_upv_normalizada.csv` | 132 observaciones mensuales de 2015 a 2025, en kWh |
| `energia_mensual_campus_normalizada.csv` | 396 observaciones mensuales por campus de 2015 a 2025 |
| `dataset_anual_campus.csv` | 33 registros anuales por campus, con cobertura variable según indicador |
| `dataset_maestro_upv_anual.csv` | Matrículas históricas mostradas en la vista exploratoria; **no equivale a la tabla comparativa de SCRUM-58** |

En las gráficas existentes, un hueco representa un dato ausente; el cero es un valor registrado. La metodología de los indicadores del Sprint 2 y los archivos originales son la referencia para una interpretación rigurosa.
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
