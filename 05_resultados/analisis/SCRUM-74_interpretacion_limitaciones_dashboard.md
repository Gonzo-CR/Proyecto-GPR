# SCRUM-74 — Interpretación de resultados, limitaciones y requisitos para el dashboard

**Objeto:** desarrollar 5.3.1 (SCRUM-75), 5.3.2 (SCRUM-76) y 5.3.3 (SCRUM-77) a partir de resultados ya versionados. El trabajo es descriptivo y no modifica las mediciones ni convierte cursos académicos en años naturales.

## 5.3.1. Limitaciones del análisis (SCRUM-75)

| Código | Limitación | Regla para evitar interpretaciones erróneas |
| --- | --- | --- |
| L01 | SCRUM-58 emplea cursos académicos (septiembre–agosto); la convención aún requiere contraste institucional histórico | Mostrar explícitamente el periodo de los 12 meses y señalar la validación pendiente |
| L02 | Las matrículas son registros, no necesariamente estudiantes únicos ni presencia física | Usar siempre **kWh/matrícula**, nunca «kWh por estudiante único» |
| L03 | SCRUM-59 contiene años naturales (enero–diciembre), diferentes de SCRUM-58 | No unir datasets ni compartir un filtro temporal que sugiera equivalencia |
| L04 | No se ha verificado que el consumo absoluto anual por campus tenga exactamente el mismo alcance que el numerador oficial de energía total por m² | Mostrarlo solo como serie independiente; no inferir superficies |
| L05 | El consumo total por m² incluye fuentes eléctricas y combustibles; la electricidad de red por m² solo representa red eléctrica | Comparar cada indicador en su propia serie; no sumar conceptos |
| L06 | Los cocientes de los campus tienen superficies denominadoras diferentes | No promediar ratios para inventar un dato UPV global |
| L07 | Vera 2025: total 7,3 vs red 58,8 kWh/m²; Gandía 2020: total 34,00 vs red 34,08 kWh/m² | Conservar originales, indicar revisión, mantener 2025 fuera de la tendencia principal |
| L08 | No se controlan clima, horarios, ocupación o cambios de infraestructura | No atribuir causalidad a cambios en indicadores |
| L09 | SCRUM-60: faltan emisiones absolutas verificadas y denominadores de personal comparables | Dejar comparación de emisiones fuera de alcance sin generar cifras estimadas |

## 5.3.2. Conclusiones respaldadas por datos (SCRUM-76)

**C1 — Consumo UPV y matrículas por curso académico.** Entre 2015-16 y 2024-25 (septiembre–agosto), la energía absoluta aumenta de **44,027 a 47,047 GWh (+6,86 %)**; los registros de matrícula aumentan de **23.215 a 30.876 (+33,00 %)**. En consecuencia, el consumo por matrícula disminuye de **1.896,47 a 1.523,74 kWh/matrícula (−19,65 %)**. Se puede afirmar que el consumo relativo por registro de matrícula baja. **No** se puede concluir que la eficiencia energética real mejoró un 19,65 % ni que cada persona consume menos energía.

**C2 — Cambios entre cursos.** En 2019-20 la energía de la serie académica cae **−12,53 %** respecto al curso anterior, mientras las matrículas aumentan **+3,46 %**. Esta divergencia es descriptiva; los datos no permiten demostrar las causas.

**C3 — Energía total por superficie (solo años naturales 2019–2024).** Entre extremos: **Alcoy 89→75 kWh/m² (−15,73 %)**, **Gandía 46→44 (−4,35 %)** y **Vera 75→69 (−8,00 %)**. Los tres valores de 2024 son menores que los de 2019; no son descensos continuos, por ejemplo Alcoy pasa de 72 en 2020 a 100 en 2021.

**C4 — Electricidad de red por superficie: indicador distinto.** Para el mismo periodo natural: **Alcoy 43,39→41,00 kWh/m² (−5,51 %)**, **Gandía 45,57→43,84 (−3,80 %)** y **Vera 60,27→57,00 (−5,43 %)**. Este indicador no equivale al consumo energético total por m².

**C5 — Calidad y alcance.** Vera 2025 (total 7,3 frente a red 58,8 kWh/m²) permanece sin corrección y fuera de las tendencias principales. Gandía 2020 (34,00 frente a 34,08) se señala sin presuponer que se deba al redondeo. La comparación de emisiones de SCRUM-60 fue descartada por decisión explícita del equipo y **no** se presenta como implementada.

