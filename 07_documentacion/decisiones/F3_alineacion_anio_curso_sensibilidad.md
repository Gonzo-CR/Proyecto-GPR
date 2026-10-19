# Decisión metodológica F3 — correspondencia entre cursos académicos y años naturales

**Fecha:** 2026-10-19  
**Decisión del equipo comunicada:** opción C: comparar las dos correspondencias y documentar los resultados como **análisis de sensibilidad**.

## Datos de origen

- El consumo energético se presenta por **año natural**, por ejemplo `2020` (enero–diciembre).
- Las matrículas se presentan por **curso académico**, por ejemplo `2019-20`. No se dispone de un recuento contrastado de personas únicas: los datos oficiales contabilizan matrículas válidas por titulación y centro, excluyendo estudiantes entrantes de intercambio.
- La tabla normalizada de matrículas mantiene `curso_academico` y **no** almacena un calendario inferido.

## Dos escenarios, ambos explícitos

| Escenario | Regla de enlace | Ejemplo para consumo de 2020 |
| --- | --- | --- |
| Inicio del curso (A) | `anio = año inicial de curso` | Matrículas de `2020-21` |
| Final del curso (B) | `anio = año final de curso` | Matrículas de `2019-20` |

**Ninguno de los dos representa una equivalencia temporal exacta**: son aproximaciones documentadas. El análisis de sensibilidad debe comparar tendencias, magnitudes y conclusiones; las posibles discrepancias se informarán, no se ocultarán.

## Reglas para implementar

1. Preservar las observaciones originales y `curso_academico`; las correspondencias se aplicarán en tablas **derivadas** y etiquetadas con `escenario_alineacion`.
2. Preparar dos vistas de KPI, no sustituir una correspondencia por la otra ni mezclar denominadores entre escenarios.
3. Denominar el indicador `kWh/matrícula` o `kWh/enrollment`, **no** afirmar que es energía por estudiante único.
4. No copiar el dato de otro año ni rellenar faltantes: un escenario sin matrícula compatible queda como `NA`.
5. Limitar comparaciones directas a los periodos en los que ambos escenarios tengan datos; publicar también los rangos efectivos por separado.
6. No inferir la pertenencia al campus a partir de `CENTRO` antes de acordar un mapa verificable.
7. Calcular cualquier KPI como `energia_anual_kwh / matriculas` solo si la agregación de matrículas se valida como indicador de matrículas y el denominador es mayor que cero.
8. Conservar trazabilidad a fuentes y versionar las reglas; una variación del resultado entre escenarios no valida causalidad.

## Coberturas esperadas según ficheros actuales

Los cursos `2015-16` a `2024-25` proporcionan:
- Escenario A: posibles enlaces para energía **2015–2024**.
- Escenario B: posibles enlaces para energía **2016–2025**.
- Comparación entre A y B para energía **2016–2024** (nueve años), pendiente de la comprobación de agregación y cobertura real.

## Pendiente antes de producir KPIs definitivos

- Revisar si la suma de matrículas por titulaciones es una base adecuada de normalización, su posible solapamiento y su cobertura (grado/máster; sin intercambio entrante).
- Decidir criterios de campus por centro únicamente para indicadores por campus.
- Verificar la conciliación final de datos energéticos y de matrícula antes de comparar escenarios.

**Estado:** decisión registrada; implementación y contraste de resultados pendientes.
