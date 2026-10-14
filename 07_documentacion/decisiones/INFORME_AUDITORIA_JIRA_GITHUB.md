# Informe de auditoria Jira, GitHub y Codex

Fecha de auditoria: 2026-10-14. Lectura real mediante Atlassian Rovo MCP del sitio https://gestion-de-proyecto-upv.atlassian.net, proyecto Team GPR (SCRUM), tablero 1. Los estados son una instantanea y no se han modificado.

## 1. Conexion con Jira

Servidor oficial registrado y OAuth completado para el sitio correcto. Cuenta: Jorge Muedra Vela, jmuevel@etsinf.upv.es. Lectura real de 106 actividades con paginacion completa. El perfil pertenece a jira-admins y org-admins; listado de proyecto con action=edit y tablero canEdit=true. No se ha auditado exhaustivamente la matriz de permisos de todos los miembros ni se han cambiado permisos. La primera autorizacion apuntaba a otro sitio y se sustituyo por la correcta.

## 2. Auditoria de Jira

7 Epics, 24 Features y 75 Subtasks; 106 actividades. De ellas, 23 Features pertenecen a las siete epicas del proyecto y 74 subtareas a su jerarquia. SCRUM-3 y SCRUM-4 son actividades antiguas sin descripcion ni padre asociado: confirmar su finalidad. No se han borrado.

| Epica | Titulo | Features | Subtareas | Actividades principales |
| --- | --- | --- | --- | --- |
| [SCRUM-5](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-5) | EPIC1 - Definición y gestión del proyecto | 3 | 9 | [SCRUM-12](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-12), [SCRUM-16](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-16), [SCRUM-20](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-20) |
| [SCRUM-6](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-6) | EPIC2 - Adquisición y calidad de datos | 3 | 9 | [SCRUM-24](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-24), [SCRUM-25](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-25), [SCRUM-26](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-26) |
| [SCRUM-7](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-7) | EPIC3 - Integración de datos | 3 | 8 | [SCRUM-36](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-36), [SCRUM-37](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-37), [SCRUM-38](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-38) |
| [SCRUM-8](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-8) | EPIC4 - Indicadores y análisis exploratorio | 4 | 14 | [SCRUM-47](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-47), [SCRUM-48](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-48), [SCRUM-49](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-49), [SCRUM-50](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-50) |
| [SCRUM-9](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-9) | EPIC5 - Análisis estadístico | 3 | 10 | [SCRUM-65](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-65), [SCRUM-70](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-70), [SCRUM-74](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-74) |
| [SCRUM-10](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-10) | EPIC6 - Dashboard Streamlit | 4 | 13 | [SCRUM-78](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-78), [SCRUM-79](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-79), [SCRUM-80](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-80), [SCRUM-81](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-81) |
| [SCRUM-11](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-11) | EPIC7 - Pruebas, documentación y entrega | 3 | 11 | [SCRUM-95](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-95), [SCRUM-97](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-97), [SCRUM-98](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-98) |

Aspectos correctos: siete fases coherentes, jerarquia del trabajo del proyecto, tres responsables del Sprint 1 y MoSCoW en las Features. Se distinguen fuentes, limpieza, integracion, analisis, dashboard y validacion.

MoSCoW de las 23 Features: {'Must Have': 20, 'Should Have': 2, 'Could Have': 1}. No se detectan titulos duplicados exactos al normalizar espacios y mayusculas. SCRUM-13 y SCRUM-25 presentan solapamiento conceptual: reservar la primera para disponibilidad/viabilidad y la segunda para calidad detallada de datos.

Problemas comprobados: Sprint 0 sigue activo con fin pasado; Sprint 1 sin goal; Tareas por hacer mapea a categoria indeterminate/En curso; 100 actividades sin asignar, incluidas las 18 subtareas del Sprint 1; cuatro actividades sin descripcion (SCRUM-3, 4, 95 y 99); falta DoD verificable en SCRUM-23 y repositorio.

