# F3 — Primer cálculo reproducible: energía por matrícula (sensibilidad)

## Decisiones confirmadas

- Denominador: **suma de matrículas oficiales válidas por titulación/centro**, no estudiantes únicos.
- Correspondencia temporal: **dos escenarios independientes**, inicio del curso y fin del curso; ninguno se considera equivalencia exacta.
- Política A: sin editar originales, sin imputación, sin eliminar filas repetidas y sin inferir campus de un centro.

## Implementación inicial

`04_codigo/integracion/compare_enrollment_alignments.py` utiliza únicamente los dos intermedios ya preparados:

1. `02_datos_intermedios/limpieza/alumnos_matriculados_normalizados.csv`
2. `02_datos_intermedios/limpieza/energia_anual_campus_desde_meses.csv`

Agrupa la energía por `anio` **sumando los tres campus**, siempre que las claves anuales no se repitan y la conciliación previa con la fuente oficial no tenga observaciones. Agrupa las matrículas por `curso_academico`, preservando todas las filas válidas conforme a la decisión del equipo.

Genera:

- `02_datos_intermedios/limpieza/sensibilidad_matriculas_dos_escenarios.csv`
- `05_resultados/informes_auditoria/sensibilidad_matriculas_control.json`

La tabla de escenarios contiene `anio`, `escenario_alineacion`, `curso_academico`, `energia_upv_kwh`, `matriculas`, `kwh_por_matricula` y `comparacion_comun`. Un año sin denominador compatible queda vacío, **no a cero**.

## Periodos esperados con las fuentes actuales

- Inicio de curso: 2015–2024
- Fin de curso: 2016–2025
- Años comunes para comparación: **2016–2024**

## Ejecución desde la raíz del repo

```bash
python 04_codigo/pruebas/test_compare_enrollment_alignments.py
python 04_codigo/integracion/compare_enrollment_alignments.py
```

Requisitos previos: haber ejecutado `prepare_students.py` y `prepare_energy_campus.py` correctamente. Si los diagnósticos tienen excepciones o la conciliación anual no coincide, **se detiene la producción del KPI** hasta revisar la fuente. Esto no corrige ni modifica datos.

## Límites

Esta entrega no crea un indicador por campus ni el master anual definitivo. Los dos escenarios son aproximaciones de desfases temporales y solo permiten comparar sensibilidad descriptiva. No se deducen estudiantes únicos ni se interpreta causalidad. Pendiente: revisar resultados reproducidos localmente, fuentes de población y el contrato de las tablas maestras.
