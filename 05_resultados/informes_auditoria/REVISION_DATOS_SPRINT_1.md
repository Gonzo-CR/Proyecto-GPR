# Revisión de datos del Sprint 1

Fecha: 18/10/2026. Evidencia para SCRUM-13, no aceptación automática. Se han repetido auditoría y preparación mensual; 112 originales conservan hashes y 132 filas mensuales se reproducen. Cuatro pruebas de regresión de periodos superadas.

| Familia/ruta | Archivos | Filas | Periodos de observación | Nulos detectados | Duplicados exactos |
| --- | --- | --- | --- | --- | --- |
| 01_datos_originales/emisiones/emisiones_directas_complementarias | 11 | 33 | 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | 0 | 0 |
| 01_datos_originales/emisiones/emisiones_indirectas | 8 | 24 | 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | 0 | 0 |
| 01_datos_originales/energia/consumo_anual_campus | 11 | 33 | 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | 0 | 0 |
| 01_datos_originales/energia/consumo_anual_upv | 11 | 11 | 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | 0 | 0 |
| 01_datos_originales/energia/consumo_mensual_campus | 11 | 396 | 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | 0 | 0 |
| 01_datos_originales/energia/consumo_mensual_upv | 11 | 132 | 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | 0 | 0 |
| 01_datos_originales/energia/consumo_total_por_superficie | 7 | 21 | 2019, 2020, 2021, 2022, 2023, 2024, 2025 | 0 | 0 |
| 01_datos_originales/energia/energia_red_por_superficie | 11 | 33 | 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | 0 | 0 |
| 01_datos_originales/energia/energia_renovable_por_trabajador | 11 | 19 | 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | 0 | 0 |
| 01_datos_originales/universidad/alumnos_matriculados | 10 | 1173 | 2015-16, 2016-17, 2017-18, 2018-19, 2019-20, 2020-21, 2021-22, 2022-23, 2023-24, 2024-25 | 0 | 0 |
| 01_datos_originales/universidad/superficie_por_trabajador | 10 | 30 | 2015, 2016, 2017, 2018, 2019, 2021, 2022, 2023, 2024, 2025 | 0 | 0 |

## Variables, unidades y formato

La [especificación de indicadores](../../07_documentacion/diccionario_variables/diccionario_indicadores.md) vincula columnas, unidades, fórmulas y vistas con los diccionarios oficiales. Los once recursos usan CSV con cabecera y separador punto y coma, detectado en la cabecera; los valores numéricos suelen incluir coma decimal. Las codificaciones detectadas constan por archivo en el informe CSV. No asumir que Excel los interpretará sin importar explícitamente.

La auditoría anterior buscaba años en el texto completo y confundía códigos RUCT con años. Ahora toma únicamente PERIODO/CURSO y conserva intervalos académicos como 2024-25. Los archivos originales no cambian. El campo MES del anual no acredita frecuencia mensual: existe una observación anual UPV y tres por campus cada año. No concatenar con los doce meses.

## Límites que permanecen

Cero nulos y cero duplicados exactos no prueban cobertura completa ni unicidad de claves. Renovables tiene 19 filas en once años; faltan combinaciones campus/año y no deben rellenarse con cero. Superficie por trabajador no incluye 2020. Emisiones indirectas empieza en 2018 y energía total/superficie en 2019. No hay diez años comunes de todos los indicadores.

La copia manual etiquetada 2020 contenía 2021 y se conserva sin borrar en la carpeta original. Se usa el recurso 2020 oficial identificado en el manifiesto. Los hashes verifican integridad frente a la copia registrada, no exactitud científica ni actualización del portal.

Los valores por trabajador no reconstruyen totales sin denominadores compatibles. Alumnado por curso/título no equivale automáticamente a personas únicas ni a actividad por año natural. Falta revisar rangos, cambios metodológicos y reconciliación mensual/anual/campus. No se ha ejecutado limpieza integral, integración, estadística ni dashboard de prácticas posteriores.

## Fuentes

[Consumo UPV](https://www.upv.es/contenidos/PORTRANSV4/info/1157767normalv.html), [emisiones](https://www.upv.es/contenidos/PORTRANSV4/info/1157852normalc.html) y [alumnado](https://upvtransparent.upv.es/es/dataset/numero-alumnos-matriculados) accesibles en la consulta del 18/10/2026. Copias y metadatos descargados el 13/10; no se ha refrescado todo el catálogo remoto ni se afirma ausencia de nuevas versiones.
