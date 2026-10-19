# F3 — Contrato de integración: datasets maestros anuales

## Entregables reproducibles

El script `04_codigo/integracion/build_master_datasets.py` crea, a partir de **intermedios ya preparados y auditados**, dos archivos finales:

1. `03_datos_procesados/integracion/dataset_anual_campus.csv` — 33 filas esperadas, clave `(anio,campus)`, 2015–2025 × ALCOI/GANDIA/VERA.
2. `03_datos_procesados/integracion/dataset_maestro_upv_anual.csv` — 11 filas esperadas, clave `anio`, 2015–2025, consumo total en kWh/GWh y **dos escenarios** de kWh por matrícula.

Un tercer archivo `05_resultados/informes_auditoria/master_datasets_control.json` registra cobertura y comparación disponible.

### Campus: valores y unidades

- `energia_anual_kwh`: consumo anual por campus en kWh, sumado desde sus 12 meses y previamente contrastado con el archivo anual oficial.
- `energia_total_kwh_m2`: indicador originalmente publicado en MWh/m², multiplicado explícitamente por 1000.
- `energia_red_kwh_m2`: indicador de electricidad de red en kWh/m².
- `renovable_kwh_trabajador`: generación renovable por trabajador (kWh/trabajador).
- `emisiones_indirectas_tco2e_trabajador`: t CO₂e/trabajador.
- `emisiones_directas_tco2e_trabajador`: t CO₂e/trabajador.
- `superficie_m2_trabajador`: m²/trabajador.

**No son magnitudes intercambiables:** energía total por superficie no es idéntica al consumo de electricidad de red por superficie; la columna de consumo absoluto en kWh no debe equipararse a una suma de intensidades. Ningún indicador por trabajador se agrega o promedia como valor global UPV.

Los campos de indicadores sin observación oficial se dejan **vacíos (NA)**. Un cero genuino queda `0`. No se crean filas sintéticas de indicadores ni se rellena 2020 de superficie o los campus-años no publicados en renovables.

### UPV: dos escenarios

Se agregan los consumos anuales absolutos de los tres campus como consumo energético anual UPV; no se añaden como un cuarto campus independiente.

- `curso_inicio`, `matriculas_inicio`, `kwh_por_matricula_inicio`: alineación por inicio del curso.
- `curso_fin`, `matriculas_fin`, `kwh_por_matricula_fin`: alineación por final del curso.
- `comparacion_comun`: ambos escenarios tienen denominador para ese año.
- `diferencia_kwh_por_matricula_fin_menos_inicio`: diferencia absoluta B − A.
- `diferencia_relativa_pct_fin_vs_inicio`: cambio porcentual de B respecto a A.

Las matrículas son **registros de matrícula por titulación/centro**, no estudiantes únicos. El KPI se denomina **kWh por matrícula**. No se asignan matrículas a campus.

## Protección ante errores

El script se detiene si faltan archivos intermedios o diagnósticos, hay incidencias de reconciliación energética, existen indicadores marcados no aptos para integración o aparecen claves duplicadas y valores inválidos. No corrige ni sustituye originales.

## Pasos de ejecución desde la raíz del repo

```bash
git pull origin SCRUM-26-limpieza-energia-campus
python 04_codigo/pruebas/test_build_master_datasets.py
python 04_codigo/integracion/build_master_datasets.py
```

Si faltan ficheros intermedios, primero ejecutar `prepare_energy_campus.py`, `prepare_students.py`, `prepare_normalized_indicators.py` y `compare_enrollment_alignments.py`, en ese orden. Los CSV intermedios bajo `02_datos_intermedios/` están excluidos de Git y se generan localmente.

**Estado:** implementación subida al branch; ejecución real y revisión final pendientes de confirmación por el equipo. No se ha fusionado con `main`.
