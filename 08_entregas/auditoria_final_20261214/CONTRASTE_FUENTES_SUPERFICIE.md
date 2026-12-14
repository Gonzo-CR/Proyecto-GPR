# Contraste adicional de versiones oficiales de superficie

Comprobación del 14/12/2026. Fuente principal de la web: CSV oficiales congelados
en el repositorio y tablas derivadas SCRUM-59. Fuente complementaria: [Informe
ambiental 2025 de la UPV, p. 44](https://www.upv.es/entidades/amapuoc/download/21605/#page=44),
fechado 06/02/2026. El gráfico 1 declara consumo de energía total por superficie.
La unidad del PDF es MWh/m²; se multiplica por 1000 para comparar en kWh/m².

| Año | Campus | CSV versionado · kWh/m² | PDF · MWh/m² | PDF convertido · kWh/m² |
| --- | --- | ---: | ---: | ---: |
| 2024 | Alcoi | 75,00 | 0,074 | 74,00 |
| 2024 | Gandia | 44,00 | 0,043 | 43,00 |
| 2024 | Vera/Valencia | 69,00 | 0,069 | 69,00 |
| 2025 | Alcoi | 87,00 | 0,085 | 85,00 |
| 2025 | Gandia | 48,00 | 0,048 | 48,00 |
| 2025 | Vera/Valencia | 7,30 | 0,072 | 72,00 |

Los valores de energía total de 2022 y 2023 de ambas fuentes coinciden con la
precisión del PDF. No se supone que las diferencias posteriores sean únicamente
redondeos. El propio informe dice que faltaban facturas de diciembre de 2025 y
que utilizó datos de 2024 para estimar la tendencia. Ese tratamiento provisional
no se traslada a la web ni al CSV. Los metadatos conservados del catálogo de
energía total tienen fecha de modificación 05/05/2026; no bastan para demostrar
qué corrección o revisión explica cada diferencia.

## Decisión de esta auditoría

- Conservar los CSV y los resultados validados que usa el proyecto, identificando
  que se trata de la versión congelada del catálogo.
- Mantener 2025 fuera de la tendencia principal y la alerta original de Vera 7,30
  frente a 58,80 de red. No usar automáticamente 72 como sustitución.
- Mantener la alerta Gandia 2020 de 34,00 total frente a 34,08 de red.
- Mostrar la diferencia entre versiones en Fuentes → Calidad y en la auditoría
  de superficie de la aplicación.
- Solicitar confirmación al proveedor antes de conciliar denominadores, revisiones
  temporales o datos provisionales. No se envían mensajes al proveedor en esta tarea.

La coherencia matemática con los CSV está comprobada. La armonización entre
estas dos publicaciones oficiales sigue pendiente y debe acompañar a la defensa
académica de los indicadores por superficie.
