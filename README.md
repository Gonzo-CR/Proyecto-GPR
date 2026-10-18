# UPV Green Campus Analytics

Proyecto de Gestion de Proyectos del Grado en Ciencia de Datos de la
Universitat Politecnica de Valencia. Equipo: Jorge, Gonzalo y Hemma.
Organizacion mediante Scrum y Jira.

Analizamos la evolucion del consumo energetico, las emisiones y el tamano de
la universidad a partir de fuentes oficiales. La entrega final prevista es
un dashboard interactivo desarrollado con Python y Streamlit.

## Estado del proyecto

Revisión docente del 18/10/2026: empezar por [EMPEZAR_AQUI_GPR.md](EMPEZAR_AQUI_GPR.md)
y la [guía completa](GUIA_COMPLETA_PROYECTO_GPR.md). Lessons_PL organiza diez
prácticas y dos Sprints. PL4 no exige Story Points; se introducen en PL7.
Los documentos nuevos son borradores para revisión y no acreditan tareas cerradas.
La copia principal es `GPR/Proyecto-GPR`; `GPR/Trabajo GPR` conserva originales.

Sprint 1: propuesta, fuentes, inventarios y auditoria inicial disponibles.
Hay 112 CSV originales de 11 familias de datos. Energia cubre principalmente
2015-2025; alumnado utiliza cursos 2015/2016-2024/2025. Las coberturas de otros
indicadores son parciales y constan en el inventario.

Quedan pendientes la validacion sustantiva de unidades y cambios metodologicos,
el criterio de correspondencia entre anios naturales y cursos academicos,
la integracion de indicadores y la implementacion del dashboard.

## Estructura
- `00_instrucciones/`: propuesta, practicas y referencias.
- `01_datos_originales/`: datos oficiales o locales conservados sin transformaciones analiticas.
- `02_datos_intermedios/`: conversiones, limpieza y comprobaciones.
- `03_datos_procesados/`: tablas listas para integracion e indicadores.
- `04_codigo/`: scripts de descarga, auditoria, limpieza, integracion, indicadores y pruebas.
- `05_resultados/`: informes, tablas, graficos y analisis.
- `06_dashboard/`: futura app Streamlit.
- `07_documentacion/`: inventarios, fuentes, diccionarios, metodologia, decisiones y sprints.
- `08_entregas/`: evidencias por sprint.

## Reproduccion

Requiere Python 3.11 o posterior. Desde la raiz del repositorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python 04_codigo/descargas/download_upv_open_data.py
python 04_codigo/auditoria/audit_datasets.py
python 04_codigo/pruebas/test_audit_periods.py
python 04_codigo/limpieza/prepare_energy_monthly_upv.py
python 04_codigo/pruebas/validate_repository.py
```

La descarga omite los periodos existentes. La auditoria escribe un informe
CSV y la limpieza genera un CSV intermedio que Git ignora. No modificar
archivos de `01_datos_originales/`; las transformaciones van en
`02_datos_intermedios/` o `03_datos_procesados/`.

## Fuentes y trazabilidad

Los datos originales proceden de UPVTransparent y sus metadatos declaran
Open Data Commons Attribution License. Vease
[atribucion de datos](01_datos_originales/README.md),
[catalogo oficial](07_documentacion/fuentes/catalogo_fuentes.md) e
[inventario de datasets](07_documentacion/inventario_datasets/inventario_datasets.csv).

El [inventario de importacion](07_documentacion/inventario_datasets/inventario_importacion_github.csv)
registra tamanios, hashes y destinos iniciales. El
[registro de exclusiones](07_documentacion/inventario_datasets/archivos_no_incluidos_github.csv)
explica los duplicados y archivos que permanecen en la carpeta original.
Las rutas de los inventarios historicos se han convertido a relativas;
las referencias a copias manuales identifican el archivo local original.

## Trabajo en equipo

`main` es la rama principal. Preparar cada tarea en una rama y abrir una pull
request vinculada a Jira. Consultar [CONTRIBUTING.md](CONTRIBUTING.md) para el
flujo de trabajo y los controles de datos. Las comprobaciones automaticas
validan la lectura, los hashes originales y la salida mensual; la revision
metodologica sigue siendo necesaria.

## Coordinacion Jira-GitHub

Proyecto Jira: [Team GPR](https://gestion-de-proyecto-upv.atlassian.net/browse/SCRUM-12).
La revisión del 2026-10-18 consulta 106 actividades reales y confirma que
Sprint 1 incluye seis Features y 18 subtareas, con definicion, adquisicion,
calidad y limpieza de datos. El objetivo del Sprint y la DoD requieren acuerdo.

- [Estado del Sprint 1](SPRINT_1_ESTADO.md).
- [Requisitos PL1-PL4 verificados](07_documentacion/practicas/REVISION_PL1_PL4.md).
- [Preguntas y PMV propuestos](07_documentacion/practicas/PREGUNTAS_Y_PMV.md).
- [Matriz PoliformaT-Jira-GitHub](07_documentacion/trazabilidad/MATRIZ_POLIFORMAT_JIRA_GITHUB.xlsx).
- [Mapa de trazabilidad](TRAZABILIDAD_JIRA_GITHUB.md).
- [Definition of Done propuesta](DEFINITION_OF_DONE.md).
- [Informe de auditoria](07_documentacion/decisiones/INFORME_AUDITORIA_JIRA_GITHUB.md).
- [Integracion y permisos pendientes](07_documentacion/decisiones/INTEGRACION_JIRA_GITHUB.md).
- [Propuesta de siguientes Sprints](07_documentacion/sprints/PROPUESTA_SIGUIENTES_SPRINTS.md).

Usar la clave de Jira en rama, commit y titulo de PR. Los estados se actualizan
manualmente tras revisar los entregables. La lectura de Jira desde Codex ya
funciona; la sincronizacion automatica de desarrollo Jira-GitHub queda por
verificar y autorizar con el propietario. Mientras la PR #1 este abierta,
la estructura preparada aun no forma parte de `main`.
