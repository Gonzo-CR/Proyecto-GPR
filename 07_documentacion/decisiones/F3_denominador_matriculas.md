# F3 — Aprobación del denominador: matrículas por titulación

**Decisión del equipo (19/10/2026): opción A.**

Se sumarán los recuentos oficiales `NUMERO_ALUMNOS_MATRICULADOS` de todas las filas válidas de cada curso académico para representar el volumen de **matrículas** (indicador de actividad), **no** el número de personas únicas.

## Reglas de cálculo

1. Partir de `02_datos_intermedios/limpieza/alumnos_matriculados_normalizados.csv`; conservar cada fila original técnicamente válida, incluidas las filas con una clave candidata repetida pero titulaciones diferentes.
2. Agregar por `curso_academico` sumando `matriculas`. Si hay excepciones técnicas de lectura, no considerar la serie completa hasta su revisión.
3. Conservar el indicador separado del consumo hasta aplicar explícitamente la decisión anterior de **dos escenarios de alineación**:
   - A (inicio): `2019-20 → 2019`.
   - B (fin): `2019-20 → 2020`.
4. En cada escenario el KPI se llamará **`kwh_por_matricula`** / **kWh por matrícula**. No utilizar `kWh por estudiante` ni afirmar que se trata de personas únicas.
5. La fuente oficial agrupa matrículas válidas por titulación y centro, sin estudiantes de intercambio entrantes. Es posible que una persona figure más de una vez; no existe identificador personal para comprobarlo.
6. No inferir asignaciones de campus y no completar años ausentes por extrapolación. Para comparar los dos escenarios usar solo sus años comunes.
7. La suma de matrículas es un **denominador proxy de actividad**; no demuestra causalidad ni equivale exactamente a la población física presente durante el consumo energético del año natural.

## Estado

Decisión aprobada. Implementación y validación de los dos escenarios pendientes. Esta decisión no implica modificar `01_datos_originales/`.
