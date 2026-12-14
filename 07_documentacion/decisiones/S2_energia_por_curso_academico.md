# Sprint 2 — Energía mensual alineada por curso académico

**Origen:** feedback del profesor durante la Sprint Review 1. En vez de asignar un año natural completo a un curso, se suman los meses correspondientes. Para **2020-21**, septiembre–diciembre de 2020 + enero–agosto de 2021.

**Criterio de trabajo:** septiembre–agosto. El calendario institucional de la UPV usa este marco de referencia; antes de conclusiones sustantivas hay que confirmar que es comparable para todos los cursos históricos y que el recuento de matrículas representa bien la población de referencia. Doce meses de consumo no son doce meses lectivos.

## Trazabilidad y preparación

1. **Electricidad/energía mensual UPV:** \`03_datos_procesados/integracion/energia_mensual_upv_normalizada.csv\`; campos \`anio\`, \`mes\`, \`energia_kwh\`, \`archivo_origen\`. Procede de los CSV originales de consumo mensual.
2. **Matrículas:** ejecutar \`python 04_codigo/limpieza/prepare_students.py\` para generar \`02_datos_intermedios/limpieza/alumnos_matriculados_normalizados.csv\` desde los **10 CSV originales**. El script de agregación suma todas las filas por \`curso_academico\`, después de validar el informe de auditoría \`limpieza_alumnos_observaciones.json\`.
3. **Cálculo:** \`python 04_codigo/integracion/aggregate_energy_academic_year.py\`.
4. **Tests:** \`python 04_codigo/pruebas/test_aggregate_energy_academic_year.py\`.

## Salidas

- \`03_datos_procesados/integracion/dataset_upv_por_curso_academico.csv\`: una fila por curso con periodo, 12 meses, kWh, matrículas y **kWh/matrícula**.
- \`03_datos_procesados/integracion/auditoria_energia_meses_por_curso.csv\`: **12 filas por curso** con año, mes, kWh, **archivo original**, bloque septiembre–diciembre/enero–agosto, orden y suma acumulada. Permite rastrear exactamente los 120 meses utilizados en los diez cursos y verificar la suma final.
- Los datos mensuales de enero–agosto de 2015 y septiembre–diciembre de 2025 permanecen en el dataset original, pero **no se incluyen** en ninguno de los diez cursos con matrículas disponibles.

## Comprobaciones y limitaciones

Se rechazan meses faltantes, duplicados, valores inválidos, matrículas negativas, totales nulos y auditorías técnicas con excepciones. No se corrigen ni imputan originales. Las diez fuentes originales contienen 1.173 filas y sus sumas independientes por curso coinciden con los diez totales ya utilizados (23.215 a 30.876 matrículas).

**Este KPI no cuenta personas únicas.** La suma recoge matrículas oficiales por titulación/centro; no inferimos campus desde \`CENTRO\`. El consumo anual reagrupado en septiembre–agosto no equivale al consumo durante los días lectivos ni demuestra un vínculo causal con la matrícula.

Los cálculos anteriores por correspondencia inicio/fin quedan como análisis histórico, no como método principal del Sprint 2. **No utilizar los antiguos KPI del maestro anual** como fuente de matrícula; el nuevo cálculo lee el intermedio normalizado directamente. Los resultados y su interpretación se conservan en SCRUM-58/65/70/74; la integración final del dashboard corresponde a SCRUM-79/80.


## Integración en el producto final · SCRUM-79/80/97

La web utiliza el dataset académico validado y la tabla comparativa de SCRUM-58.
`06_dashboard/resultados.py` comprueba una clave por curso, doce meses, límites
septiembre–agosto, totales y correspondencia de matrículas. El antiguo maestro
por año natural no alimenta la vista normalizada. Las correlaciones se leen de
SCRUM-65 y la previsión de SCRUM-70, sin reajustar modelos al visitar la app.

La auditoría de 120 meses alimenta el mapa de calor por `orden_mes`. No se
incluyen los meses extremos de la serie que no forman cursos completos, aunque
siguen accesibles en el histórico de 132 meses. Los índices y variaciones
precalculados conservan su redondeo publicado y el primer cambio ausente.

Véase la [auditoría de la web](../../08_entregas/entrega_final/AUDITORIA_RESULTADOS_WEB.md)
y las [pruebas finales](../../08_entregas/entrega_final/PRUEBAS_DASHBOARD_FINAL.md).
