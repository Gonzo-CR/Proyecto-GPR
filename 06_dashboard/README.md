# Dashboard final · UPV Green Campus Analytics

Aplicación académica de GPR, desarrollada sobre la web original de los Sprints 1
y 2. Conserva fotografía, verdes, tipografía, menú horizontal y siete rutas.
Los resultados están preparados para revisión; la actualización pública requiere
la aprobación del equipo.

## Ejecutar

Desde la raíz, Python 3.11 o 3.12:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run 06_dashboard/app.py --server.address 127.0.0.1
```

<http://127.0.0.1:8501>. Si está ocupado, usa `--server.port 8510`. No necesita
credenciales ni llamadas externas: los CSV y la foto están en el repositorio.
Dependencias fijadas: Streamlit 1.57.0, pandas 2.3.3, Plotly 6.5.2 y openpyxl 3.1.5.
Playwright es una herramienta de pruebas, no una dependencia de la web.

## Rutas, fuentes y filtros

| Ruta | Funcionalidad | Fuente y controles |
| --- | --- | --- |
| `/` | Portada y tres resultados verificados | SCRUM-58; accesos nativos a energía, campus y ambiente |
| `/energia` | Cursos, variaciones, histórico, mapa de calor y previsión | Dataset académico, auditoría de 120 meses, SCRUM-58/70; selector de análisis y año mensual |
| `/campus` | Ratios por superficie e histórico mensual/anual original | SCRUM-59 y revisión 2025; total/red, campus, análisis y año mensual |
| `/ambiente` | Renovables e indicadores oficiales independientes | Dataset anual campus; indicador, campus y periodo renovable; superficie remite al mismo contrato SCRUM-59 |
| `/matriculas` | kWh/matrícula, registros, base 100, variaciones y dispersión | SCRUM-58/65 y dataset académico; análisis y niveles/diferencias |
| `/fuentes` | Fuentes, periodos, métodos, calidad y tablas | Desplegables; incluye el trabajo de SCRUM-81 |
| `/hoja-de-ruta` | Resultados y conclusiones | SCRUM-61/74/65/70; se conserva la ruta antigua |

Los marcadores `?vista=…` mantienen su redirección. Cada gráfico tiene unidad,
periodo, explicación, fuente y acceso a sus datos. Los selectores de años
naturales no afectan a cursos académicos. El vacío conserva la ausencia; no se
convierte en cero. El primer curso carece de variación previa. La leyenda permite
ocultar series; los paneles históricos individuales conservan escalas propias.

El antiguo `read_enrollment()` sigue disponible para consumidores anteriores,
pero la ruta de Matrículas utiliza exclusivamente el lector académico validado y
SCRUM-58. No combina matrículas de escenarios anuales ni multiplica registros con
uniones. El calor usa el orden de septiembre a agosto ya auditado.

## Arquitectura

- `app.py` y `vistas/`: registro y ejecución de rutas nativas con `st.navigation`.
- `data.py`: lectura validada de las series exploratorias heredadas.
- `resultados.py`: lecturas de Sprint 2 con caché, contratos de esquema, claves y cobertura.
- `componentes/charts.py` y `componentes/resultados.py`: figuras sin modelos recalculados.
- `componentes/ui.py`: navegación y presentación original.
- `paginas/exploracion.py`: exploración original y ambiente.
- `paginas/resultados.py`: presentación de resultados, filtros, fuentes y tablas.
- `paginas/contexto.py`: portada, fuentes y conclusiones.
- `recursos/`: CSS y foto real; [atribución](AUDITORIA_IMAGENES.md).

Las conversiones kWh/GWh son solo de presentación. Índices, variaciones y
coeficientes se leen de las tablas versionadas. La variación acumulada de un ratio
por superficie reproduce `(final/inicial - 1) × 100` del análisis existente.
La recta usa pendiente e intercepto publicados; no reajusta modelos al filtrar.

## Calidad, demostración y actualización

Consulta las [pruebas finales](../08_entregas/entrega_final/PRUEBAS_DASHBOARD_FINAL.md),
la [auditoría numérica](../08_entregas/entrega_final/AUDITORIA_RESULTADOS_WEB.md), la
[guía de demostración](../08_entregas/entrega_final/GUIA_DEMOSTRACION_WEB.md) y las
[capturas reales](../08_entregas/entrega_final/CAPTURAS/).

La [guía de publicación](../08_entregas/entrega_final/GUIA_EJECUCION_Y_DESPLIEGUE.md)
explica los pasos para actualizar la app existente y verificar la misma URL.
El panel de Streamlit requiere una sesión de administrador para confirmar rama,
archivo y Python actuales; la referencia histórica a `SCRUM-78-dashboard-exploratorio`
no se toma como configuración actual comprobada.

Trazabilidad: SCRUM-78/79/80/95/97 y resultados SCRUM-58/59/65/70/74/81.
La aplicación y las pruebas no modifican estados de Jira.


## Auditoría de evolución anual · 14/12/2026

La URL vigente confirmada por el equipo es
<https://proyecto-gpr-green-campus.streamlit.app/>. La dirección anterior conserva
otra versión; no debe utilizarse para evaluar este producto final.

La evolución muestra diferencias absolutas, variaciones interanuales y acumuladas
calculadas dinámicamente desde el indicador con su precisión disponible. Cada
campus conserva su propia base. Los huecos interrumpen la comparación interanual
y una base cero hace que el porcentaje no esté definido. Las tablas se adaptan
a tarjetas en móvil y los colores indican dirección, sin valorar el cambio.

`evolucion.py` contiene las fórmulas; `componentes/evolucion.py` las tablas y
señales de dirección; `componentes/formato.py` aplica el formato español sin
alterar los datos numéricos. Los CSV de SCRUM-58/59 permanecen como controles.
Las emisiones por trabajador se identifican como series exploratorias
independientes. Se ofrecen descargas de datos agregados para reproducir los
resultados sin acceso al repositorio privado.

Las pruebas de navegador añaden tablet (768×1024), variación acumulada,
tabla por indicador y descarga CSV a los controles previos. Evidencias y límites:
[informe de auditoría](../08_entregas/auditoria_final_20261214/INFORME_AUDITORIA.md)
y [comparación visual](../08_entregas/auditoria_final_20261214/COMPARACION_VISUAL.md).
