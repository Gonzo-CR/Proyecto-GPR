# Guía completa del proyecto GPR

UPV Green Campus Analytics. Revisión del 18/10/2026 para Jorge, Gonzalo y Hemma. Preparada con ayuda de IA y pendiente de revisión del equipo. Distingue requisitos docentes comprobados, hechos observados y propuestas. Las tareas no se consideran finalizadas por la existencia de esta guía.

## Capítulo 1. Nuestro proyecto

Estudiamos cómo evoluciona la energía consumida y el indicador de emisiones de la UPV y qué cambia al considerar tamaño o actividad. Utilizamos datos abiertos de la propia universidad para evitar conclusiones basadas únicamente en consumos absolutos. El resultado previsto es un dashboard Python/Streamlit con fuentes, filtros y explicaciones.

Hay 112 CSV originales de once familias, con metadatos y licencia ODC-BY. El consumo energético tiene principalmente 2015-2025. El alumnado usa cursos 2015/2016-2024/2025; algunas intensidades empiezan más tarde. No existe una ventana única de diez años para todos los indicadores. [Inventario real](07_documentacion/inventario_datasets/inventario_datasets.csv), [fuentes](07_documentacion/fuentes/catalogo_fuentes.md) y [auditoría inicial](05_resultados/informes_auditoria/informe_auditoria_inicial.md).

La [propuesta de preguntas y PMV](07_documentacion/practicas/PREGUNTAS_Y_PMV.md) detalla límites. No analizamos agua. Predicción es opcional. No convertimos emisiones por trabajador en totales ni renovables por trabajador en porcentaje. Las matrículas no se presentan como personas únicas sin validación. Las herramientas actuales son Python, pandas, Git/GitHub, Jira y Codex; Streamlit todavía no está implementado ni figura como dependencia ejecutable.

## Capítulo 2. Cómo trabajamos

El Product Backlog contiene el trabajo del producto ordenado por valor. Las siete Epics agrupan áreas; las Features representan funcionalidades/actividades y las subtareas descomponen el trabajo. El Sprint tiene un objetivo común y una selección alcanzable. No es simplemente una carpeta ni una fase técnica aislada.

En la formulación de PL4, Product Backlog expresa qué y Sprint Backlog cómo. Para trabajar incluimos también el objetivo y la selección del Sprint, además del plan de subtareas. La [DoD propuesta](DEFINITION_OF_DONE.md) define cuándo un resultado puede aceptarse. El acuerdo docente prevalece sobre preferencias genéricas de Scrum.

Jira explica trabajo, responsables, estado, aceptación y bloqueos. GitHub conserva datos, código, documentos, revisiones y versiones. Una clave como SCRUM-13 en rama/commit/PR relaciona ambos, pero no prueba que la integración automática esté funcionando. PoliformaT contiene los requisitos y la entrega cuando se publique; no lo modificamos desde este trabajo. Codex ayuda a preparar y verificar, sin sustituir las decisiones del equipo ni fabricar evidencias.

La guía docente define a la profesora como Product Owner. No asignamos ese rol a un estudiante como hecho. El equipo debe confirmar su organización interna y quién facilita las reuniones.

## Capítulo 3. PL1

La sesión introduce principios ágiles, XP/Scrum/Kanban, Data Driven Scrum, Lean y herramientas, y pide formar equipos de hasta cuatro personas. El usuario ha identificado un equipo de tres y Jira muestra sus tres responsables. No hemos comprobado asistencia ni una aceptación docente del equipo.

No se ha localizado una entrega específica de PL1. La evidencia útil es poder explicar roles, backlog e incrementos aplicados al proyecto, sin generar documentación teórica innecesaria. [Revisión retrospectiva](07_documentacion/practicas/REVISION_PL1_PL4.md).

## Capítulo 4. PL2

Se pide elegir proyecto con datos de transparencia UPV, crear proyecto Jira software/Scrum team-managed, invitar a la profesora como viewer y empezar el backlog. Green Campus y sus fuentes están documentados. Team GPR tiene clave SCRUM, estructura team-managed y tablero con Sprints.

