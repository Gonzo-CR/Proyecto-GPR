# Diccionario inicial de variables e indicadores

Borrador actualizado el 18/10/2026 para SCRUM-17, 18 y 19. Especifica, no implementa el dashboard ni afirma cálculos terminados. Unidades contrastadas con [diccionarios de origen](../fuentes/catalogo_fuentes.md) archivados y estructura real de CSV.

## Variables y contrato propuesto

Los nombres limpios son propuestas, no columnas ya implementadas en todas las familias.

| Origen real | Significado y tipo esperado | Tratamiento propuesto |
| --- | --- | --- |
| PERIODO | Año natural, puede aparecer como texto decimal | anio entero, sin confundir coma decimal con separador |
| MES | Mes en series mensuales | mes entero 1-12; comprobar 12 observaciones/año |
| MES en ficheros anuales | Campo heredado | No usarlo como mes: anual 2024 contiene MES=4 y una fila anual |
| CAMPUS | Vera, Gandía/Gandia, Alcoy/Alcoi | campus canónico tras verificar equivalencias |
| VALOR | Medición numérica dependiente del dataset | Variable específica con su unidad, no un valor que mezcle conceptos |
| CURSO | Curso académico, p. ej. 2024-25 | Conservar intervalo, no convertirlo automáticamente en año 2024 |
| COD_RUCT, TITULACION, CENTRO | Identificador y contexto de titulación | Código como texto; centro no acredita campus sin mapa revisado |
| NUMERO_ALUMNOS_MATRICULADOS | Matrículas válidas por título, sin intercambio entrante | No negativo; revisar claves y posibles matrículas múltiples |

Claves propuestas: mensual UPV (anio, mes); mensual campus (campus, anio, mes); indicador anual campus (campus, anio); alumnado (curso, COD_RUCT, CENTRO), pendiente de prueba de unicidad. Duplicados exactos no equivalen a duplicados de clave.

## Indicadores y fórmulas

| Indicador | Fuente | Fórmula/unidad | Condiciones |
| --- | --- | --- | --- |
| Consumo anual UPV | med-amb-consumo-energ-any-upv, PERIODO/VALOR | VALOR en kWh/año | 2015-2025. Contrastar con suma de 12 meses de med-amb-consumo-energ-mes-upv antes de afirmar equivalencia |
| Consumo anual campus | med-amb-consumo-energ-anual, CAMPUS/PERIODO/VALOR | VALOR en kWh/año por campus | 2015-2025; mismo concepto y periodo. Reconciliar suma campus con UPV |
| Intensidad energética total | med-amb-consumo-total-energ, CAMPUS/PERIODO/VALOR | MWh/m² de origen; multiplicar por 1000 para kWh/m² | 2019-2025. Incluye electricidad convencional/alternativa y combustibles |
| Electricidad de red por superficie | med-amb-consumo-energ-elec, CAMPUS/PERIODO/VALOR | kWh/m² | 2015-2025. No concatenar con intensidad total: conceptos diferentes |
| Emisiones indirectas por trabajador | med-amb-emis-indirect-efec-inv, CAMPUS/PERIODO/VALOR | t CO2e/trabajador, ya normalizado | 2018-2025. No total ni por alumno. Revisar garantías de origen y cambio contable desde 2019 |
| Renovables por trabajador | med-amb-consumo-energ-renov, CAMPUS/PERIODO/VALOR | kWh renovables/trabajador y año | Once archivos 2015-2025 con solo 19 filas: cobertura irregular por campus. No porcentaje ni suma de intensidades |
| Superficie por trabajador | med-amb-superficie-construida, CAMPUS/PERIODO/VALOR | m²/trabajador | Falta 2020 descargado. No superficie ni plantilla absolutas |
| Emisiones directas complementarias | med-amb-emis-direct-efec-inv, CAMPUS/PERIODO/VALOR | t CO2e/trabajador | 2015-2025. No sumar a indirectas sin validar mismo denominador/ámbito |
| Energía por matrícula, condicionado | Energía anual y alumnado por CURSO | E/N, kWh/matrícula, si N>0 y correspondencia aprobada | Todavía no validado. No llamarlo estudiante único; no desagregar campus sin mapa de centros |
| Variación interanual | Misma serie, población y unidad | Diferencia x(t)-x(t-1); porcentaje 100*(x(t)/x(t-1)-1) | Años consecutivos y base no cero. Base ausente/cero: no disponible, no 0% inventado |

No se dispone aquí de superficie absoluta ni plantilla absoluta verificadas para reconstruir totales. Una razón entre intensidades solo podría derivarse tras demostrar denominador y población idénticos. No se calcula automáticamente.

## Visualizaciones propuestas

| Vista | Datos/unidad y filtros | Aceptación |
| --- | --- | --- |
| Evolución UPV | Series mensual y anual separadas, kWh; años | No duplicar total anual con meses. Valores de gráfico contrastados con tabla |
| Comparación campus | Líneas/barras, mismo año y kWh | Etiquetas normalizadas y ausencias explícitas; sin ranking de eficiencia injustificado |
| Absoluto e intensidad | Paneles separados kWh y kWh/m², intersección válida | Conversión x1000 probada y unidades visibles, sin sumar ratios |
| Renovables | Serie por campus, kWh/trabajador | Huecos visibles; no porcentaje ni cero supuesto |
| Emisiones indirectas | t CO2e/trabajador con nota metodológica | Normalizado no presentado como total; descenso contable no prueba menor consumo |
| Fuentes | Dataset, cobertura, unidad, fecha y limitaciones | Cada vista remite a fuente y una selección vacía se comunica claramente |

## Aceptación por subtarea

- SCRUM-17: columnas reales, fuente, población, granularidad, unidad y clave candidata de cada indicador; señalar variables ausentes.
- SCRUM-18: fórmula dimensionalmente coherente, conversiones, compatibilidad, política de cero/ausencia y ejemplo comprobable; revisión de Gonzalo y otra persona. Ejemplo ilustrativo, no observación: 0,1 MWh/m² equivale a 100 kWh/m².
- SCRUM-19: vista vinculada a pregunta prioritaria con ejes, unidad, filtros y prueba contra tabla. Esta especificación no acredita gráficos implementados.

Dependencias propuestas: SCRUM-13 antes de aceptar 17/18; 14/15 y 18 antes de aprobar 19. Se puede redactar en paralelo, pero la aceptación requiere revisión metodológica y del alcance.
