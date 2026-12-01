# SCRUM-65 — Relaciones entre indicadores: análisis descriptivo

## Decisiones de comparabilidad (SCRUM-66)

Solo se usan **10 cursos académicos completos, 2015-16 a 2024-25**, con consumo UPV de **septiembre a agosto** y registros oficiales de matrícula del mismo curso: `03_datos_procesados/integracion/dataset_upv_por_curso_academico.csv`. No se realizan joins con años naturales, indicadores de superficie por campus ni emisiones (SCRUM-60 fuera de alcance).

**Precaución matemática:** no se correlaciona el consumo absoluto con `kWh/matrícula` como si fueran mediciones independientes: el primero figura en el numerador del segundo. Se analizan consumo UPV en **GWh** frente a **número de matrículas**. Son *registros*, no estudiantes únicos.

## SCRUM-67 — Correlaciones de Pearson

| Relación | Observaciones | r de Pearson |
| --- | ---: | ---: |
| Consumo (GWh) frente a matrículas, niveles de cada curso | 10 | **0,438647** |
| Variaciones absolutas entre cursos consecutivos (ΔGWh frente a Δmatrículas) | 9 | **0,089994** |

**Interpretación:** el vínculo lineal en niveles es positivo y moderado, pero la relación de las variaciones de un curso al siguiente es muy débil. Esto aconseja cautela ante tendencias temporales, factores externos no controlados y un tamaño muestral pequeño.

## SCRUM-68 — Regresión lineal simple

Ecuación descriptiva en niveles, ajustada por mínimos cuadrados ordinarios:

**Consumo UPV estimado (GWh) = 27,157127 + 0,000579354 × matrículas**.

**R² = 0,192411.** La recta describe cerca del 19,2 % de la variabilidad observada *dentro de esta muestra*, no un efecto causal ni una capacidad predictiva demostrada. No hay análisis multivariable, control de confusores, prueba de significación ni hipótesis de independencia temporal. La regresión sobre diferencias se documenta también en la tabla de resultados, pero no se presenta como modelo de pronóstico.

## SCRUM-69 — Visualización y uso

- Dispersión y recta descriptiva: `05_resultados/graficos/SCRUM-65_matriculas_energia.svg`.
- Series comparables y cambios: `05_resultados/tablas/SCRUM-65_series_comparables.csv`.
- Estadísticas para niveles y primeras diferencias: `05_resultados/tablas/SCRUM-65_correlacion_regresion.csv`.
- Código reproducible: `python 04_codigo/indicadores/analyze_indicator_relationships.py`.
- Pruebas: `python 04_codigo/pruebas/test_scrum_65_relations.py`.

**Para el dashboard:** mostrar la dispersión por curso, especificar muestra n=10, r≈0,439 y R²≈0,192, y añadir la advertencia «Correlación descriptiva, no causal». No mezclar con series del calendario natural ni interpretar el número de matrículas como estudiantes únicos.

## Limitaciones

N=10 y n=9 en cambios: estimaciones sensibles a observaciones individuales, tendencias y variaciones contextuales. Las matrículas pueden contar varias inscripciones por persona; la convención septiembre–agosto se mantiene como supuesto operativo pendiente de confirmación institucional. No usar la recta para prever años futuros ni afirmar que el aumento de matrículas cause mayor consumo.
