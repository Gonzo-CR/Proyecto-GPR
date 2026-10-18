# Integracion Jira-GitHub: comprobacion y autorizaciones

Fecha de auditoria: 2026-10-14. Lectura real mediante Atlassian Rovo MCP del sitio https://gestion-de-proyecto-upv.atlassian.net, proyecto Team GPR (SCRUM), tablero 1. Los estados son una instantanea y no se han modificado.

## Estado comprobado

Recomprobación 18/10/2026: privacidad y permisos GitHub sin cambios. SCRUM-23
sigue devolviendo development vacío y sin relaciones a PR/repositorio en el
grafo. No confirma integración automática ni demuestra que la app esté ausente.
Los enlaces manuales añadidos a descripciones no se usan como prueba de sincronización.

- Codex puede leer Team GPR mediante el servidor oficial `https://mcp.atlassian.com/v2/mcp`, autenticado como Jorge Muedra Vela.
- GitHub CLI esta autenticado como `jmuevel-netizen`, con pull/push pero sin admin/maintain del repositorio.
- `Gonzo-CR` es una cuenta personal (owner.type=User); el repositorio sigue privado.
- SCRUM-13 y SCRUM-21 no tienen Web links registrados. El campo development inicial de las actividades consultadas no aporta actividad vinculada.
- La consulta de webhooks de GitHub devuelve 404 y reclama admin:repo_hook; el rol actual tampoco es admin. Esto no demuestra que no haya integracion.
- La interfaz administrativa de Jira abierta para lectura requiere iniciar sesion. No se ha inspeccionado su listado de apps instaladas.

**GitHub for Atlassian no esta confirmado ni se ha instalado/configurado en esta ejecucion.** La autenticacion de Codex con Jira es una conexion distinta de la integracion Jira-GitHub.

## Ruta oficial y acceso minimo

La [app oficial](https://marketplace.atlassian.com/apps/1219592/github-for-atlassian?hosting=cloud&tab=overview) esta publicada por Atlassian y figura como gratuita. La [guia actual](https://support.atlassian.com/jira-cloud-administration/docs/integrate-with-github/) describe el flujo para organizaciones de GitHub, con administrador de sitio Jira y propietario de la organizacion. Permite seleccionar Only select repositories.

Este repositorio pertenece a una cuenta personal. La guia consultada no establece el flujo para esa configuracion: Gonzalo debe comprobar si la app ofrece seleccionar su cuenta personal. Si solo admite organizaciones, detener ese paso y consultar a Atlassian; no transferir el repositorio ni crear otra organizacion o repositorio para sortearlo.

## Quien debe hacer cada paso

1. Jorge o el administrador confirmado del sitio: entrar en Apps > Manage apps y comprobar si GitHub for Atlassian ya existe y esta conectado. Jorge pertenece a jira-admins y org-admins y la API permite editar el proyecto; confirmar tambien la facultad efectiva de instalar apps en la interfaz.
2. Si no existe: revisar la ficha oficial y preparar la instalacion. Solicitar confirmacion justo antes de conceder acceso a codigo privado; no aceptar cobros ni herramientas alternativas.
3. Gonzalo, propietario Gonzo-CR: completar la autorizacion de GitHub desde su propia sesion. Seleccionar unicamente Proyecto-GPR cuando esa opcion este disponible. Jorge no puede sustituir su consentimiento con el permiso push.
4. Administrador de Jira: confirmar el sitio gestion-de-proyecto-upv.atlassian.net y el repositorio correcto en la pagina de configuracion. Conservar el repositorio privado y las automatizaciones de estado desactivadas.
5. Equipo: verificar una rama/commit/PR con clave real en el panel Desarrollo. Comprobar tambien el repositorio origen; un enlace manual no equivale a sincronizacion de desarrollo.

No se envian mensajes a Gonzalo ni a otros administradores: estos son pasos preparados para que el equipo los ejecute.

## Prueba con trabajo real

La documentacion solicitada se prepara en `SCRUM-23-trazabilidad-jira-github`, porque SCRUM-23 existe y trata de configuracion de Jira y Definition of Done. El commit y la nueva PR llevan SCRUM-23. La PR #1 se relaciona documentalmente con SCRUM-21 sin modificar su historial.

La presencia de la rama/commit/PR en GitHub se verificara tras publicarlos. La visibilidad en Jira debe verificarse aparte; mientras no haya evidencia se considera pendiente, no superada.

### Resultado de la prueba realizada

Se verifico la [PR #2](https://github.com/Gonzo-CR/Proyecto-GPR/pull/2), abierta
con el titulo `SCRUM-23 Auditoria de Jira y trazabilidad con GitHub`, y el commit
`90389e6`. Rama, commit y titulo incluyen la clave real y el cambio consta de
ocho documentos solicitados. No se creo una actividad o commit vacio.

Tras publicar, SCRUM-23 conserva estado En curso y el campo development devuelve
`{}`. El contexto de Teamwork Graph de SCRUM-23 filtrado a repositorios y pull
requests devuelve cero relaciones y sin mas paginas. La PR no aparece en las
lecturas consultadas de Jira. Esto no descarta un retraso de sincronizacion
ni prueba por si solo que la app este ausente.

Revisar en Apps > Manage apps si la app oficial esta instalada, comprobar el
repositorio autorizado y pedir a Gonzalo la aprobacion si falta. Despues repetir
la lectura del panel Desarrollo. No agregar otro conector hasta revisar el
existente. Las pruebas de la PR publicadas en GitHub Actions fueron correctas;
la prueba de sincronizacion Jira-GitHub sigue pendiente.

## Convencion

- Rama: `SCRUM-13-auditoria-datasets`.
- Commit: `SCRUM-13 Anadir informe de auditoria de datos`.
- PR: `SCRUM-13 Auditoria inicial de datasets oficiales`.
- Para esta incorporacion: `SCRUM-23 Documentar auditoria y trazabilidad Jira-GitHub`.

No usar instrucciones Smart Commit como #done o #transition. No fabricar commits vacios ni reescribir los anteriores. Esta convención vincula actividad, pero no establece por si sola una integracion.
