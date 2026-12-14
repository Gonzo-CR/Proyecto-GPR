# SCRUM-59 — Metodología validada y límites de comparabilidad

## Decisión del equipo (Sprint 2)

1. **Únicamente años naturales** (enero–diciembre) para SCRUM-59. La disponibilidad es 2019–2025; el análisis principal se restringe a **2019–2024**.
2. Analizar **dos indicadores oficiales por separado**: consumo total por superficie construida y consumo de electricidad de red por superficie construida; ambos en kWh/m². El primero incluye electricidad convencional, alternativa y combustibles. La serie de red eléctrica no tiene ese alcance.
3. La serie de consumo anual absoluto por campus se puede mostrar como **referencia independiente**, pero su equivalencia conceptual con el numerador del indicador de energía total por m² **no está verificada**. No derivar superficies ni atribuir correspondencia a las tasas sin comprobar las definiciones.
4. **2025 separado** para control de calidad, fuera de las tendencias principales.
5. Mantener y señalar observaciones cuestionables **sin alterar los valores originales** (estrategia de auditoría A).
6. Comparar **Alcoy, Gandía y Vera separadamente**. No promediar los cocientes campus para representar UPV.

## Datos y definiciones

- Tabla anual de campus: \`03_datos_procesados/integracion/dataset_anual_campus.csv\`. La clave analizada es \`(anio,campus)\`, *nunca* \`curso_academico\`.
- Diccionario oficial conservado: \`07_documentacion/fuentes/diccionario_med-amb-consumo-total-energ.txt\`; fuente en MWh/m² convertida a kWh/m² multiplicando por 1000.
- Red eléctrica: \`07_documentacion/fuentes/diccionario_med-amb-consumo-energ-elec.txt\`; fuente en kWh/m², sin conversión.
- Las metadatas \`med-amb-consumo-total-energ.json\`, \`med-amb-consumo-energ-elec.json\` y \`med-amb-consumo-energ-anual.json\` indican fechas explícitas desde el 1 de enero hasta el 31 de diciembre de cada año.

## Análisis reproducible

Ejecutar desde raíz: \`python 04_codigo/indicadores/analyze_energy_by_area.py\`

Salidas:
- \`05_resultados/tablas/SCRUM-59_superficie_2019_2024.csv\`: 18 filas (3 campus × 6 años), valores oficiales de energía total y de red por superficie, referencias absolutas y variaciones anuales **dentro de cada indicador**. La referencia absoluta se etiqueta como \`compatibilidad_absoluto_total=no_verificada\` y NO se utiliza para producir ningún ratio nuevo.
- \`05_resultados/tablas/SCRUM-59_revision_2025.csv\`: 3 filas de control de 2025, no incluidas en la tendencia principal.

Las diferencias porcentuales se calculan por indicador, campus y año natural, siempre respecto al **año natural anterior**. No hay joins con matrícula ni energía reorganizada septiembre–agosto. No se calcula ningún agregado UPV de kWh/m².

## Observaciones de calidad detectadas

- **Vera, 2025:** total 7,3 kWh/m² frente a red 58,8 kWh/m². Dado el alcance descrito en el diccionario y si coincide la superficie de referencia, los datos parecen incompatibles. NO corregir a 73 sin evidencia.
- **Gandía, 2020:** total 34 kWh/m² frente a red 34,08 kWh/m². Diferencia de 0,08 kWh/m² que podría deberse al redondeo, pero no se asume su causa; conservar y señalar.
- Los datos de 2025 de los tres campus quedan disponibles únicamente para análisis de calidad, aunque los otros dos campus no tengan la discrepancia de Vera.

## Interpretación y siguientes comprobaciones

Describir tendencias relativas en unidades kWh/m² para cada serie por separado. No equiparar disminuciones del ratio con efectos causales de eficiencia, ni comparar con kWh/matrícula sin una transformación temporal sustentada. Antes de unir numéricamente absolutos con tasas, comprobar el alcance de las fuentes anuales (electricidad, combustibles, autogeneración) y la superficie denominadora. Confirmar con el proveedor la anomalía de Vera 2025.

## Criterios de aceptación

- Cobertura exacta de 2019–2024 y tres campus: 18 filas.
- 2025 archivado como control en 3 filas, Vera marcado.
- Las unidades son explícitas y las dos categorías de energía se conservan separadas.
- Duplicados, faltantes y valores negativos provocan error en el script.
- Sin años académicos, promedios directos de ratios, imputación, corrección de datos fuente ni nuevas superficies derivadas.
- Pruebas: \`python 04_codigo/pruebas/test_scrum_59_area.py\`.


## Presentación en el dashboard final

Campus permite elegir total/red y uno o varios campus. Medio ambiente reutiliza
el mismo lector y componente cuando se selecciona superficie. En ambas rutas la
tendencia principal usa exclusivamente 2019–2024. La revisión de 2025 queda en
una tabla aparte y las alertas Vera 2025/Gandia 2020 son visibles. La variación
acumulada por campus reproduce `(ratio final / ratio inicial − 1) × 100`.
No se han modificado los resultados del análisis ni los originales.

Evidencias: [auditoría de resultados web](../../08_entregas/entrega_final/AUDITORIA_RESULTADOS_WEB.md)
y [pruebas](../../08_entregas/entrega_final/PRUEBAS_DASHBOARD_FINAL.md).