## 5.3.3. Preparación de resultados para el dashboard (SCRUM-77)

### Contratos de las vistas

**Vista A — UPV por curso académico:** fuente `05_resultados/tablas/SCRUM-58_comparacion_absoluta_normalizada.csv`, clave `curso_academico`, periodo septiembre–agosto. Mostrar GWh, matrículas oficiales (registros, no estudiantes únicos), kWh/matrícula y, opcionalmente, índice base 2015-16=100.

**Vista B — Campus por año natural:** fuente `05_resultados/tablas/SCRUM-59_superficie_2019_2024.csv`, clave `(anio_natural, campus)`, 18 registros para 2019–2024. Elegir **una** métrica en kWh/m² por gráfico: energía total o electricidad de red. No sumar ni promediar cocientes entre campus; `energia_anual_kwh_referencia` se mantiene separada mientras `compatibilidad_absoluto_total=no_verificada`.

**Control 2025:** fuente `05_resultados/tablas/SCRUM-59_revision_2025.csv`, únicamente revisión de calidad, nunca parte de la tendencia principal. Mostrar el aviso de Vera cuando aparezca.

### Textos breves para el dashboard

| Elemento | Texto recomendado |
| --- | --- |
| Cabecera A | **Consumo energético UPV por curso académico (septiembre–agosto)** |
| Etiqueta KPI A | **kWh por matrícula** — registros de matrícula, no estudiantes únicos |
| Hallazgo A | Entre 2015-16 y 2024-25, la energía aumentó 6,86 % y las matrículas 33,00 %; los kWh/matrícula disminuyeron 19,65 %. |
| Precaución A | El cociente por matrícula no demuestra por sí solo una mejora causal de eficiencia. |
| Cabecera B | **Intensidad energética por superficie — años naturales 2019–2024** |
| Selector B | Energía total (incluye combustibles) / Electricidad de red |
| Hallazgo B | Los tres campus presentan un menor valor de energía total por m² en 2024 que en 2019, con fluctuaciones intermedias. |
| Precaución B | No mezclar electricidad de red y energía total ni calcular un promedio simple de ratios por campus. |
| Nota 2025 | El año 2025 se muestra solo para revisión de calidad; el dato de Vera requiere verificación. |
| Nota emisiones | La comparación de emisiones absolutas y normalizadas está fuera de alcance por limitaciones de datos. |

### Revisión necesaria de la aplicación existente

En el código actual, `06_dashboard/data.py` utiliza la función `read_enrollment()` con el antiguo fichero `dataset_maestro_upv_anual.csv` y los campos `curso_inicio/matriculas_inicio`. **No es una fuente válida para mostrar automáticamente el nuevo KPI septiembre–agosto de SCRUM-58.** La integración deberá consumir explícitamente el dataset académico actualizado y mantener un filtro propio por curso académico.

El lector anual `read_annual_campus()` sí lee datos por año natural, pero la vista SCRUM-59 debe restringirse a 2019–2024 y separar los dos tipos de energía. Este ticket documenta requisitos; **no afirma que el dashboard ya esté adaptado**.

### Criterios de aceptación para la integración

1. Vista A usa únicamente cursos académicos y reproduce los valores extremos de C1.
2. Vista B usa solamente 2019–2024 por campus y reproduce los valores de C3/C4.
3. No se hace ningún join, correlación o filtro temporal común entre ambas vistas.
4. Cada gráfico muestra tipo de energía, unidad, periodo y fuente.
5. Se conservan avisos Gandía 2020 y Vera 2025; no hay datos imputados o corregidos sin evidencia.
6. No se publican promedios de ratios, superficies inferidas o emisiones absolutas.
7. Los textos y unidades se actualizan correctamente al cambiar indicadores.

## Fuentes internas

- `05_resultados/tablas/SCRUM-58_comparacion_absoluta_normalizada.csv`
- `05_resultados/analisis/SCRUM-58_comparacion_absoluta_normalizada.md`
- `05_resultados/tablas/SCRUM-59_superficie_2019_2024.csv`
- `05_resultados/tablas/SCRUM-59_revision_2025.csv`
- `07_documentacion/metodologia/SCRUM-59_consumo_por_superficie.md`
- `05_resultados/analisis/SCRUM-61_hallazgos_consolidados.md`
- `06_dashboard/data.py`
- Jira `SCRUM-60` (decisión documentada de fuera de alcance).

**Pendiente:** revisión del equipo, verificación del criterio histórico septiembre–agosto, aclaración de anomalías e integración y validación real en el navegador.