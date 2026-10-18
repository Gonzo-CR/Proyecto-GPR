# Informe de auditoria Jira, GitHub y Codex

Revisión integral del 18/10/2026. Fuentes: Jira oficial con paginación, GitHub privado, Lessons_PL completo, Tareas, Anuncios, Recursos, rúbrica y guía docente firmada 2026/27. Documento preparado con ayuda de IA; requiere revisión del equipo. No certifica aceptación académica.

## 1. Accesos

PoliformaT disponible después de que el usuario iniciara sesión personalmente. Jira MCP oficial autorizado como Jorge; GitHub CLI como jmuevel-netizen. Repositorio privado con permisos pull/push/triage, sin admin/maintain. Roles completos del proyecto y viewer docente pendientes de verificar. No se almacenan credenciales ni se cambia acceso.

## 2. Requisitos docentes

PL1: equipo hasta cuatro y fundamentos ágiles. PL2: proyecto con datos UPV, Jira team-managed/Scrum, backlog y viewer docente. PL3: proyecto definido, PMV, Epics y prioridad. PL4: objetivo, selección/refinamiento y subtareas; tres sesiones incluyendo PL4. Story Points se introducen en PL7, no se exigen en Sprint 1. [Revisión detallada](../practicas/REVISION_PL1_PL4.md).

La guía asigna el papel de Product Owner al profesorado y el proyecto tiene peso del 40%, con condición de asistencia. Se han consultado estas condiciones, sin prometer nota ni interpretar este informe como dictamen normativo. La presentación metodológica y demo forman parte de la evidencia esperada.

## 3. Estado inicial

106 actividades: siete Epics, 24 Features y 75 subtareas. 23 Features son del proyecto; SCRUM-3 y SCRUM-4 son artefactos de prueba. Sprint 1 activo con seis Features y dieciocho subtareas, objetivo inicialmente vacío. Solo los seis padres tienen responsable. Sprint 0 también activo, con fin pasado.

GitHub: PR #1 a main y PR #2 sobre la rama de PR #1, ambas abiertas. Copia local limpia antes del trabajo y referencias remotas actualizadas. Main no contiene la importación pendiente.

## 4. Problemas detectados

Desajuste entre la selección indicada de tres Features y las seis reales; capacidad no confirmada; objetivo vacío; dieciocho subtareas sin asignar; criterios de aceptación insuficientes. DoD y alcance no aceptados. Tareas por hacer pertenece internamente a categoría En curso, lo que distorsiona contadores.

Correcciones al informe anterior: sí existe un enlace formal Blocks de SCRUM-5 a SCRUM-6; son dos extremos del mismo enlace, no dos dependencias. La ausencia de Story Points no incumple PL4. El plan inicial de siete sesiones no son siete Sprints.

La auditoría buscaba años en todo el CSV y confundía códigos RUCT con periodos. Renovables tiene cobertura irregular de campus aunque no existan nulos; cero nulos no equivale a datos completos.

## 5. Acciones realizadas

Lectura docente completa; guía de catorce capítulos y resumen práctico; revisión PL1-PL4; borradores de preguntas, PMV, variables, fórmulas y vistas; actualización del plan y hoja de ruta docente; matriz de 120 filas y 16 columnas en Excel/CSV/Markdown.

Corrección de extracción de PERIODO/CURSO y cuatro pruebas de regresión. Repetida auditoría: 112 CSV legibles; hashes de 112 originales intactos y preparación mensual de 132 filas reproducida. No se realiza limpieza integral ni desarrollo de prácticas futuras.

Objetivo del Sprint guardado y releído, sin cambiar nombre, estado, fechas ni selección. Descripciones de las dieciocho subtareas ampliadas con entregable, enlace a evidencia/PR y criterios/dependencias propuestos, conservando el texto original. Relectura completa posterior: 24 actividades, mismos estados y responsables. Las dieciocho subtareas siguen sin asignar.

## 6. Bloqueos y límites

Sin permisos GitHub admin ni consentimiento del propietario para conceder acceso a la app. La instalación/configuración Jira-GitHub no está confirmada. No se cambia la privacidad ni se instala una segunda integración.

Faltan decisiones del equipo sobre colaboración, DoD, PMV, disponibilidad y temporalidad del alumnado; falta validación docente del alcance y comprobación de viewer. No se ha verificado una fecha oficial de entrega del proyecto. Ninguna contraseña, código o token se solicita en el chat.

## 7. Estado final de Jira

