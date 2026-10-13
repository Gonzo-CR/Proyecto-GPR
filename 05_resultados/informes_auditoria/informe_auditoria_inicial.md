# Informe de auditoria inicial

Fecha: 2026-10-13

CSV/XLS auditados: 112. Registros de descarga: 112. Archivos locales existentes inventariados: 12.

## Incidencias principales

- No se han detectado incidencias automaticas criticas tras corregir la deteccion de separador en CSV con coma decimal.
- Se ha detectado una incidencia de inventario local: el archivo manual llamado `(Anual 2020) Consumo mensual de energía UPVCSV.csv` contiene datos de 2021 y es identico al archivo de 2021. No se ha borrado; se ha registrado en el inventario de archivos existentes y se ha descargado el 2020 correcto desde UPVTransparent.

## Limitaciones

- Auditoria inicial: lectura, estructura, anos, nulos y duplicados exactos.
- Validacion sustantiva de unidades, rangos anómalos y cambios metodologicos queda pendiente.
- No unir automaticamente energia por anio natural con alumnado por curso academico.
- Las emisiones indirectas desde 2019 requieren interpretacion cautelosa por garantias de origen renovable.
