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

## Despliegue privado en Streamlit Community Cloud

Una cuenta con permisos de administración en `Gonzo-CR/Proyecto-GPR` debe vincular su GitHub a Community Cloud y autorizar el acceso a repositorios privados. Una cuenta con permiso de escritura por sí sola no puede crear este despliegue. [Conexión de GitHub](https://docs.streamlit.io/deploy/streamlit-community-cloud/get-started/connect-your-github-account)

En **Create app**, elige `Gonzo-CR/Proyecto-GPR`, la rama `SCRUM-78-dashboard-exploratorio` y `06_dashboard/app.py` como archivo principal. Selecciona Python 3.11 en **Advanced settings**, la versión probada en GitHub Actions. Prueba el subdominio `upv-green-campus-gpr` si está disponible. Los cuatro CSV de ejecución, la imagen y los estilos ya están en Git. [Despliegue en Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app)

En **App settings → Sharing**, comprueba que figure **Only specific people can view this app**. Desde **Share** puedes invitar por correo a quienes necesiten acceso como espectadores. Quienes ya tengan permiso de escritura en GitHub conservan el acceso de desarrollador que Streamlit hereda. [Compartir una app privada](https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app)

Para el Sprint 2, revisad los cambios en ramas de trabajo e incorporad los cambios aprobados a la misma rama conectada a Streamlit. Community Cloud recoge las actualizaciones de GitHub y reinstala dependencias si cambia `requirements.txt`. Así se conserva la URL de la app. [Actualizaciones en Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app)

## Vistas y campos

| Vista | Visualización | Archivo y campos |
| --- | --- | --- |
| Inicio | Portada y accesos a las series | Cobertura descriptiva, sin KPI calculado |
| Energía UPV | Serie de 132 meses y barras del año elegido | `energia_mensual_upv_normalizada.csv`: `anio`, `mes`, `energia_kwh` |
| Campus | Mensual comparado, anual registrado y tres paneles independientes | `energia_mensual_campus_normalizada.csv`: `anio`, `mes`, `campus`, `energia_kwh`; `dataset_anual_campus.csv`: `anio`, `campus`, `energia_anual_kwh` |
| Medio ambiente | Un gráfico independiente por indicador seleccionado | `dataset_anual_campus.csv`: `energia_total_kwh_m2`, `energia_red_kwh_m2`, `renovable_kwh_trabajador`, `emisiones_indirectas_tco2e_trabajador`, `emisiones_directas_tco2e_trabajador`, `superficie_m2_trabajador` |
| Matrículas | Serie separada por curso, 2015-16 a 2024-25 | `dataset_maestro_upv_anual.csv`: solo `curso_inicio`, `matriculas_inicio`, contrastadas con el Excel adjunto |
| Fuentes | Inventario de datos, catálogos oficiales y metodología | Procedencia y límites |
| Próximos pasos | Alcance actual frente al Sprint 2 | Trabajo futuro, sin fechas ni porcentajes inventados |

Cada gráfica conserva la unidad del archivo y tiene una tabla de las filas seleccionadas. La leyenda permite mostrar u ocultar campus. Los paneles individuales usan escalas distintas: no se comparan las alturas entre ellos. No se recalculan totales, ratios o conversiones de magnitud; solo se filtran, ordenan y presentan valores existentes.

Los archivos de ejecución están en [datos preparados](../03_datos_procesados/integracion/). Los tres CSV suministrados coinciden byte a byte con los del repositorio. El Excel maestro se inspeccionó pero **no se copia a Git**; sus dos hojas confirman la proyección ya versionada. Véase el [registro de limitaciones](LIMITACIONES_SPRINT_1.md).

## Código y pruebas

- `app.py`: punto de entrada y navegación.
- `data.py`: lectura, validación de claves, filtros y eje mensual.
- `componentes/`: gráficos Plotly, leyendas, explicaciones y tablas.
- `paginas/`: vistas exploratorias y contexto.
- `recursos/`: estilos e imagen ilustrativa generada para este proyecto, no fotografía ni marca oficial.

```powershell
.\.venv\Scripts\python.exe 04_codigo/pruebas/test_streamlit_mvp.py
.\.venv\Scripts\python.exe -m unittest discover -s 04_codigo/pruebas -p "test_*.py"
```

Las pruebas del dashboard comprueban las siete vistas, las seis opciones ambientales, filtros, series vacías, claves, valores, unidades y huecos. El guion de 5–7 minutos está en [Guía de presentación](GUIA_PRESENTACION_SPRINT_1.md).

**Trazabilidad:** [SCRUM-78](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-78) es la actividad de estructura, navegación y filtros. [SCRUM-80](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-80), [SCRUM-81](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-81) y [SCRUM-95](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-95) son referencias para visualizaciones, fuentes y revisión. La aplicación no mueve estas tareas ni acredita que el Sprint esté cerrado.
