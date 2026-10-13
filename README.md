# UPV Green Campus Analytics

Proyecto GPR para analizar consumo energetico, emisiones e indicadores normalizados de la UPV.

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
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python 04_codigo/descargas/download_upv_open_data.py
python 04_codigo/auditoria/audit_datasets.py
python 04_codigo/limpieza/prepare_energy_monthly_upv.py
```

No modificar archivos de `01_datos_originales/`; las transformaciones van en `02_datos_intermedios/` o `03_datos_procesados/`.
