# Datos originales y atribucion

Contiene informacion de los datasets oficiales de la Universitat Politecnica
de Valencia publicados en [UPVTransparent](https://upvtransparent.upv.es/).
Los metadatos de las 11 familias incorporadas declaran
[Open Data Commons Attribution License (ODC-By)](https://opendatacommons.org/licenses/by/1-0/).

Los CSV se conservan sin cambios de contenido, codificacion ni separadores.
Los nombres de archivo se normalizaron durante la preparacion local.
Las tablas de alumnado contienen recuentos por titulo y centro, no fichas
individuales de estudiantes.

La atribucion por familia, URL oficial, nombres originales, periodos, fechas
y licencia se conserva en:

- `../07_documentacion/fuentes/catalogo_fuentes.md`
- `../07_documentacion/fuentes/metadata/`
- `../07_documentacion/fuentes/registro_descargas.csv`
- `../07_documentacion/inventario_datasets/inventario_datasets.csv`
- `../07_documentacion/inventario_datasets/inventario_importacion_github.csv`

Las descargas adicionales realizadas por el script quedan registradas en
`../07_documentacion/fuentes/registro_descargas_adicionales.jsonl`.
El registro CSV inicial es una evidencia historica; no se sobrescribe.

La copia manual etiquetada como 2020 contenia 2021. Esta carpeta incluye
el 2020 correcto obtenido del portal y un solo archivo por periodo.

Las emisiones indirectas, energia renovable y superficie por trabajador son
indicadores normalizados; no equivalen automaticamente a totales absolutos.
Consultar los diccionarios antes de interpretar las unidades.