La comprobacion explicita de issuelinks y customfield_10016 cubre 106 actividades. Dependencias formales encontradas: 0. Registros con valor de estimacion devuelto: 0. El campo Story point estimate esta configurado en el tablero, pero no poblado en la consulta. No es posible valorar capacidad ni sobredimensionamiento sin estimar.

Las descripciones de subtareas suelen enunciar una accion, sin checklist de aceptacion medible. La consulta de SCRUM-22/23 no devuelve comentarios, adjuntos ni una DoD definida. Pueden existir materiales docentes o documentos fuera del repositorio no aportados; no se asume su contenido.

Tres estudiantes confirmados entre los siete usuarios asignables; tambien figuran JUAN CARLOS MURIA y tres agentes Jira. Ser asignable no demuestra un rol administrativo. Gonzalo es lider del proyecto y administrador del tablero; no se han determinado todos los permisos de Hemma ni del resto.

## 3. Sprint 1

Nombre SCRUM Sprint 1, ID 1, activo. Fechas Madrid: 2026-10-13T11:56:04+02:00 a 2026-11-03T10:56:14+01:00. El endpoint de Sprint devuelve seis Features (12,16,20,24,25,26); sus campos Sprint identifican 18 subtareas asociadas: SCRUM-12 a SCRUM-35, 24 actividades en total. Ninguna finalizada. SCRUM-13 En revision; SCRUM-22/23 En curso; restantes Tareas por hacer. Jorge: 12/24, Gonzalo: 16/26, Hemma: 20/25. Las 18 subtareas no estan asignadas.

El objetivo y las propuestas de aceptacion se incluyen en SPRINT_1_ESTADO.md. El alcance incluye adquisicion, auditoria y limpieza, mas que las capturas originales. Falta aprobar el objetivo ajustado, validar unidades, estimar capacidad y revisar/fusionar las evidencias.

## 4. Repositorio GitHub

