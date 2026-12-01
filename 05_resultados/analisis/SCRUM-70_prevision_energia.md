# SCRUM-70 — Viabilidad, evaluación y previsión exploratoria del consumo energético

## SCRUM-71 — Viabilidad

Se dispone de **132 observaciones mensuales completas** del consumo energético UPV (enero 2015–diciembre 2025, kWh), en `03_datos_procesados/integracion/energia_mensual_upv_normalizada.csv`. Esto permite evaluar **modelos de referencia** sencillos, aunque no justifica afirmar precisión futura. La serie contiene fluctuaciones y posibles cambios de actividad no modelados. **El criterio es año natural**, sin unir matrículas ni cursos septiembre–agosto.

## SCRUM-72 — Modelos y evaluación temporal

Se contrastan dos modelos **sin variables externas**:

1. **Estacional ingenuo:** el pronóstico de un mes es el valor del mismo mes del año anterior.
2. **Media últimos 12 meses:** se usa el promedio de los doce meses anteriores como pronóstico constante para el bloque anual.

Se emplea una validación de origen móvil anual con cuatro bloques separados: **2022, 2023, 2024 y 2025**. Para cada bloque, solo se permite información hasta el 31 de diciembre del año precedente; **no** se usa información del propio año evaluado para entrenar o ajustar ese bloque. Las métricas se calculan sobre 48 meses independientes de evaluación para cada modelo (aunque los cuatro bloques temporales no garantizan independencia estadística).

| Modelo | Meses de evaluación | MAE (kWh/mes) | WAPE |
| --- | ---: | ---: | ---: |
| Estacional ingenuo | 48 | **393.478,98** | **10,54 %** |
| Media 12 meses anteriores | 48 | 611.565,61 | 16,38 % |

MAE = promedio de error absoluto mensual; WAPE = suma de errores absolutos / suma de valores observados × 100. Se selecciona la **referencia estacional ingenua** por su menor error en estos bloques. No se afirma que supere a modelos más sofisticados o que su error futuro sea igual. Para un pronóstico más sólido deberían evaluarse otros orígenes, cambios estructurales y factores externos.

## SCRUM-73 — Pronóstico ilustrativo de 2026

El pronóstico mensual para enero–diciembre **2026** copia los doce valores observados en 2025. Suma prevista por la referencia estacional: **49.090.662 kWh (49,091 GWh)**. La cifra es **una salida del modelo, no una medición de 2026**. Incluso si en diciembre de 2026 ya existen datos reales fuera de este repositorio, **no se incorporan ni se simula su disponibilidad**.

- Previsión mensual: `05_resultados/tablas/SCRUM-70_prevision_mensual_2026.csv`, columna `observado` **vacía**.
- Validación temporal por mes y modelo: `05_resultados/tablas/SCRUM-70_backtest_2022_2025.csv`.
- Métricas comparadas: `05_resultados/tablas/SCRUM-70_metricas_modelos.csv`.
- Visualización SVG: `05_resultados/graficos/SCRUM-70_prevision_2026.svg`.
- Código reproducible: `python 04_codigo/indicadores/forecast_monthly_energy.py`.
- Pruebas: `python 04_codigo/pruebas/test_scrum_70_forecast.py`.

### Limitaciones para interpretar el gráfico

Es una previsión **exploratoria de referencia**, no una estimación con intervalos de incertidumbre calculados. No se usa un modelo estacional optimizado, no hay variables meteorológicas, calendario lectivo ni indicadores de infraestructura. Se pueden mostrar métricas de backtesting pero **no** presentar el WAPE observado como intervalo de confianza. Mantener fuente, unidades y horizonte bien visibles en el dashboard, si se integra.

Los datos y meses fuente no se alteran. No se incorporan indicadores de emisiones (descartados en SCRUM-60).
