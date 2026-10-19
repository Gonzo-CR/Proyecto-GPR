# SCRUM-25 — Resultados de auditoría reproducidos (19/10/2026)

## Política aprobada
**Estrategia A:** registrar anomalías y señalarlas sin modificar, eliminar, imputar ni reinterpretar valores originales. Las decisiones de limpieza o integración ambiguas requieren acuerdo posterior del equipo.

## Ejecución local comunicada
Comandos ejecutados por una integrante del equipo:

```bash
python 04_codigo/pruebas/test_master_readiness.py
python 04_codigo/auditoria/audit_master_readiness.py
python 04_codigo/pruebas/test_other_families.py
python 04_codigo/auditoria/audit_other_families.py
```

Se comunicaron 4 + 5 pruebas correctas (9 en total). La auditoría energética mostró 132 filas mensuales UPV, 396 mensuales campus, 11 anuales UPV y 33 anuales campus, todas sin claves repetidas o errores detectados; las cuatro sumas anuales concuerdan y existe 1 clave candidata repetida en alumnado.

## Indicadores ambientales: resultados observados

| Familia | Filas | Combinaciones campus/año ausentes dentro del intervalo observado | Claves repetidas | Valores exactamente cero | Errores técnicos |
|---|---:|---:|---:|---:|---:|
| total_energy_per_area | 21 | 0 | 0 | 0 | 0 |
| grid_energy_per_area | 33 | 0 | 0 | 0 | 0 |
| renewable_energy_per_employee | 19 | 14 | 0 | 0 | 0 |
| indirect_emissions_per_employee | 24 | 0 | 0 | 19 | 0 |
| direct_emissions_per_employee | 33 | 0 | 0 | 1 | 0 |
| built_area_per_employee | 30 | 3 | 0 | 0 | 0 |

Los recuentos se refieren a los periodos efectivamente cubiertos por cada familia, **no** implican cobertura desde 2015 para todas ellas. En particular, los tres valores ausentes de superficie corresponden a los campus de 2020.

## Interpretación y límites
- Las ausencias en renovables **no** equivalen a producción cero.
- Los ceros de emisiones son valores reportados; requieren nota metodológica y no deben cambiarse automáticamente.
- La ausencia de incidencias de formato o claves repetidas no garantiza exactitud científica.
- La auditoría detecta únicamente problemas cubiertos por sus reglas actuales; faltan controles sustantivos de cambios metodológicos, denominadores y correspondencia entre cursos académicos y años naturales.
- Ninguna media simple de razones por trabajador debe presentarse como indicador global UPV sin ponderaciones justificadas.

## Siguiente fase
1. Revisar incidencias con el equipo y conservar esta evidencia en SCRUM-25.
2. Acordar correspondencia de cursos académicos, criterios de campus y tratamiento de ausencias antes de implementar integraciones que los requieran.
3. Preparar F2.3: limpieza reproducible sin alterar `01_datos_originales/`.
4. Comprobar regresiones después de cada cambio y revisar PR antes de merge.

**Estado:** evidencia técnica reproducida localmente y reportada por el equipo. No constituye aceptación final de F2.2 ni validación completa de todos los datos.
