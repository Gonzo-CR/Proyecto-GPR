# Producto final preparado para revisión

Fecha: 13/12/2026. Rama de desarrollo: `SCRUM-79-80-dashboard-final`.
Base: `SCRUM-NN-Sprint-2`, `496fd963b86901e96a1a7edc36a67a7396f99832`.

La aplicación evoluciona la web original y conserva sus siete rutas, navegación
nativa, identidad verde, titulares serif, fotografía real CC BY y exploración del
Sprint 1. No requiere servicios adicionales ni credenciales para calcular gráficos.

| Sección | Entregado |
| --- | --- |
| Inicio | Pregunta principal, fotografía y tres resultados leídos de SCRUM-58 |
| Energía UPV | Serie mensual original con año, diez cursos completos, variación %, mapa de calor Sep–Ago y previsión 2026 |
| Campus | Histórico mensual/anual y paneles originales; total/red por superficie 2019–2024, campus y auditoría 2025 |
| Medio ambiente | Renovables con cobertura reciente/histórica; indicadores oficiales independientes y tablas; misma validación de superficie |
| Matrículas | Registros por curso, kWh/matrícula, base 100, variaciones %, dispersión, recta y estadísticas en niveles/diferencias |
| Fuentes | Trabajo SCRUM-81 organizado en desplegables y ampliado con SCRUM-65/70; periodos y anomalías explícitos |
| Resultados y conclusiones | Hallazgos SCRUM-61/74 y límites de estadística y previsión; conserva `/hoja-de-ruta` |

## Resultados principales

- 2024-25: **47.047.043 kWh = 47,047043 GWh**, mostrado como 47,047 GWh.
- Intensidad: **1.896,47 → 1.523,74 kWh/matrícula**, **−19,65 %** desde 2015-16.
- Energía acumulada: **+6,86 %**; matrículas: **23.215 → 30.876**, **+33,00 %**.
- Energía total por superficie 2019–2024: Alcoi **89 → 75** (−15,73 %),
  Gandia **46 → 44** (−4,35 %), Vera **75 → 69 kWh/m²** (−8,00 %).
- Pearson niveles **r = 0,438647**, **R² = 0,192411**, **n = 10**;
  diferencias absolutas **r = 0,089994**, **n = 9**.
- Previsión ilustrativa 2026: **49.090.662 kWh**, **49,091 GWh** redondeados.
  MAE estacional **393.478,98 kWh/mes**, WAPE **10,54 %**; media doce meses:
  **611.565,61 kWh/mes**, **16,38 %**. Evaluación 2022–2025, 48 meses por modelo.

Los valores proceden de tablas versionadas y se contrastan con sus fórmulas.
El dataset académico conserva más precisión que los CSV publicados de SCRUM-58.
La asociación no acredita causalidad y el descenso de intensidad no demuestra
por sí solo eficiencia. La proyección 2026 no es consumo observado.

## Evidencias y pendientes

La auditoría, pruebas, capturas, guía de ejecución y demostración están en esta
carpeta. El PR se prepara contra integración y requiere revisión del equipo.
Los estados de Jira permanecen sin modificaciones. El panel de Streamlit pide
sesión de administrador: rama, archivo y Python actuales de producción siguen
pendientes de comprobación allí. La actualización y prueba en la URL pública
se realizarán después de aprobar la incorporación de cambios.
