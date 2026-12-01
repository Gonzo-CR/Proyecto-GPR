# SCRUM-61 — Principales hallazgos y limitaciones del análisis energético UPV

## 1. Objetivo y alcance

Esta síntesis reúne los resultados ya validados y versionados de las tareas SCRUM-58 y SCRUM-59 para su comunicación en el dashboard y en el informe de Sprint 2. **No se unen cursos académicos y años naturales, no se recalculan indicadores con denominadores incompatibles y no se atribuyen causas sin evidencia**.

| Análisis | Unidad de observación | Periodo | Alcance |
| --- | --- | --- | --- |
| SCRUM-58: consumo absoluto y kWh/matrícula | UPV global, curso académico | 2015-16 a 2024-25; septiembre–agosto | Energía UPV total, suma de matrículas oficiales del curso y cociente |
| SCRUM-59: energía por superficie | Cada campus, año natural | 2019 a 2024; enero–diciembre | Indicadores oficiales de energía total por m² y electricidad de red por m², separados |
| SCRUM-59: control de calidad | Cada campus, año natural | 2025, revisión independiente | Datos conservados, excluidos de la tendencia principal |
| SCRUM-60: emisiones | — | — | **Fuera de alcance por decisión del equipo**; no se calcularon emisiones absolutas |

Los periodos son **diferentes** entre SCRUM-58 y SCRUM-59. Las conclusiones pueden exponerse en un informe común, pero **los valores no pueden cruzarse fila a fila, correlacionarse por año ni tratarse como una serie conjunta equivalente**.

## 2. SCRUM-58 — Consumo absoluto frente a consumo por matrícula

| Magnitud | Curso 2015-16 | Curso 2024-25 | Variación |
| --- | ---: | ---: | ---: |
| Consumo absoluto de energía UPV | 44,027 GWh | 47,047 GWh | **+6,86 %** |
| Registros de matrícula | 23.215 | 30.876 | **+33,00 %** |
| Intensidad energética por matrícula | 1.896,47 kWh/matrícula | 1.523,74 kWh/matrícula | **−19,65 %** |

**Hallazgo:** el número de matrículas crece en el periodo observado mucho más que el consumo energético total. Por eso disminuye el cociente de kWh por matrícula. No implica necesariamente una mejora de eficiencia real del campus: los registros de matrícula no representan personas únicas, ocupación presencial ni superficie utilizada.

**Variación interna:** en 2019-20 la energía de la serie académica cae con respecto al curso anterior (−12,53 %), mientras las matrículas aumentan (+3,46 %). La causa no está determinada con los datos actuales.

**Control temporal:** el consumo de cada curso se construye sumando septiembre–diciembre del año inicial y enero–agosto del siguiente; esta elección se documenta como convención de análisis y deberá confirmarse contra la definición histórica institucional de los cursos.

**Fuente:** `05_resultados/tablas/SCRUM-58_comparacion_absoluta_normalizada.csv`; `05_resultados/analisis/SCRUM-58_comparacion_absoluta_normalizada.md`.

## 3. SCRUM-59 — Consumo energético por superficie construida

Indicador oficial **energía total por superficie construida** (kWh/m²), comparado exclusivamente entre años naturales y por campus:

| Campus | 2019 | 2024 | Variación 2019–2024 |
| --- | ---: | ---: | ---: |
| Alcoy | 89 | 75 | **−15,73 %** |
| Gandía | 46 | 44 | **−4,35 %** |
| Vera | 75 | 69 | **−8,00 %** |

El indicador oficial de **electricidad de red por superficie construida** es una magnitud **distinta**, analizada por separado:

| Campus | 2019 (kWh/m²) | 2024 (kWh/m²) | Variación |
| --- | ---: | ---: | ---: |
| Alcoy | 43,39 | 41,00 | **−5,51 %** |
| Gandía | 45,57 | 43,84 | **−3,80 %** |
| Vera | 60,27 | 57,00 | **−5,43 %** |

**Hallazgo:** los tres campus presentan un menor valor de ambos indicadores en 2024 que en 2019, pero las tendencias intermedias no son monótonas; por ejemplo, el indicador de energía total en Alcoy sube de 72 en 2020 a 100 en 2021. No procede afirmar que la reducción está causada por una medida concreta de eficiencia o por un cambio en el uso de instalaciones.

La serie de **consumo absoluto anual por campus** se conserva solamente como referencia independiente. No está demostrada su equivalencia conceptual con el numerador del indicador oficial de energía total por m². **No se dividen las magnitudes para inferir superficie** ni se suman/promedian cocientes de los distintos campus.

