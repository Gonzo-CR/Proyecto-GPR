# Colaboracion

## Preparar una tarea

Actualizar la copia limpia de `main` antes de crear una rama:

```powershell
git switch main
git pull --ff-only origin main
git switch -c feature/SCRUM-XX-descripcion
```

Si hay cambios locales, hacer commit o guardarlos antes de cambiar de rama.
Si `pull --ff-only` falla, revisar la divergencia con el equipo y resolverla
en una rama. Conservar siempre los cambios propios y de los companieros.

## Publicar y revisar

Seleccionar explicitamente los archivos, revisar el diff y comprobar que los
datos y documentos pertenecen a la tarea. Incluir el identificador de Jira
en el commit y en la pull request cuando corresponda.

```powershell
git status --short
git diff
python 04_codigo/auditoria/audit_datasets.py
python 04_codigo/limpieza/prepare_energy_monthly_upv.py
python 04_codigo/pruebas/validate_repository.py
git add ruta/del/archivo
git diff --cached
git commit -m "SCRUM-XX: descripcion concreta"
git push -u origin HEAD
```

Abrir una pull request hacia `main` explicando el cambio y las comprobaciones.
Solicitar revision al equipo y resolver los conflictos conservando ambas
aportaciones cuando proceda. La fusion se realiza tras la revision.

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
