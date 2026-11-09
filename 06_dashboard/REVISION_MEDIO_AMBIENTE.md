# Medio ambiente en el Sprint 1

El archivo `03_datos_procesados/integracion/dataset_anual_campus.csv` tiene 33 claves de campus y año, correspondientes a Vera, Gandia y Alcoi entre 2015 y 2025. Cada cero es un valor registrado. Las celdas vacías representan datos ausentes.

| Indicador | Valores disponibles | Años ausentes | Presentación |
| --- | ---: | --- | --- |
| Energía renovable generada por trabajador | 19 de 33 | Vera, ninguno. Gandia, 2015–2022. Alcoi, 2015–2020. | La gráfica empieza en 2023–2025, con nueve registros. El selector permite abrir el histórico completo. Las líneas conservan las interrupciones de la serie. |
| Emisiones indirectas por trabajador | 24 de 33 | 2015–2017 en los tres campus. | Tabla de años de referencia y tabla completa con las 33 filas. Hay 19 ceros registrados y cinco valores positivos. |
| Superficie construida por trabajador | 30 de 33 | 2020 en los tres campus. | Dato complementario en Fuentes para contextualizar el tamaño de los campus en el Sprint 2. |

El selector también conserva el consumo total por superficie construida, la electricidad de red por superficie construida y las emisiones directas por trabajador.

## Contraste de renovables

| Campus | 2023 | 2024 | 2025 |
| --- | ---: | ---: | ---: |
| Vera | 4,71 | 100,14 | 164,96 |
| Gandia | 133,29 | 142,87 | 499,48 |
| Alcoi | 92,62 | 93,48 | 76,80 |

Los nueve valores en kWh/trabajador coinciden con los CSV originales archivados en `01_datos_originales/energia/energia_renovable_por_trabajador/`. El [registro de descargas](../07_documentacion/fuentes/registro_descargas.csv) conserva las URL de cada año.

La UPV documenta la puesta en marcha de la instalación de Vera a mediados de 2024 y su primer ejercicio completo en 2025. En Gandia, la ampliación del aulario entró en funcionamiento en febrero de 2025. Para Alcoi, el informe atribuye la menor generación de 2025 a problemas técnicos en la planta del edificio Carbonell. Estos hechos se refieren a la generación. Las fuentes consultadas mantienen la unidad del indicador y no permiten aislar cuánto aporta el denominador de trabajadores a cada variación. La cobertura de los CSV sí cambia entre campus en los años anteriores a 2023. [Producción fotovoltaica de la UPV](https://www.upv.es/entidades/vcampus/produccion-de-energia-fotovoltaica/) · [Informe de revisión 2025, pp. 48–49](https://www.upv.es/entidades/amapuoc/download/21605/#page=48)

## Alcance de las emisiones indirectas

Desde 2019 la UPV declara cero para los suministros eléctricos licitados con garantía de origen renovable. Los ceros del indicador se refieren a la electricidad en ese alcance. El informe identifica la Casa del Alumno de Alcoi como excepción. Es un espacio alquilado con suministro incluido en el alquiler y sin esa garantía. Los CSV originales de 2024 y 2025 conservan para Alcoi **0,00319** y **0,004 t CO₂e/trabajador**, respectivamente. [Huella de carbono 2019](https://www.upv.es/entidades/amapuoc/hc2019/) · [Informe de revisión 2025, p. 95](https://www.upv.es/entidades/amapuoc/download/21605/#page=95)
