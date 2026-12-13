# Propuesta de revisión y cierre en Jira

Consulta de Jira realizada el 13/12/2026. **No se ha cambiado ningún estado** ni
creado tareas duplicadas. Las recomendaciones dependen de aceptación por el
equipo; los tests no sustituyen esa aceptación ni prueban el despliegue público.

| Actividad | Responsable y estado consultados | Evidencia preparada | Criterio pendiente de aceptación |
| --- | --- | --- | --- |
| [SCRUM-78](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-78) | Gonzalo · Tareas por hacer | Siete rutas nativas, marcadores antiguos, filtros, historial y recarga; AppTest y Chrome | Revisar capturas y aceptar navegación; comprobar la misma navegación tras publicar |
| [SCRUM-79](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-79) | Gonzalo · Tareas por hacer | KPI, lector académico, kWh/matrícula, base 100 y variaciones; auditoría de fórmulas | Validar interpretación y aceptar integración del PR |
| [SCRUM-80](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-80) | Jorge · Tareas por hacer | Campus absoluto/superficie, total/red, renovables y cobertura; alertas conservadas | Revisar gráficos y aceptar la presentación final |
| [SCRUM-95](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-95) | Hemma · Tareas por hacer | Suite completa, pruebas de navegador en cuatro tamaños, capturas y checks de PR | Revisar evidencia, repetir prueba de aceptación en URL pública tras despliegue autorizado |
| [SCRUM-97](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-97) | Hemma · Tareas por hacer | Auditoría numérica, diccionario, README, metodología, guías y evidencia | Confirmar coherencia documental y registrar revisión/commit realmente desplegado |
| [SCRUM-58](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-58) | Hemma · Tareas por hacer | Tabla y análisis ya integrados en base; web y pruebas de cocientes, índices y cambios | Aceptación sustantiva del análisis por responsable |
| [SCRUM-59](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-59) | Hemma · Tareas por hacer | Tabla de 18 filas y revisión de 3; web y pruebas de alcance/alertas | Aceptar interpretación conservando anomalías abiertas |

SCRUM-65, SCRUM-70, SCRUM-74 y SCRUM-81 constaban como **Finalizada**. Se reutilizan
sus tablas, scripts y documentación; esta integración no reabre ni cambia su
trabajo. SCRUM-60 consta **Finalizada** por exclusión del alcance: se respeta.

Tras revisar el PR se pueden proponer para aceptación técnica SCRUM-78/79/80 y
los análisis SCRUM-58/59. El equipo decide si sus definiciones de terminado
requieren también despliegue. SCRUM-95/97 deben conservar explícita la comprobación
pública pendiente. No se declaran cerradas automáticamente.

Las evidencias concretas están en `AUDITORIA_RESULTADOS_WEB.md`,
`PRUEBAS_DASHBOARD_FINAL.md`, los dos JSON de resultados y `CAPTURAS/`.