Lo no verificado es el acceso viewer de la profesora y la validación del alcance con ella. Que una persona sea asignable en Jira no demuestra que tenga ese rol. No se han concedido permisos. [Proyecto Jira](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-12) y [configuración auditada](07_documentacion/decisiones/INFORME_AUDITORIA_JIRA_GITHUB.md).

## Capítulo 5. PL3

Al terminar la sesión el proyecto debe estar definido con un backlog inicial: valor, PMV, Epics y priorización. Existen siete Epics y 23 Features del proyecto, además de un Feature de prueba. Los valores MoSCoW existen, pero muchos Must no garantizan una selección viable.

Hemos preparado un borrador que vincula preguntas con datasets y propone un PMV pequeño. No consta aún su aceptación. Revisar [preguntas/PMV](07_documentacion/practicas/PREGUNTAS_Y_PMV.md) y la [priorización](07_documentacion/sprints/PROPUESTA_SIGUIENTES_SPRINTS.md). No creamos otras siete Epics ni una tarea Jira por cada práctica.

## Capítulo 6. PL4: preparar Sprint 1

PL4 pide objetivo, selección, refinamiento y subtareas. El desarrollo ocupa tres sesiones incluyendo PL4, algo menos de un mes. Dedicar una reunión breve a planificar no obliga a estimar Story Points: la profesora los introduce en PL7.

Sprint real: `SCRUM Sprint 1`, ID 1, activo. Inicio 13/10/2026 11:56:04 Madrid; fin 03/11/2026 10:56:14 Madrid. Son fechas Jira, no calendario docente validado. En la lectura inicial del 18/10 su objetivo estaba vacío.

La selección real comprende SCRUM-12, 16, 20, 24, 25 y 26, con dieciocho subtareas. EPIC1 define la base; EPIC2 añade adquisición, calidad y primera preparación. No se retiran las tres últimas sin decisión del equipo. [Plan y aceptación por actividad](SPRINT_1_ESTADO.md).

El objetivo ya guardado en Jira incluye validar alcance e indicadores viables, disponer de fuentes trazables y una primera preparación reproducible de los datos prioritarios, con backlog, repositorio y normas de revisión para demostrar el primer valor del producto. Se ha releído tras guardarlo, manteniendo nombre, estado y fechas. El equipo debe revisarlo; no se atribuye una reunión de aprobación inexistente.

Jorge coordina las Features 12/24, Gonzalo 16/26 y Hemma 20/25 según Jira. Para las nueve subtareas de EPIC1, la propuesta de colaboración sigue esos tres grupos, con revisión cruzada. No es asignación efectiva. Las otras nueve siguen también sin asignar.

Plan propuesto sin fechas inventadas: en PL4 cerrar selección, revisar fuentes y empezar especificaciones; en PL5 ejecutar el trabajo prioritario y mostrar preparación real de datos; en PL6 revisar incremento, recoger feedback y reordenar backlog. Si no cabe, acordar una reducción que preserve un resultado útil. No basta con dividir dieciocho tareas entre tres para demostrar capacidad: falta disponibilidad real y alcance por tarea.

La dependencia principal es validar fuentes/unidades antes de aprobar fórmulas y después integrar. El diseño visual puede avanzar en paralelo con el contrato de datos. La [matriz](07_documentacion/trazabilidad/MATRIZ_POLIFORMAT_JIRA_GITHUB.xlsx) registra estado Jira y estado de validación por separado.

## Capítulo 7. Estado real

Verificado: repositorio privado, dos PR abiertas, 112 originales intactos, 112 auditorías legibles y salida mensual reproducible de 132 filas. Existen estructura y documentos; no están fusionados en main. En Jira hay 106 actividades, de las cuales siete son Epics, 24 Features y 75 subtareas. Dos son artefactos de prueba.

En curso según Jira: SCRUM-22 y 23. En revisión: SCRUM-13. Las demás del Sprint figuran en Tareas por hacer. Esa etiqueta está categorizada internamente como En curso; por ello no usamos los contadores de categoría para afirmar desarrollo real.