Repositorio privado existente, cuenta autenticada jmuevel-netizen. Permisos pull/push, sin admin. main conserva el estado anterior vacio; la estructura y 112 CSV oficiales estan en el commit 2f250cb y la [PR #1](https://github.com/Gonzo-CR/Proyecto-GPR/pull/1), aun abierta. Sus validaciones de GitHub Actions fueron correctas. README, CONTRIBUTING, .gitignore, requirements, metadatos, inventarios, scripts y hashes facilitan la reproduccion.

Las carpetas de integracion y dashboard contienen ubicaciones previstas, sin implementacion funcional. requirements.txt incluye pandas/openpyxl; Streamlit se incorporara cuando exista la app. No hay dataset maestro ni KPIs procesados. La limpieza disponible cubre energia mensual UPV, no todas las familias.

## 5. Integracion Jira-GitHub

No verificada. No se instalan apps duplicadas ni se conceden permisos. La comprobacion de webhooks falla por permisos/scope y la interfaz de apps requiere login. La guia oficial describe organizaciones, pero Gonzo-CR es User: confirmar compatibilidad de cuenta personal con el propietario. Los pasos concretos y el acceso minimo estan en INTEGRACION_JIRA_GITHUB.md.

## 6. Mapa de trazabilidad

TRAZABILIDAD_JIRA_GITHUB.md contiene las 106 actividades y una tabla especifica de las 24 actividades del Sprint. Usa enlaces reales al commit publicado, distingue entregables completos/borradores/pendientes y no atribuye finalizacion por mera presencia de archivos. No se han anadido enlaces en Jira.

## 7. Documentos preparados

En la raiz: CONTRIBUTING.md y README.md actualizados; TRAZABILIDAD_JIRA_GITHUB.md, SPRINT_1_ESTADO.md y DEFINITION_OF_DONE.md nuevos. En 07_documentacion/sprints/: PROPUESTA_SIGUIENTES_SPRINTS.md. En 07_documentacion/decisiones/: INTEGRACION_JIRA_GITHUB.md e INFORME_AUDITORIA_JIRA_GITHUB.md. Son propuestas en rama independiente, para revision.

## 8. Flujo de trabajo

Elegir una tarea Jira, acordar criterios, crear rama con clave, desarrollar y comprobar, commit con clave, push y PR con clave, revision por otro miembro, fusion tras aprobacion y actualizacion manual de Jira segun evidencia. No hay transiciones automaticas ni pushes forzados. Mientras PR #1 no este fusionada, la propuesta documental se revisa sobre su rama para no duplicar la importacion de datos.

## 9. Proximos pasos por persona

- Jorge: validar unidades y cobertura de SCRUM-13, confirmar criterios temporales con Gonzalo y revisar preguntas/alcance. Confirmar en la interfaz su permiso efectivo de instalar la app Jira.
- Gonzalo: validar columnas/formulas de SCRUM-17/18, preparar matriz de visualizaciones SCRUM-19, revisar PR #1 y autorizar la app oficial en su propia cuenta si admite la configuracion actual.
- Hemma: liderar la estimacion y priorizacion, consensuar DoD/goal, confirmar finalidad y cierre del Sprint 0, y proponer asignaciones de subtareas. Ninguna de esas modificaciones se ha ejecutado.
- Equipo: aportar instrucciones PL4, calendario y capacidad; revisar propuestas antes de aprobarlas. No se crean Sprints siguientes ni fechas ficticias.

## 10. Resumen ejecutivo: cinco decisiones por prioridad

1. Resolver la autorizacion de la integracion oficial y la compatibilidad con cuenta personal; push no concede facultad de instalar apps.
2. Regularizar Sprint 0 activo y categoria To Do para que los indicadores de avance reflejen el estado real.
3. Acordar Sprint Goal, DoD, responsables de subtareas y Story Points; el Sprint 1 aun no tiene cierres acreditados.
4. Confirmar unidades y denominadores: energia/superficie oficial en MWh/m2 e indirectas en tCO2e/trabajador. El ejemplo CO2e/estudiante de SCRUM-18 requiere otra base o totales compatibles; no convertir entre denominadores por intuicion.
5. Revisar y fusionar PR #1, luego aprobar la documentacion y trabajar con claves Jira en actividad nueva.

## Realizado, propuesto y bloqueado

Realizado: configuracion OAuth oficial, lectura real de Jira/GitHub, auditoria, revision de entregables y preparacion documental. Propuesto: goal, DoD, dependencias, asignaciones y siguientes incrementos. Bloqueado: instalar/autorizar GitHub for Atlassian y confirmar su desarrollo sincronizado, hasta comprobar interfaz/compatibilidad y consentimiento del propietario. No se alteraron tareas, estados, prioridades, fechas, responsables ni permisos.

## Fuentes oficiales de configuracion

- [Atlassian Rovo MCP](https://developer.atlassian.com/cloud/rovo-mcp/guides/getting-started/).
- [Codex MCP](https://learn.chatgpt.com/docs/extend/mcp?surface=cli).
- [GitHub Cloud a Jira](https://support.atlassian.com/jira-cloud-administration/docs/integrate-with-github/).
- [GitHub for Atlassian, ficha y modelo gratuito](https://marketplace.atlassian.com/apps/1219592/github-for-atlassian?hosting=cloud&tab=overview).

Las fuentes de tareas son las lecturas reales del proyecto, no los ejemplos del prompt. Los snapshots tecnicos completos se conservan localmente en work/ y no se publican: contienen accountIds y metadatos innecesarios para la documentacion del equipo.

## Comprobacion de la publicacion y la prueba

La [PR #2](https://github.com/Gonzo-CR/Proyecto-GPR/pull/2) esta abierta sobre la
rama de la PR #1 y contiene ocho archivos documentales. El commit `90389e6`
incluye SCRUM-23, igual que la rama y el titulo. Sus controles de GitHub Actions
pasaron. No se modifico main ni se fusiono ninguna PR.

La lectura posterior de SCRUM-23 devuelve development=`{}` y cero relaciones
de repositorio/PR en Teamwork Graph. La sincronizacion no esta confirmada;
comprobar instalacion, seleccion de repositorio, autorizacion del propietario
y posible demora antes de repetir. El estado y fecha de actualizacion de la
actividad permanecen como antes. No se han guardado el goal, la DoD ni enlaces
manuales en Jira.