Sprint 1 continúa activo: SCRUM-12/16/20/24/25/26 y dieciocho subtareas. Objetivo ya configurado. Ninguna tarea marcada automáticamente como finalizada, sin reasignaciones, prioridades cambiadas ni Sprints cerrados. [Estado y aceptación](../../SPRINT_1_ESTADO.md).

## 8. Estado final de GitHub

Trabajo en la rama existente SCRUM-23-trazabilidad-jira-github, PR #2, dependiente de PR #1. No se fusiona ni modifica main. Una única copia de trabajo principal: GPR/Proyecto-GPR. Los originales de GPR/Trabajo GPR se conservan sin mover o borrar.

La comprobación de publicación y CI del último commit se recoge en la verificación de cierre. No usar una ejecución anterior como evidencia del nuevo head.

## 9. Relaciones e integración

SCRUM-23 devuelve development vacío y el grafo no muestra relaciones a PR/repositorio en la consulta del 18/10. No demuestra ausencia de app, pero no acredita sincronización. [Guía por persona y permisos mínimos](INTEGRACION_JIRA_GITHUB.md). Claves Jira y enlaces manuales permiten continuar; no equivalen a integración automática.

## 10. Secuencia PL1-PL4

Formar equipo, elegir proyecto/datos y crear Jira, definir PMV/backlog, planificar el primer incremento. Evidencia localizada hoy no prueba cuándo se realizó cada acción ni asistencia pasada. No se inventan reuniones o decisiones retrospectivas.

## 11. Prioridad inmediata

Revisar objetivo y carga de seis Features; acordar colaboración y DoD; aceptar preguntas, PMV y especificación; verificar unidades/denominadores; revisar PRs y preparar primer resultado demostrable. La configuración de herramientas no debe desplazar el trabajo de datos.

## 12. Trabajo por integrante

Jorge: revisar fuentes y preguntas/PMV de 12/24 y explicar cobertura. Gonzalo: revisar 16/26, conversiones, primer dato preparado y permisos de su repositorio. Hemma: revisar 20/25, prioridad, capacidad, DoD y calidad. Son propuestas de ejecución coherentes con sus Features, no asignaciones nuevas de subtareas. Los tres revisan y validan alcance con docente.

## 13. Prácticas futuras

PL5 desarrollo Sprint 1; PL6 review, feedback y backlog revisado; PL7 planificación/estimación Sprint 2; PL8 desarrollo; PL9 retrospectiva de todo el proyecto; PL10 presentación de diez minutos. [Hoja de ruta con Jira, datos, resultados y validación](../sprints/PROPUESTA_SIGUIENTES_SPRINTS.md). No se crean Sprints futuros.

## 14. Qué mostrar

Abrir objetivo y selección en Jira; abrir una tarea y su evidencia; demostrar regeneración de datos prioritarios, fuentes y unidades; explicar borrador PMV y limitaciones. Para PL10 añadir producto/demo real, evolución de decisiones, retrospectiva y ventajas/dificultades ágiles con participación equilibrada. No presentar una carpeta o guía como dashboard terminado.

## 15. Valoración de calidad

La base estructural es reproducible y trazable; el fallo de periodos queda corregido y probado. La aceptación metodológica y un producto de usuario siguen pendientes. Hay suficiente evidencia para revisar PL1-PL4, no para garantizar que todas las prácticas estén aceptadas ni una calificación. La calidad final depende de revisión del equipo, coherencia con docente y un incremento demostrado.

## Verificación de cierre

Commit técnico publicado: 594061c92e1f7316e4e3a55754c20525b3e9f5e1, en [PR #2](https://github.com/Gonzo-CR/Proyecto-GPR/pull/2). [CI del commit técnico](https://github.com/Gonzo-CR/Proyecto-GPR/actions/runs/39125438067): SUCCESS. Se debe comprobar también el head más reciente cuando cambie documentación.

Dieciocho descripciones actualizadas y releídas; objetivo guardado; 24 actividades del Sprint conservadas, 21 en Tareas por hacer, dos En curso y una En revisión. Ninguna reasignación, prioridad alterada, cierre ni cambio automático de estado. La búsqueda sprint=1 devuelve solo seis padres; para verificar subtareas se consultaron sus claves y el campo Sprint completo.

Comprobaciones locales: cuatro pruebas de periodos; 112 originales intactos, 112 auditorías y 132 filas mensuales; todos los enlaces Markdown locales resuelven; matriz de 120 filas/16 columnas y 106 claves Jira; guía de catorce capítulos e informe de quince apartados; Excel exportado y revisado visualmente, con tabla/filtro y paneles congelados, sin celdas de error. La matriz es una instantánea de consulta, no sincronización en vivo.
