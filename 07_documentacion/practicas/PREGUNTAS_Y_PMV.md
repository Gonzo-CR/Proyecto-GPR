# Preguntas de investigación, alcance y PMV

Borrador técnico del 18/10/2026 para SCRUM-14 y SCRUM-15. Requiere revisión de Jorge y del equipo y validación del alcance con la profesora, que actúa como Product Owner según la guía docente. No contiene resultados de análisis ni hipótesis aceptadas por el equipo.

## Problema y preguntas

Pregunta principal: ¿cómo ha evolucionado el consumo energético y la generación de emisiones de la UPV en relación con los indicadores disponibles de tamaño y actividad?

| Pregunta propuesta | Datos y ámbito | Tipo y limitación |
| --- | --- | --- |
| ¿Cómo evoluciona el consumo anual y su perfil mensual? | Consumo UPV y por campus, kWh, años naturales 2015-2025 | Descriptivo. Proponer 2015-2024 como ventana de diez años; no descartar 2025 sin decisión |
| ¿Cambian las diferencias entre Vera, Gandía y Alcoy? | Consumo por campus con iguales conceptos y periodos | Descriptivo. Comparar absolutos y evitar atribuir diferencias a eficiencia sin normalización compatible |
| ¿La evolución absoluta coincide con la intensidad por superficie? | Energía total por superficie, disponible desde 2019, MWh/m² | Descriptivo. Ventana propia; no extenderla ficticiamente a 2015 |
| ¿Cómo cambia la energía renovable generada por trabajador? | Indicador oficial por campus, kWh/trabajador y año | Descriptivo. No es porcentaje renovable ni generación total |
| ¿Cómo evoluciona el indicador de emisiones indirectas por trabajador? | Toneladas CO2e/trabajador, desde 2018 | Descriptivo. Considerar cambios de contabilización y garantías de origen; no equivale a cero emisiones físicas de todo el campus |
| ¿Es viable construir energía por matrícula? | Energía por año natural y alumnado de Grado/Máster por curso | Pregunta metodológica pendiente. Las matrículas por titulación no acreditan personas únicas y excluyen intercambio entrante |

Hipótesis de trabajo, todavía sin contrastar: la tendencia absoluta puede diferir de la intensidad por superficie; los campus pueden presentar perfiles estacionales distintos; los cambios del indicador de emisiones no tienen por qué reproducir los del consumo. No se afirma su confirmación.

Los contrastes estadísticos y la correlación pertenecen a SCRUM-65 y SCRUM-74. Antes de utilizarlos habrá que fijar pares comparables, tamaño muestral, dependencia temporal y tratamiento de años extraordinarios. Una correlación temporal no demuestra causalidad. No se calculan valores p ni predicciones en este borrador.

## Producto y límites

PMV final propuesto: dashboard local Streamlit con una serie energética real, selector de periodo, unidades visibles, consulta de datos y fuentes, y explicación de limitaciones. Incorporar comparaciones de campus e indicadores normalizados solo cuando se valide su compatibilidad. Evitar que todos los indicadores del backlog sean requisito del primer producto útil.

Must propuesto: procedencia, consumo absoluto, resultado reproducible, una visualización útil, unidades, limitaciones y validación de cifras. Should: comparación de campus y de intensidad por superficie. Could: renovables, emisiones ampliadas y predicción según datos y tiempo. Won't: agua, atribución causal, ranking de eficiencia sin ajuste compatible y emisiones totales derivadas de indicadores por trabajador sin plantilla compatible.

Esta selección es una propuesta de recorte del PMV, no modifica los valores MoSCoW actuales de Jira. Por ejemplo, SCRUM-65 figura Must Have en Jira, pero puede quedar fuera de la primera versión navegable sin retirarlo del proyecto.

## Incremento del Sprint 1

Propuesta para las seis Features actuales: fuentes auditadas, preguntas y contrato de indicadores revisados, y una primera consulta demostrable de consumo mensual. Ya existe el script de preparación y su salida local de 132 filas. No hay dashboard ni visualización de usuario implementados. Por ello no se declara que exista todavía un PMV del producto. En la reunión de capacidad se debe concretar cómo mostrar ese primer valor sin posponer todo el producto al final.

El Sprint 2 debe ampliar un recorrido funcional completo, no convertirse únicamente en una fase de integración. La propuesta de siete sesiones del PDF del equipo es una lista técnica, no el calendario oficial ni siete Sprints.

## Aceptación propuesta

SCRUM-14: pregunta central y subpreguntas vinculadas a datos reales; hipótesis identificadas como no contrastadas; periodos y población explícitos; limitaciones causales y temporales; revisión de Jorge y otra persona.

SCRUM-15: PMV demostrable y criterio de prueba; imprescindible frente a opcional; exclusiones; indicadores condicionados por disponibilidad; acuerdo de capacidad y validación del alcance con el Product Owner. Guardar evidencia de la decisión, no presentar este borrador como aprobación docente.

Fuentes: [inventario](../inventario_datasets/inventario_datasets.csv), [catálogo](../fuentes/catalogo_fuentes.md), [especificación de indicadores](../diccionario_variables/diccionario_indicadores.md) y [Lessons_PL](https://poliformat.upv.es/portal/site/GRA_14018_2026/tool/f8154761-6a5e-4f5a-bb8c-3053bf3d7bbf), consultado con acceso autorizado el 18/10/2026.
