# SCRUM-58 — Comparación de consumo energético absoluto y normalizado

## Pregunta de análisis
¿Cómo cambió el consumo energético UPV de septiembre a agosto, y cómo cambia la lectura al normalizar por matrículas?

## Método
- Fuente: `dataset_upv_por_curso_academico.csv` (10 cursos, 2015-16–2024-25).
- Consumo absoluto: suma de 12 meses de energía UPV, expresada en kWh/GWh.
- Indicador normalizado: `kWh/matrícula = energía UPV del curso / suma de matrículas oficiales del curso`.
- Para comparar magnitudes con unidades distintas usamos índices `base 2015-16 = 100`; los cambios anuales se calculan respecto al curso anterior.
- Tabla reproducible: `05_resultados/tablas/SCRUM-58_comparacion_absoluta_normalizada.csv`.

## Resultados comprobables
| Variable | 2015-16 | 2024-25 | Cambio |
| --- | ---: | ---: | ---: |
| Consumo absoluto (GWh) | 44.027 | 47.047 | 6.86% |
| Matrículas | 23215 | 30876 | 33.00% |
| kWh por matrícula | 1896.47 | 1523.74 | -19.65% |

## Interpretación descriptiva
Entre el primer y el último curso, el consumo absoluto aumenta 6.86%, mientras que las matrículas aumentan 33.00%. El cociente kWh/matrícula disminuye 19.65%. Esto significa que **el consumo por registro de matrícula disminuye en el periodo observado**; no prueba por sí solo una mejora causal de eficiencia energética.

El curso 2019-20 presenta un descenso del consumo respecto al curso anterior, pero el conjunto de datos no demuestra su causa. Es necesario analizar separadamente las circunstancias de ese curso y los años posteriores.

## Limitaciones y siguientes pasos
1. **Matrículas no son estudiantes únicos**; pueden existir varias matrículas por persona y la cobertura no equivale a ocupación física del campus.
2. El periodo de consumo **septiembre–agosto** es una convención metodológica del Sprint 2; debe contrastarse con los cursos históricos y el periodo de referencia de matrícula.
3. Se mide el consumo UPV global, **no kWh por campus**. No se asignan matrículas a campus a partir de `CENTRO`.
4. La variación puede depender de superficie, horarios, climatología, actividades presenciales y otros factores no controlados; **no se atribuye causalidad**.
5. La comparación es de energía y matrículas; **no incluye emisiones**, que requieren fuentes y unidades compatibles (SCRUM-60).
6. El dashboard (SCRUM-79) debe mostrar unidades, periodo, procedencia, limitaciones y permitir alternar absoluto/normalizado.
