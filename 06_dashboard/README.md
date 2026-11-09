# UPV Green Campus Analytics

Dashboard estudiantil de GPR, **versión exploratoria para la demo de Sprint 1**. No es una herramienta institucional de la UPV. Continúa el prototipo de Streamlit del equipo; no incorpora análisis del Sprint 2.

## Arranque

Desde la raíz del repositorio, con Python 3.11 o 3.12:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run 06_dashboard/app.py --server.address 127.0.0.1
```

Abre <http://127.0.0.1:8501>. El comando solo escucha en el equipo local. La app no necesita claves ni descargas de datos en tiempo de ejecución. Consulta la [guía de Windows](GUIA_EJECUCION_WINDOWS.md) si el puerto está ocupado.

## Actualizar la web existente en Streamlit Community Cloud

La [web de UPV Green Campus Analytics](https://upv-green-campus-gpr.streamlit.app/) se actualiza desde el repositorio existente. En el panel de Community Cloud, el responsable del despliegue debe confirmar que las coordenadas de la app son `Gonzo-CR/Proyecto-GPR`, la rama `SCRUM-78-dashboard-exploratorio` y el archivo principal `06_dashboard/app.py`. El panel y los registros permiten comprobar qué revisión se está ejecutando.

Revisad los cambios en ramas de trabajo e incorporad las correcciones aprobadas a la rama conectada a Streamlit. Community Cloud recoge las actualizaciones de GitHub y reinstala las dependencias si cambia `requirements.txt`. Después, verificad en la misma URL la portada, los siete apartados, los filtros y la recarga de una ruta interna. [Actualizaciones en Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app)

## Vistas y campos

| Vista | Visualización | Archivo y campos |
| --- | --- | --- |
| Inicio | Portada y accesos a las series | Cobertura descriptiva, sin KPI calculado |
| Energía UPV | Serie de 132 meses y barras del año elegido | `energia_mensual_upv_normalizada.csv`: `anio`, `mes`, `energia_kwh` |
| Campus | Mensual comparado, anual registrado y tres paneles independientes | `energia_mensual_campus_normalizada.csv`: `anio`, `mes`, `campus`, `energia_kwh`; `dataset_anual_campus.csv`: `anio`, `campus`, `energia_anual_kwh` |
| Medio ambiente | Renovables con selector de periodo, tabla explicada de emisiones indirectas y gráficas de consumo total por superficie, electricidad de red por superficie y emisiones directas | `dataset_anual_campus.csv` |
| Matrículas | Serie separada por curso, 2015-16 a 2024-25 | `dataset_maestro_upv_anual.csv`: solo `curso_inicio`, `matriculas_inicio`, contrastadas con el Excel adjunto |
| Fuentes | Inventario de datos, catálogos oficiales, metodología y superficie construida por trabajador como dato complementario | Procedencia y límites |
| Próximos pasos | Alcance actual frente al Sprint 2 | Trabajo futuro, sin fechas ni porcentajes inventados |

Cada gráfica conserva la unidad del archivo y tiene una tabla de las filas seleccionadas. La leyenda permite mostrar u ocultar campus. Los paneles individuales usan escalas distintas: no se comparan las alturas entre ellos. No se recalculan totales, ratios o conversiones de magnitud; solo se filtran, ordenan y presentan valores existentes.

Los archivos de ejecución están en [datos preparados](../03_datos_procesados/integracion/). Los tres CSV suministrados coinciden byte a byte con los del repositorio. El Excel maestro se inspeccionó pero **no se copia a Git**; sus dos hojas confirman la proyección ya versionada. Véase el [registro de limitaciones](LIMITACIONES_SPRINT_1.md).

## Código y pruebas

- `app.py` registra las rutas nativas de Streamlit. Los marcadores antiguos `?vista=…` se redirigen a su ruta.
- `vistas/` contiene los puntos de entrada que delegan en los módulos de cada sección.
- `data.py`: lectura, validación de claves, filtros y eje mensual.
- `componentes/`: gráficos Plotly, leyendas, explicaciones y tablas.
- `paginas/`: vistas exploratorias y contexto.
- `recursos/` contiene los estilos y la fotografía del campus de Vera con licencia CC BY 3.0. Consulta la [auditoría de imágenes](AUDITORIA_IMAGENES.md).

```powershell
.\.venv\Scripts\python.exe 04_codigo/pruebas/test_streamlit_mvp.py
.\.venv\Scripts\python.exe -m unittest discover -s 04_codigo/pruebas -p "test_*.py"
```

Las pruebas del dashboard comprueban las siete vistas, las cinco opciones ambientales, los filtros, las unidades y la distinción entre ausencias y ceros. La [revisión de indicadores ambientales](REVISION_MEDIO_AMBIENTE.md) documenta las coberturas y el contraste con las fuentes. El guion de 5–7 minutos está en la [guía de presentación](GUIA_PRESENTACION_SPRINT_1.md).

Para comprobar también los clics y el historial, arranca la app en el puerto 8502 con `--server.port 8502` y ejecuta la prueba opcional con Chrome instalado:

```powershell
.\.venv\Scripts\python.exe -m pip install playwright
.\.venv\Scripts\python.exe 04_codigo/pruebas/check_dashboard_browser.py --channel chrome
```

Consulta la [auditoría técnica](AUDITORIA_WEB_SPRINT_1.md) y el [resumen de mejoras](MEJORAS_WEB_SPRINT_1.md).
La [revisión editorial](REVISION_EDITORIAL_WEB.md), las [comparativas del diseño](REVISION_DISENO_WEB.md) y el [guion de cinco minutos](GUIA_PRESENTACION_WEB.md) documentan esta versión.

**Trazabilidad:** [SCRUM-78](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-78) es la actividad de estructura, navegación y filtros. [SCRUM-80](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-80), [SCRUM-81](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-81) y [SCRUM-95](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-95) son referencias para visualizaciones, fuentes y revisión. La aplicación no mueve estas tareas ni acredita que el Sprint esté cerrado.