**Fuente:** `05_resultados/tablas/SCRUM-59_superficie_2019_2024.csv`; `07_documentacion/metodologia/SCRUM-59_consumo_por_superficie.md`.

## 4. Control de calidad y anomalías

- **Vera, 2025:** el valor oficial de consumo total es **7,3 kWh/m²** y el de energía de red es **58,8 kWh/m²**. Dado el alcance de ambos indicadores, la diferencia requiere contraste con el proveedor y verificación del denominador; no se corrige de 7,3 a 73 por conjetura. Todo 2025 queda fuera de las tendencias principales de SCRUM-59.
- **Gandía, 2020:** total **34,00 kWh/m²** frente a red **34,08 kWh/m²**; se conserva como posible diferencia de redondeo **sin asegurar que esa sea su causa**.
- Se siguen las reglas de auditoría: valores originales intactos, anotación explícita de incidencias y ausencia de imputaciones.

**Fuente:** `05_resultados/tablas/SCRUM-59_revision_2025.csv`; tabla de SCRUM-59 para 2020.

## 5. SCRUM-60 — Decisión de alcance

El equipo ha excluido la comparación de emisiones absolutas y normalizadas por trabajador. Se dispone de indicadores en t CO₂e/trabajador, pero no se verificaron series comparables de emisiones absolutas ni trabajadores por campus y año natural para reconstruirlas; la serie de emisiones indirectas contiene abundantes ceros que requieren revisión metodológica. **No se realizaron cálculos de emisiones absolutas** ni se interpretaron los ceros como ausencia demostrada de emisiones.

Decisión documentada en el ticket Jira **SCRUM-60**, etiquetado `fuera-de-alcance` y cerrado como decisión de alcance, no como análisis realizado.

## 6. Respuesta a las preguntas de análisis

**¿Cómo evoluciona el consumo al considerar el tamaño de la universidad?** El consumo UPV por matrícula disminuye a lo largo de los cursos académicos analizados, aun cuando el consumo absoluto aumenta ligeramente de un extremo al otro. Esto muestra por qué es útil informar tanto de valores absolutos como de indicadores normalizados, pero la matrícula es un indicador aproximado de actividad, no una medida directa de ocupación o eficiencia.

**¿Cómo cambia la intensidad energética entre campus?** Los indicadores oficiales por m² muestran evoluciones diferenciadas; el valor de 2024 es menor que el de 2019 en los tres campus. No debe inferirse un indicador agregado de UPV a partir de promedios simples de los ratios.

**¿Podemos explicar las causas?** No. Factores como climatología, horarios, presencialidad, variación de superficies y cambios metodológicos no han sido controlados en estas comparaciones descriptivas.

## 7. Indicaciones para el dashboard y validación

1. **Separar explícitamente las vistas:** (a) *UPV por curso académico* y (b) *campus por año natural*. Etiquetar cada eje con su periodicidad y evitar un filtro anual común que sugiera equivalencia.
2. En la vista académica, mostrar consumo UPV (GWh), matrículas (registros, no estudiantes únicos) y kWh/matrícula; permitir comparar la evolución mediante índice base 100.
3. En la vista de campus, elegir indicador *energía total/m²* **o** *electricidad de red/m²*, y campus; incluir unidades, fuente y periodo en cada gráfico.
4. Mantener 2025 fuera de las tendencias de superficie hasta la revisión; mostrar una nota de calidad y, si se expone el dato, diferenciarlo visualmente como pendiente de verificación.
5. Marcar Gandía 2020 como dato a revisar; no inventar reemplazos ni superficie construida.
6. No mostrar un total UPV por m² obtenido como promedio simple ni un resultado de emisiones excluido.
7. Vincular las tablas y notas metodológicas originales para trazabilidad y facilitar la validación del equipo.

## 8. Puntos pendientes de confirmación

- Confirmar institucionalmente la correspondencia de septiembre–agosto con la referencia académica histórica de las matrículas.
- Confirmar el alcance del numerador absoluto de energía anual por campus antes de equipararlo al del ratio oficial por m².
- Solicitar aclaración de Vera 2025 (y revisar la diferencia menor de Gandía 2020).
- Revisar con el equipo la interpretación y visualización antes de dar SCRUM-61 por finalizada.

**Este documento resume resultados ya versionados; no modifica los valores ni amplía la cobertura de las fuentes.**
