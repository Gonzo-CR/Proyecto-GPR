# Sprint 2 — Energía mensual alineada por curso académico

**Origen:** feedback del profesor durante la Sprint Review 1. En lugar de asignar un año natural completo a un curso, se suman los meses del periodo académico. Para el curso **2020-21**: septiembre–diciembre de 2020 + enero–agosto de 2021.

**Criterio:** septiembre–agosto. El calendario institucional 2026/27 de la UPV indica el periodo 1 de septiembre–31 de agosto (ver [calendario académico UPV](https://www.upv.es/perfiles/estudiante/calendario-academico-es.html)). La definición y comparabilidad de los cursos históricos y del recuento de matrícula se deben verificar antes de hacer inferencias: doce meses de energía no implican doce meses lectivos.

**Entradas:** `03_datos_procesados/integracion/energia_mensual_upv_normalizada.csv`; para los recuentos se leen solo `curso_inicio` y `matriculas_inicio` del maestro anual ya versionado. **No se usan** los dos KPI anteriores de inicio/fin ni se alteran datos fuente.

**Código:** `python 04_codigo/integracion/aggregate_energy_academic_year.py`

**Pruebas:** `python 04_codigo/pruebas/test_aggregate_energy_academic_year.py`

**Salida:** `03_datos_procesados/integracion/dataset_upv_por_curso_academico.csv` (cursos 2015-16 a 2024-25 previstos), con periodo, 12 meses, consumo total y kWh/matrícula.

**Reglas:** exigir 12 observaciones mensuales únicas, energía válida y matrícula positiva; si no, interrumpir con error. `kWh/matrícula` no equivale a energía por estudiante único. No inferir campus a partir de centros ni sumar intensidades campus. Revisar la conciliación y límites del denominador antes de interpretar resultados.

**Migración:** los escenarios anteriores quedan como análisis histórico de sensibilidad, no como método principal del Sprint 2. El dataset maestro por año natural y el dashboard existente permanecen sin cambios. Integración de la nueva métrica en Streamlit: SCRUM-79; comparaciones e interpretación: SCRUM-49 y SCRUM-74.
