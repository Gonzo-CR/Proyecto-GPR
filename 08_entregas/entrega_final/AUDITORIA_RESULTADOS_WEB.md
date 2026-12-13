# Auditoría de datos, gráficos y resultados

Base revisada: `496fd96`. Los originales y resultados de los compañeros se
conservan. La integración consume los CSV existentes; no vuelve a ajustar modelos.
Las pruebas están en `04_codigo/pruebas/test_dashboard_final.py`, junto a las
pruebas originales de SCRUM-58/59/65/70 y de preparación de datos.

## Contratos de lectura

`06_dashboard/resultados.py` valida columnas, claves, tipos numéricos, infinitos,
nulos y cobertura. Los lectores usan `st.cache_data`. No se rellenan ausencias.
Cada curso tiene un registro y doce meses únicos. Se verifican inicio, fin y
criterio septiembre–agosto, los totales y el cociente por matrícula. SCRUM-58
se comprueba contra el dataset académico sin hacer uniones que multipliquen filas.
SCRUM-65 conserva diez pares y nueve diferencias. La previsión contiene doce meses
de 2026 y `observado` ausente. El backtest contiene 96 filas: 48 por modelo.

## Trazabilidad de las gráficas

Rutas relativas a la raíz del repositorio. Directorio de integración:
`03_datos_procesados/integracion/`; tablas de resultados: `05_resultados/tablas/`.

| Gráfico / componente | Fuente | Unidad y periodo | Comprobación |
| --- | --- | --- | --- |
| Tarjetas de inicio | SCRUM-58 | GWh y kWh/matrícula 2024-25; cambio % desde 2015-16 | Última fila, índice normalizado menos 100; valores contrastados contra dataset académico |
| Histórico UPV y año seleccionado | `energia_mensual_upv_normalizada.csv` | kWh/mes 2015–2025 | 132 claves únicas, año cambia los 12 valores; AppTest y Chrome |
| Energía por curso | `dataset_upv_por_curso_academico.csv` | GWh/curso 2015-16..2024-25 | kWh / 1e6 solo para presentación; kWh exactos en tabla; suma de auditoría mensual |
| Variación energética | SCRUM-58 | % entre cursos consecutivos | Valor leído, comparado con `(actual/anterior − 1) × 100`; primero ausente |
| Estacionalidad | `auditoria_energia_meses_por_curso.csv` | GWh/mes, 10 × 12 | Pivot por curso y `orden_mes`; Sep–Dic primer año, Ene–Ago siguiente; tooltip kWh |
| Histórico de campus, anual y tres detalles | CSV mensual campus y dataset anual campus | kWh/mes, kWh/año, 2015–2025 | 396 y 33 filas; filtro de año y campus contrastado con fuente; escalas individuales señaladas |
| Superficie total/red | SCRUM-59 principal | kWh/m² por año natural 2019–2024 | 18 claves, dos conceptos separados; selector y valores de cada traza verificados |
| Revisión de superficie | SCRUM-59 revisión 2025 | kWh/m², 2025 separado | 3 filas conservadas; Vera 7,30 total frente a 58,80 red; no se incluyen en tendencia |
| Renovables | Dataset anual campus | kWh/trabajador, 19 valores | Vista reciente 2023–2025 completa; histórico con huecos, sin ceros imputados |
| Emisiones oficiales independientes | Dataset anual campus | t CO₂e/trabajador | 24 indirectas y 33 directas; 19 ceros indirectos conservados; excluida comparación SCRUM-60 |
| Matrículas | SCRUM-58 + referencia académica | Registros/curso | 10 valores positivos; correspondencia comprobada con preparación desde originales |
| Consumo por matrícula | SCRUM-58 | kWh/matrícula | Cociente con tolerancia de redondeo 0,0051; no usa `dataset_maestro_upv_anual.csv` |
| Índices base 100 | SCRUM-58 | Índice, 2015-16 = 100 | Cada serie / su primera observación × 100; las tres en unidad común |
| Variaciones de tres indicadores | SCRUM-58 | % | Tres series separadas por significado, unidad % común, primer curso nulo |
| Dispersión y recta | SCRUM-65 series y coeficientes | Matrículas/GWh o Δmatrículas/ΔGWh | n=10/9, X e Y correctos, recta con pendiente e intercepto versionados; r/R² contrastados |
| Previsión | SCRUM-70 previsión | GWh/mes 2026 previstos + 2015–2025 observados | Línea discontinua distinta; 12 valores equivalentes a 2025, suma 49.090.662 kWh; sin intervalos inventados |
| Tabla de modelos | SCRUM-70 métricas y backtest | MAE kWh/mes, WAPE % | Error absoluto, media y error acumulado / observado; sin fuga temporal según pruebas originales |
| Conclusiones | SCRUM-61/74 + tablas anteriores | Periodos y unidades explícitos | Coherencia con hallazgos versionados; límites visibles |

## Precisión y fórmulas

SCRUM-58 publica GWh con tres decimales, ratios e índices con dos. El gráfico por
curso parte de kWh exactos y convierte solo para lectura. SCRUM-65 usa GWh con seis
decimales: la correlación no se reconstruye desde la versión redondeada a tres.
Las tolerancias se ajustan a media unidad del último decimal publicado; no se
modifican resultados para aproximarlos a referencias del encargo.

- Intensidad = energía UPV del curso / matrículas del mismo curso.
- Base 100 = valor / valor inicial × 100.
- Cambio consecutivo = (valor actual / previo − 1) × 100.
- Cambio acumulado de superficie = (ratio 2024 / ratio 2019 − 1) × 100.
- Recta mostrada = intercepto publicado + pendiente publicada × matrículas.
- MAE = media de errores absolutos; WAPE = suma de errores / suma de observados × 100.

## Límites interpretativos

Se conserva la metodología de SCRUM-58/59/65/70/74/81. Los cursos y los años
naturales no son equivalentes; no hay un filtro global que los mezcle. La matrícula
no equivale a persona única u ocupación. La convención académica histórica requiere
confirmación institucional. No hay superficies inferidas ni medias simples de ratios.
Gandia 2020 conserva total 34,00 y red 34,08 kWh/m²; la hipótesis de redondeo no está
confirmada. Vera 2025 queda fuera de las tendencias principales.

La estadística es descriptiva y no controla confusores. La previsión de referencia
utiliza solo datos hasta 2025, aunque se consulte la web durante 2026; no incorpora
consumo real de 2026, intervenciones, clima ni intervalos. WAPE no es confianza.
La comparación absoluta/normalizada de emisiones sigue excluida por SCRUM-60.

No se ha proporcionado una rúbrica adicional ni se presupone aceptación de la
profesora por la sola existencia de la aplicación.
