# Configuracion del repositorio

Fecha: 2026-10-13. Repositorio privado existente: `Gonzo-CR/Proyecto-GPR`.

Se clono la rama principal `main`, conservando su historial. Su estado inicial
era una arborescencia vacia tras los commits de eliminacion existentes.
Las incorporaciones se preparan en `chore/organizacion-sprint-1`, para revision
mediante pull request. No se modifican reglas, permisos ni configuracion de
proteccion del repositorio remoto.

Se revisaron 182 archivos en la carpeta original: 151 se incorporaron y 31
quedaron excluidos. El manifest detalla cada decision, tamanio y SHA256.
Los originales locales permanecen en su ubicacion.

## Criterios

- Datos oficiales: conservar los 112 CSV originales y metadatos con licencia.
- Duplicados: incorporar las copias organizadas y un unico informe de auditoria.
- Inventarios: conservar CSV; la vista XLSX local repite el inventario y contiene
  rutas personales. Se puede generar de nuevo a partir del CSV.
- Informes HTML: conservar fuentes Markdown y diccionarios TXT.
- Bootstrap y reparaciones puntuales: conservar localmente y excluir del flujo.
- Intermedios: regenerar mediante scripts y excluir de Git.
- Material docente fuera de Trabajo GPR: no importar; no se ha establecido su
  permiso de redistribucion. La propuesta propia del proyecto si se incorpora.
- Directorios futuros: mantener solo las ubicaciones del plan de trabajo con
  `.gitkeep` para los siguientes Sprints.
- Archivos grandes: ninguno de los archivos revisados supera 100 MB; no se
  configura Git LFS ni almacenamiento adicional.

## Validacion pendiente del contenido

La auditoria automatica confirma legibilidad y estructura. La verificacion
de unidades, cambios de metodologia y equivalencia temporal sigue pendiente.
No se implementa el dashboard en esta incorporacion.

Los metadatos oficiales y el registro inicial permanecen como instantaneas
de la consulta original. Las rutas personales se convierten a relativas en
las copias de documentacion, manteniendo URLs y nombres de origen.
