# UPV Green Campus Analytics

Proyecto académico de Gestión de Proyectos del Grado en Ciencia de Datos de la
Universitat Politècnica de València. Equipo: Jorge, Gonzalo y Hemma. Organización
con Scrum, Jira y revisión mediante Pull Requests.

La aplicación reúne la exploración del Sprint 1 y los resultados validados del
Sprint 2: diez cursos académicos, consumo por matrícula, ratios por superficie,
asociaciones estadísticas y previsión energética ilustrativa. La versión final
se prepara para revisión del equipo; su presencia en GitHub no acredita el despliegue.

## Ejecutar la web

Desde la raíz, con Python 3.11 o 3.12:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run 06_dashboard/app.py --server.address 127.0.0.1
```

Abre <http://127.0.0.1:8501>. Los datos preparados están versionados: la aplicación
no requiere descargas, credenciales ni volver a ejecutar los análisis.

## Qué permite consultar

- 132 meses de energía UPV (2015–2025), 396 meses por campus y 33 registros anuales.
- Diez cursos completos septiembre–agosto, de 2015-16 a 2024-25; matrículas como registros.
- Consumo absoluto y por matrícula, índices base 100 y variaciones entre cursos.
- Energía total y electricidad de red por superficie, por años naturales 2019–2024.
- Renovables y emisiones exploratorias oficiales independientes, con ausencias explícitas.
- Dispersión y regresión descriptiva en niveles (n = 10) y diferencias (n = 9).
- Previsión ilustrativa de 2026 con datos hasta 2025 y evaluación temporal de dos modelos.
- Fuentes, metodología, anomalías y conclusiones con límites interpretativos.

## Estructura

| Carpeta | Contenido |
| --- | --- |
| `00_instrucciones/` | Propuesta y materiales de prácticas |
| `01_datos_originales/` | Originales conservados sin modificación |
| `02_datos_intermedios/` | Preparaciones reproducibles, ignoradas por Git |
| `03_datos_procesados/` | Tablas de integración y auditoría mensual |
| `04_codigo/` | Preparación, análisis, pruebas y revisión en navegador |
| `05_resultados/` | Tablas, gráficos, informes y análisis validados |
| `06_dashboard/` | Aplicación Streamlit y sus recursos |
| `07_documentacion/` | Fuentes, diccionario, decisiones y metodología |
| `08_entregas/entrega_final/` | Auditoría final, guías, pruebas y capturas reales |

## Calidad y reproducción

Consulta el [README del dashboard](06_dashboard/README.md), el
[diccionario](07_documentacion/diccionario_variables/diccionario_indicadores.md) y
la [auditoría de resultados](08_entregas/entrega_final/AUDITORIA_RESULTADOS_WEB.md).
La [guía de ejecución y publicación](08_entregas/entrega_final/GUIA_EJECUCION_Y_DESPLIEGUE.md)
contiene los prerrequisitos de la suite completa y los pasos para conservar
[la misma URL publicada](https://proyecto-gpr-green-campus.streamlit.app/).

Los cursos académicos no se equiparan a años naturales. Los ratios oficiales
por superficie no permiten inferir superficies compatibles sin verificación.
Las matrículas no son necesariamente personas únicas. Correlación y descenso de
intensidad no prueban causalidad ni eficiencia. Vera 2025 queda fuera de las
tendencias principales por superficie; Gandia 2020 conserva su advertencia.
La comparación de emisiones absolutas frente a normalizadas se excluyó (SCRUM-60).

## Fuentes y colaboración

Los 112 CSV originales de once familias proceden de fuentes oficiales UPV.
Consulta la [atribución](01_datos_originales/README.md), el
[catálogo](07_documentacion/fuentes/catalogo_fuentes.md) y el
[inventario](07_documentacion/inventario_datasets/inventario_datasets.csv).
La fotografía de Vera conserva su atribución a Ndespujol, CC BY 3.0.

Se trabaja en ramas y con revisión: [CONTRIBUTING.md](CONTRIBUTING.md).
La rama de integración es `SCRUM-NN-Sprint-2`; la rama realmente conectada a
Streamlit debe comprobarse en su panel antes de incorporar cambios de producción.
No se deduce a partir de que `main` sea la rama principal.


La [auditoría final del 14/12/2026](08_entregas/auditoria_final_20261214/INFORME_AUDITORIA.md)
incorpora porcentajes interanuales y acumulados dinámicos, tablas anuales y
formato español. Sus cambios se presentan mediante una rama de revisión y un PR; la fusión y
publicación quedan pendientes del equipo. Consultar el informe para distinguirlos
de la versión actualmente publicada.
