# Registro de datos y limitaciones

## Datos comprobados

Los CSV adjuntos y las tres copias versionadas tienen el mismo SHA-256. Los mensuales cubren 2015–2025: 132 filas UPV y 396 filas por campus (ALCOI, GANDIA y VERA). El anual tiene 33 claves campus-año. El [contrato F3](../07_documentacion/metodologia/F3_contrato_datasets_maestros.md) y el [catálogo de fuentes](../07_documentacion/fuentes/catalogo_fuentes.md) explican cómo se prepararon, sus unidades y su procedencia. Los valores anuales son entradas ya preparadas, no resultados generados por la web.

| Campo anual | Observaciones disponibles | Límite de esta copia |
| --- | ---: | --- |
| `energia_anual_kwh` | 33 | 2015–2025; no se recalcula desde los meses |
| `energia_total_kwh_m2` | 21 | 2019–2025; la conversión de MWh/m² a kWh/m² ya se hizo en la preparación |
| `energia_red_kwh_m2` | 33 | 2015–2025; solo electricidad de red |
| `renovable_kwh_trabajador` | 19 | 14 ausencias; Vera tiene toda la serie, Gandia no tiene dato antes de 2023 y Alcoi antes de 2021 |
| `emisiones_indirectas_tco2e_trabajador` | 24 | 2018–2025 completos para los tres campus en este CSV; 2015–2017 ausentes |
| `emisiones_directas_tco2e_trabajador` | 33 | 2015–2025; no se suma a emisiones indirectas |
| `superficie_m2_trabajador` | 30 | Falta 2020 en los tres campus |

Las celdas sin observación quedan vacías; las líneas se interrumpen en huecos. Se conservan los ceros del archivo; no se atribuye su causa ni se interpretan como ausencia. Los paneles por campus tienen escalas independientes.

## Excel de matrículas

`dataset_maestro_upv_anual.xlsx` contiene 11 registros en cada una de sus dos representaciones: una hoja con encabezado genérico y encabezado real en la fila 2, otra con líneas CSV serializadas. Se comparó la proyección `curso_inicio` y `matriculas_inicio` de ambas con `dataset_maestro_upv_anual.csv`. Coinciden los 10 pares de 2015-16 a 2024-25; en la fila de 2025 esos dos campos están vacíos.

No se detectó un `42` aislado en los campos de los registros de esta copia. No se sustituyó ni se reescribió ninguna celda. El lector rechaza un `42` en el campo de matrículas de una copia no validada y no muestra esa vista. No se leen para visualizar columnas de energía del maestro, ratios ni diferencias. Las matrículas son recuentos por titulación y centro, no estudiantes únicos; véase la [decisión del denominador](../07_documentacion/decisiones/F3_denominador_matriculas.md).

La inspección se puede repetir en modo lectura desde la raíz:

```powershell
.\.venv\Scripts\python.exe 04_codigo/auditoria/inspect_dashboard_excel.py "../dataset_maestro_upv_anual.xlsx"
```

## Pendientes

La vista exploratoria no demuestra relaciones entre energía y matrícula, emisiones o superficie. Para Sprint 2 quedan la revisión de integración y compatibilidad temporal, nuevos indicadores aprobados, análisis estadístico, posible previsión y validación final. No se ha realizado un despliegue público. La revisión del equipo y la aceptación docente siguen siendo independientes de las pruebas técnicas.