Pendiente: aceptar PMV y fórmulas, concretar carga y subtareas, revisión del equipo, maestro, indicadores calculados, dashboard, demo y presentación. Integración automática GitHub-Jira no confirmada. El Sprint 0 continúa activo con fin pasado; no lo cerramos sin autorización. [Auditoría vigente](07_documentacion/decisiones/INFORME_AUDITORIA_JIRA_GITHUB.md).

## Capítulo 8. Jira paso a paso

1. Abrir [SCRUM-12](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-12) y el proyecto Team GPR. Entrar en Backlog para revisar Product Backlog y Sprint 1, o en el tablero para seguir la ejecución.
2. Abrir cada Feature y sus subtareas. Comprobar persona asignada, descripción, prioridad, Sprint y enlaces. En nuestras subtareas el campo responsable está vacío: acordarlo, no asumir herencia del padre.
3. Revisar objetivo del Sprint y sus fechas. No iniciar un segundo Sprint ni cerrar Sprint 0 por confusión con el calendario académico.
4. Refinar una tarea con entregable y criterios concretos. Ejemplo SCRUM-18: unidades de origen, fórmula, población, periodo y casos en que no se puede calcular.
5. Enlazar el archivo/PR real y explicar la validación pendiente. Cambiar estado solo cuando refleje el trabajo, sin cierre automático por commit.
6. Guardar decisiones de recorte, bloqueos y feedback. En PL7 consensuar estimaciones con la dinámica docente; no sumar puntos de padre y subtareas como trabajo distinto.

## Capítulo 9. GitHub paso a paso

