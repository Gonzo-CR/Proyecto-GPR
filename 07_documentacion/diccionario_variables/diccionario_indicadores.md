# Diccionario de variables e indicadores del producto final

Los nombres se conservan como aparecen en CSV. Los indicadores por curso y por
año natural tienen claves diferentes y no se cruzan como si fueran equivalentes.

| Campo o familia | Unidad | Clave / cobertura | Definición y límite |
| --- | --- | --- | --- |
| `anio`, `mes`, `energia_kwh` | kWh/mes | Año natural y mes, UPV 2015–2025 (132) o campus (396) | Consumo mensual registrado; no normalizado |
| `energia_anual_kwh` | kWh/año | `anio`, `campus`, 33 filas | Consumo anual registrado; alcance no verificado como numerador de energía total por m² |
| `curso_academico`, `inicio`, `fin` | Curso, AAAA-MM | 2015-16 a 2024-25 | Septiembre del primer año hasta agosto del siguiente |
| `meses_energia` | Meses | Cada curso | Debe ser 12; auditoría mensual sin duplicados |
| `orden_mes` | Posición 1–12 | Curso y posición | 1 = septiembre, 4 = diciembre, 5 = enero, 12 = agosto |
| `energia_upv_kwh` | kWh/curso | Curso académico | Suma de doce consumos mensuales |
| `energia_upv_gwh` | GWh/curso | Curso académico | kWh / 1.000.000; SCRUM-58 redondea a tres decimales, SCRUM-65 conserva seis |
| `matriculas` | Registros de matrícula | Curso académico, UPV | Registros oficiales de grado y máster; no necesariamente personas únicas ni presencia diaria |
| `kwh_por_matricula` | kWh/matrícula | Curso académico | Energía del curso / matrículas del mismo curso; intensidad descriptiva |
| `indice_energia_base_100` | Índice | Base 2015-16 = 100 | Energía / energía base × 100 |
| `indice_matriculas_base_100` | Índice | Base 2015-16 = 100 | Matrículas / matrículas base × 100 |
| `indice_kwh_por_matricula_base_100` | Índice | Base 2015-16 = 100 | Intensidad / intensidad base × 100 |
| `variacion_energia_anual_pct`, `variacion_matriculas_anual_pct`, `variacion_kwh_por_matricula_anual_pct` | % | Cursos consecutivos | (Valor actual / anterior − 1) × 100; primer curso ausente |
| `anio_natural`, `campus` | Año / categoría | SCRUM-59, 2019–2024 | Enero–diciembre; Vera, Gandia y Alcoi |
| `energia_total_kwh_m2` | kWh/m² | Año natural y campus | Indicador oficial de energía total por superficie construida; incluye electricidad y combustibles según definición oficial. Original MWh/m² × 1000 |
| `energia_red_kwh_m2` | kWh/m² | Año natural y campus | Electricidad de red por superficie; no equivale a energía total |
| `variacion_total_m2_pct_vs_anterior`, `variacion_red_m2_pct_vs_anterior` | % | Año y campus | Variación anual del ratio correspondiente; 2019 sin precedente |
| `energia_anual_kwh_referencia`, `compatibilidad_absoluto_total` | kWh / estado | SCRUM-59 | Consumo absoluto de referencia; compatibilidad con numerador oficial no verificada |
| `alerta_calidad`, `incluir_en_tendencia_principal` | Texto / decisión | SCRUM-59 | Anomalías conservadas, revisión 2025 separada; no imputación |
| `renovable_kwh_trabajador` | kWh/trabajador | Año natural y campus, 19 valores | Energía renovable generada por trabajador; no porcentaje renovable |
| `emisiones_indirectas_tco2e_trabajador` | t CO₂e/trabajador | Año natural y campus, 24 valores | Serie oficial de emisiones indirectas eléctricas declaradas; cero no implica impacto ambiental total nulo |
| `emisiones_directas_tco2e_trabajador` | t CO₂e/trabajador | Año natural y campus, 33 valores | Serie oficial por combustibles; no comparativa con emisiones absolutas |
| `superficie_m2_trabajador` | m²/trabajador | Año natural y campus, 30 valores | Dato complementario conservado en tablas; no denominador inferido para otros indicadores |
| `delta_matriculas`, `delta_energia_upv_gwh` | Registros / GWh | Nueve pares entre cursos | Diferencias absolutas consecutivas, no variaciones porcentuales |
| `pearson_r`, `r_cuadrado`, `n` | Adimensional / pares | SCRUM-65 | Correlación, R² descriptivo y tamaño muestral; no causalidad |
| `regresion_pendiente_gwh_por_matricula`, `regresion_intercepto_gwh` | GWh/registro, GWh | SCRUM-65 | Coeficientes versionados de y = intercepto + pendiente × x, también aplicados a diferencias |
| `prevision_kwh`, `modelo`, `observado` | kWh/mes / identificador / observación | Doce meses de 2026 | Proyección estacional de referencia; observado está ausente en todas las filas |
| `observado_kwh`, `predicho_kwh`, `error_absoluto_kwh` | kWh/mes | Backtest 2022–2025, 48 meses por modelo | Valores fuera de muestra y error absoluto, origen anual móvil |
| `mae_kwh` | kWh/mes | 48 meses por modelo | Media del error absoluto |
| `wape_pct` | % | 48 meses por modelo | Suma de errores absolutos / suma del consumo observado × 100; no intervalo ni probabilidad |

Los valores de SCRUM-58 están redondeados para publicación; el dataset académico
conserva precisión del cociente. Las comprobaciones usan tolerancias de media
unidad del último decimal publicado. Las gráficas no sustituyen nulos por cero.
SCRUM-60 excluye la comparación absoluta/normalizada de emisiones.


## Evolución dinámica en la web · 14/12/2026

La UI calcula desde el dataset académico de precisión completa y los ratios
oficiales por campus. Las tablas SCRUM-58/59 son controles y no se sobrescriben.

| Campo de presentación | Unidad | Contrato |
| --- | --- | --- |
| `valor` | La del indicador | Valor numérico original, sin redondear para calcular |
| `diferencia_absoluta` | La del indicador | Actual − anterior; solo con dos datos en periodos consecutivos |
| `variacion_interanual_pct` | % | (Actual − anterior) / anterior × 100; no definido sin precedente, con hueco o denominador cero |
| `variacion_acumulada_pct` | % | (Actual − base) / base × 100; base = primer dato no ausente del mismo indicador y campus |
| `periodo_base`, `valor_base` | Periodo / unidad original | Referencia explícita por serie; cero no se sustituye por otra base |
| `periodo_anterior` | Periodo | Precedente utilizado realmente en la comparación interanual |
| `estado_interanual`, `estado_acumulada` | Texto | Motivo de ausencia o comparabilidad; no equivale a dato cero |

El cambio acumulado no es la suma de porcentajes interanuales. Los porcentajes se
redondean solo al mostrarlos, a dos decimales; los CSV descargables de los gráficos
conservan precisión. El formato español usa punto de miles y coma decimal:
47.047.043 kWh = 47,047043 GWh, mostrado como 47,047 GWh. Las tablas numéricas de
pantalla son copias formateadas y no modifican las fuentes.

En renovables, cambiar el periodo visible no rebasa el histórico de cada campus;
las bases pueden ser distintas y se muestran. Las variaciones de emisiones son
solo exploratorias: no acreditan comparabilidad histórica del denominador ni
reactivan la comparación descartada en SCRUM-60.
