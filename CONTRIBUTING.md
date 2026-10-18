# Colaboracion

## Preparar una tarea

Usar `GPR/Proyecto-GPR` como copia principal. `GPR/Trabajo GPR` conserva los
originales, no una segunda versión sincronizada. Revisar primero estado y base.
Mientras PR #1 y #2 sigan abiertas, `main` aún no contiene sus archivos:
para continuar ese trabajo, usar su rama existente o una base que los incluya.
Los siguientes comandos son para cuando `main` contenga la base necesaria:

```powershell
git switch main
git pull --ff-only origin main
git switch -c SCRUM-XX-descripcion
```

Si hay cambios locales, hacer commit o guardarlos antes de cambiar de rama.
Si `pull --ff-only` falla, revisar la divergencia con el equipo y resolverla
en una rama. Conservar siempre los cambios propios y de los companieros.

## Publicar y revisar

PL4 planifica objetivo, selección y subtareas. No se exigen Story Points para
el primer Sprint; la estimación formal se introduce en PL7. No se reasignan
personas, cierran Sprints ni fusionan PR sin las autorizaciones acordadas.

Elegir primero una actividad real del Sprint en Jira y leer su descripcion.
Acordar sus criterios de aceptacion antes de implementar. Consultar
[SPRINT_1_ESTADO.md](SPRINT_1_ESTADO.md) y el
[mapa de trazabilidad](TRAZABILIDAD_JIRA_GITHUB.md) para localizar evidencias.

Seleccionar explicitamente los archivos, revisar el diff y comprobar que los
datos y documentos pertenecen a la tarea. Incluir el identificador de Jira
en el commit y en la pull request cuando corresponda.

```powershell
git status --short
git diff
python 04_codigo/auditoria/audit_datasets.py
python 04_codigo/pruebas/test_audit_periods.py
python 04_codigo/limpieza/prepare_energy_monthly_upv.py
python 04_codigo/pruebas/validate_repository.py
git add ruta/del/archivo
git diff --cached
git commit -m "SCRUM-XX Descripcion concreta"
git push -u origin HEAD
```

Abrir una pull request hacia `main` explicando el cambio y las comprobaciones.
Solicitar revision al equipo y resolver los conflictos conservando ambas
aportaciones cuando proceda. La fusion se realiza tras la revision.

El titulo de la PR tambien debe incluir la clave, por ejemplo:
`SCRUM-21 Preparacion del repositorio de trabajo`. Una rama se crea cuando
existe trabajo real. Una persona desarrolla y otra revisa; la tercera puede
continuar una tarea independiente. Limitar el trabajo simultaneo a una tarea
principal por persona cuando ayude al equipo; es una recomendacion, no una
regla configurada en Jira.

Actualizar Jira manualmente despues de validar la evidencia. La
[Definition of Done propuesta](DEFINITION_OF_DONE.md) requiere acuerdo del
equipo. No usar `#done`, `#transition` ni automatizaciones de estado sin una
aprobacion especifica. No reescribir commits anteriores para agregar claves.

La PR #1 ya publicada no tiene clave en su titulo ni commit; su correspondencia
con SCRUM-21 se documenta en el mapa. La documentacion de SCRUM-23 se propone
en otra rama sobre `chore/organizacion-sprint-1`, para revisar solo su diferencia.
Revisar esa propuesta y la PR #1 antes de integrar la estructura en `main`.

La convencion de nombres y la autenticacion de Codex no acreditan que la app
Jira-GitHub este conectada. Consultar
[comprobacion de integracion](07_documentacion/decisiones/INTEGRACION_JIRA_GITHUB.md).

## Datos y documentos

- Preservar los originales oficiales en `01_datos_originales/`.
- Registrar URL, periodo, fecha de descarga, licencia y hash de nuevas fuentes.
- Ampliar la referencia de hashes del manifest al incorporar nuevos originales.
- Usar rutas relativas a la raiz del repositorio.
- Mantener transformaciones en las carpetas de datos intermedios/procesados.
- Versionar resultados seleccionados que aporten evidencia para el Sprint.
- Mantener credenciales, historiales y entornos virtuales fuera de Git.
- Revisar la redistribucion de materiales docentes antes de incorporarlos.
- Los archivos >=100 MB quedan fuera de Git convencional; documentar su obtencion.

El manifest de importacion describe el estado inicial de los archivos locales.
Los archivos que cambien despues se identifican por su historial de Git; los
hashes de los CSV originales permanecen como referencia de integridad.

## Identidad local

Configurar nombre y correo de commits por repositorio. Elegir los datos propios
autorizados; no copiar la identidad de otro miembro del equipo.

## Licencias

Los datasets conservan la licencia indicada por UPV y su atribucion.
La licencia de datos no concede automaticamente derechos sobre el codigo ni
sobre materiales docentes. El equipo decidira la licencia de su codigo.