La copia principal es `GPR/Proyecto-GPR`, clon de [Gonzo-CR/Proyecto-GPR](https://github.com/Gonzo-CR/Proyecto-GPR). La carpeta `GPR/Trabajo GPR` queda como referencia de originales, sin borrarla ni sincronizarla en paralelo.

1. Antes de editar, ejecutar `git status --short --branch` y comprobar la rama y cambios ajenos.
2. Elegir una base que incluya los archivos necesarios. Hoy PR #2 depende de la rama de PR #1: no crear una rama desde main vacía esperando encontrar allí los datos.
3. Crear una rama solo para trabajo real, con clave Jira. Ejemplo futuro: `SCRUM-13-auditoria-datasets`. No ejecutar ese ejemplo si ya se trabaja en una PR adecuada.
4. Editar únicamente lo necesario. Los CSV originales no se transforman. Ejecutar pruebas y revisar `git diff`.
5. Hacer commit con clave Jira, push sin force y PR contra la base adecuada. Solicitar revisión a otra persona del equipo.
6. Solo fusionar con autorización. Cuando se fusione PR #1, revisar/reorientar PR #2 hacia main antes de su fusión para evitar repetir cambios.

[CONTRIBUTING](CONTRIBUTING.md) contiene los comandos de reproducción. Las comprobaciones automáticas no sustituyen revisión de unidades, alcance ni aceptación docente.

## Capítulo 10. Codex: encargos concretos

Estos son ejemplos, no acciones ya realizadas:

- Consulta: «Lee SCRUM-13 y sus evidencias actuales. Separa estado Jira, resultado comprobado y aceptación pendiente. No cambies Jira».
- Dataset: «Audita el CSV de energía mensual UPV de 2020. Comprueba periodo, separador, unidades y duplicados sin modificar el original. Compara su hash con el manifiesto».
- Documento: «Actualiza el borrador SCRUM-14 usando el inventario real. Identifica hipótesis no contrastadas y decisiones pendientes. No atribuyas al equipo acuerdos nuevos».
- Script: «Revisa `04_codigo/limpieza/prepare_energy_monthly_upv.py`. Propón y prueba el cambio mínimo necesario sin modificar raw ni inventar valores ausentes».
- Rama: «Comprueba estado y base actuales y crea una rama SCRUM-13 solo si hay cambios reales y no duplica una PR abierta. Conserva cambios ajenos».
- PR: «Prepara una PR con clave Jira, criterios y pruebas. Indica la base correcta y solicita revisión. No hagas merge».
- Entrega: «Contrasta PL4 con la matriz y archivos reales. Comprueba objetivo, selección y subtareas. No inventes evidencia ni envíes nada a PoliformaT».

No compartir contraseñas, códigos o tokens con Codex en el chat ni guardarlos en archivos. La asistencia de IA se revisa por el equipo y se usa conforme a las reglas docentes; no se presenta texto generado como prueba de trabajo que no se haya realizado. Referencia general de trabajo y verificación: [documentación oficial de OpenAI](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex).

## Capítulo 11. Siguientes prácticas

La [hoja de ruta](07_documentacion/sprints/PROPUESTA_SIGUIENTES_SPRINTS.md) desarrolla PL5-PL10 con requisitos, Jira, datos, resultados y comprobaciones. PL5 es ejecución del Sprint 1; PL6 revisión y feedback; PL7 planificación/estimación del Sprint 2; PL8 desarrollo; PL9 retrospectiva del proyecto; PL10 presentación de diez minutos. No se crean hoy Sprints futuros ni se ejecutan esas prácticas.

La implementación técnica de integración, indicadores y dashboard deberá seleccionarse por recorridos de valor y capacidad del segundo Sprint, no por siete fases rígidas. La predicción no puede desplazar la demo, pruebas o fuentes del PMV.

## Capítulo 12. Preparar entregas

Antes de presentar, comprobar Lessons_PL, Tareas y avisos. No hay una fecha de entrega PL1-PL4 verificada. No usar la fecha del ejercicio de gestión del tiempo como plazo de Green Campus.

Para cada requisito: abrir fila de matriz, localizar Jira y versión del archivo, reproducir el resultado cuando sea técnico, registrar revisión y explicar lo que falta. Guardar evidencias de decisiones y feedback reales. No fabricar burndown, reuniones, asistencia ni capturas históricas.

PL10 exige alcance/backlog, evolución por Sprints, producto y retrospectiva, con discusión de ventajas y dificultades ágiles en ciencia de datos. La rúbrica añade demo, claridad, material visual, participación equilibrada y respuestas a preguntas. Propuesta para diez minutos: dos de alcance/backlog, dos de evolución, tres de producto/demo, dos de retrospectiva/metodología y uno de conclusiones. Es una distribución orientativa, no instrucción oficial.

## Capítulo 13. Riesgos

Los principales son tratar ratios como totales, mezclar cursos y años, sobrecargar seis Features sin capacidad verificada, dejar todo el producto para el último momento, perder trazabilidad al trabajar en dos carpetas y confundir PR abierta con entrega aceptada. Mitigaciones: contrato de indicadores, recorte por valor, primera demostración pequeña, una copia principal y revisión por pares.

La integración GitHub-Jira no debe consumir otra sesión completa: [guía específica](07_documentacion/decisiones/INTEGRACION_JIRA_GITHUB.md). Mientras el propietario verifica la aplicación y sus permisos, usar enlaces manuales y claves Jira. No conceder acceso global ni activar cambios automáticos de estado.

## Capítulo 14. Decisiones pendientes

1. Aceptar el objetivo y la selección real de seis Features o proponer recorte explícito.
2. Acordar disponibilidad de cada persona y colaboración/asignación de las dieciocho subtareas.
3. Aceptar DoD, preguntas, PMV y primer incremento demostrable; validar alcance con la profesora.
4. Resolver correspondencia temporal y población del indicador de alumnado antes de calcularlo.
5. Verificar acceso viewer docente, sin conceder permisos desde este encargo sin aprobación expresa.
6. Revisar PR #1 y #2 y decidir fusiones; resolver Sprint 0 y categoría de estados con el administrador.
7. Gonzalo debe verificar la instalación y selección del repositorio para GitHub for Atlassian. No se crea una organización, transfiere el repositorio ni cambia su privacidad.

Fuentes oficiales consultadas: [Lessons_PL](https://poliformat.upv.es/portal/site/GRA_14018_2026/tool/f8154761-6a5e-4f5a-bb8c-3053bf3d7bbf), [guía docente](https://poliformat.upv.es/portal/site/GRA_14018_2026/tool/d5a9d880-6c0a-461a-9321-f894e1bc5160), [rúbrica](https://poliformat.upv.es/access/content/group/GRA_14018_2026/rubrica.pdf). Requieren acceso institucional cuando corresponda. Las referencias docentes se resumen, no se redistribuyen completas.
