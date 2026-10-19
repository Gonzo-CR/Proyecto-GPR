# SCRUM-26 — Preparación de indicadores anuales por campus

## Implementación

Script: `04_codigo/limpieza/prepare_normalized_indicators.py`

Normaliza técnicamente seis familias de indicadores anuales, manteniéndolas **separadas** y sin agregar cocientes entre campus:

| Salida intermedia | Filas esperadas | Unidad de salida |
|---|---:|---|
| energia_total_kwh_m2.csv | 21 | kWh/m² (origen MWh/m² × 1000) |
| energia_red_kwh_m2.csv | 33 | kWh/m² |
| renovable_kwh_trabajador.csv | 19 | kWh/trabajador |
| emisiones_indirectas_tco2e_trabajador.csv | 24 | t CO₂e/trabajador |
| emisiones_directas_tco2e_trabajador.csv | 33 | t CO₂e/trabajador |
| superficie_m2_trabajador.csv | 30 | m²/trabajador |

Se generan en `02_datos_intermedios/limpieza/indicadores/`, sin modificar `01_datos_originales/`.

Cada fila contiene `anio`, `campus`, `valor`, `valor_origen`, unidades originales y de salida, nombre original del campus, archivo y línea de procedencia. Los CSV usan UTF-8 con BOM.

## Política A y límites

- Se aceptan solamente equivalencias conocidas para los nombres de campus (ALCOI/Alcoy, GANDIA/Gandía, VERA/Vera (Valencia)). No se asignan centros educativos ni campus no reconocidos.
- No se inventan valores para los 14 campus-años de renovables ausentes ni para superficie en 2020.
- Los ceros, incluidos los 19 de emisiones indirectas, se conservan tal y como aparecen en origen.
- Las filas cuya interpretación técnica falle se preservan *verbatim* en el informe de excepciones, no se borran de la fuente.
- Una familia con excepciones, claves candidatas repetidas o archivos fuente ilegibles se marca `ready_for_integration=false` y **no** debe usarse para construir un master definitivo hasta revisión.
- El script no fusiona cursos académicos y años naturales; tampoco suma o promedia ratios por trabajador.

Informe de calidad y excepciones: `05_resultados/informes_auditoria/limpieza_indicadores_observaciones.json`.

## Ejecución y aceptación

```bash
python 04_codigo/pruebas/test_prepare_normalized_indicators.py
python 04_codigo/limpieza/prepare_normalized_indicators.py
```

La validación debe confirmar los seis recuentos, ausencia de excepciones y conservación de ceros, años y unidades. **La ejecución local todavía está pendiente de confirmación por parte del equipo.** Los controles técnicos no sustituyen la revisión de compatibilidad metodológica de los indicadores.

## Próximas decisiones

Mantener estudiantes por curso académico sin vincular a años naturales hasta el acuerdo del equipo. Una vez validado este código, se puede pasar a la preparación separada de las matrículas y al contrato de integración anual.
