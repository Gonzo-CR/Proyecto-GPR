# Ejecución, pruebas y actualización de la misma web

> Actualización del 14/12/2026: el equipo ha confirmado como URL vigente
> <https://proyecto-gpr-green-campus.streamlit.app/>. La URL mencionada en esta
> guía del 13/12 corresponde a la referencia anterior. La auditoría actual y sus
> cambios locales están en [el informe posterior](../auditoria_final_20261214/INFORME_AUDITORIA.md).


Fecha de comprobación: 13/12/2026. La versión final está preparada en una rama de
desarrollo. No se ha actualizado producción.

## Ejecutar sin regenerar análisis

Desde la raíz, Python 3.11 o 3.12:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run 06_dashboard/app.py --server.address 127.0.0.1 --server.port 8510
```

Abre <http://127.0.0.1:8510>. Mantén el proceso abierto y usa Ctrl+C para detenerlo.
Los datos se leen desde rutas relativas al módulo, sin depender de un Excel local.
No se necesitan claves, ni datos de sesión UPV, ni acceso a Jira/GitHub al ejecutar.

Dependencias del producto conservadas: pandas 2.3.3, openpyxl 3.1.5,
Streamlit 1.57.0 y Plotly 6.5.2. La configuración raíz `.streamlit/config.toml`
mantiene el tema claro y verde y desactiva estadísticas de uso. Se necesitan los
CSV indicados en la auditoría y `06_dashboard/recursos/dashboard.css` y
`campus-vera.jpg`, con sus atribuciones. No se añade un servicio externo.

## Reproducir la suite completa sin omisiones

Las dos pruebas históricamente omitidas requieren intermedios que Git ignora.
Prepararlos antes de la suite permite ejecutarlas; no son datos nuevos de la web.

```powershell
python 04_codigo/auditoria/audit_datasets.py
python 04_codigo/limpieza/prepare_energy_campus.py
python 04_codigo/limpieza/prepare_students.py
python 04_codigo/limpieza/prepare_normalized_indicators.py
python 04_codigo/limpieza/prepare_energy_monthly_upv.py
python 04_codigo/integracion/compare_enrollment_alignments.py
python 04_codigo/pruebas/validate_repository.py
python -m unittest discover -s 04_codigo/pruebas -p "test_*.py" -v
```

Con el servidor anterior en marcha y Chrome instalado:

```powershell
python -m pip install playwright==1.64.1
python 04_codigo/pruebas/check_dashboard_browser.py --channel chrome --url http://127.0.0.1:8510
```

El script prueba cuatro tamaños, siete rutas, navegación, acceso directo,
recarga, filtros, leyendas/tooltip y enlaces internos. Escribe capturas reales y
`browser_results.json`. El workflow instala Chromium para esta prueba en Linux.
Las capturas de viewport y de elementos de gráfico son fotografías del navegador,
sin modificar el DOM para simular una página completa.

## Qué está comprobado sobre producción

- URL existente: <https://upv-green-campus-gpr.streamlit.app/>.
- La web respondió después de reactivar su suspensión por inactividad; muestra
  la portada y textos del Sprint 1, con fotografía y navegación original.
- El acceso a <https://share.streamlit.io/> muestra la pantalla de inicio de sesión.
  No hay sesión de administrador disponible para consultar configuración o logs.
- **Rama desplegada, archivo principal efectivo, revisión y Python de producción:
  pendientes de comprobación en el panel.** No se infieren del contenido público.
- `06_dashboard/app.py` es el punto de entrada comprobado del repositorio y las
  pruebas locales, no una afirmación de la configuración privada de Community Cloud.
- La referencia histórica a `SCRUM-78-dashboard-exploratorio` en documentos antiguos
  no se considera prueba de la rama actualmente conectada.

## Intervención de Gonzalo tras revisar el PR

1. Revisar código, resultados, capturas y checks del PR hacia `SCRUM-NN-Sprint-2`.
   Autorizar su incorporación solo cuando el equipo acepte la nueva versión.
2. Iniciar sesión en Community Cloud con la cuenta administradora de Gonzo-CR y
   abrir **la aplicación existente**, cuyo subdominio es `upv-green-campus-gpr`.
   Registrar repositorio, rama, ruta principal y Python en la configuración y logs.
   No copiar secretos a documentos, capturas ni al chat.
3. Si la rama conectada es `SCRUM-NN-Sprint-2`, su incorporación aprobada actualizará
   esa misma app. Si es otra, preparar y revisar un PR de promoción desde integración
   a **esa rama comprobada**. Resolver conflictos y volver a pasar checks antes de
   incorporarlo. No asumir `main` como destino de producción.
4. Mantener el repositorio, archivo y subdominio de la app existente. No crear otra
   aplicación ni eliminar la actual. Conservar Python y dependencias ya fijadas,
   comprobando primero su compatibilidad en logs.
5. Community Cloud recoge los cambios de su rama GitHub; revisar el arranque en logs.
   Usar Reboot solo si la app existente no ha recogido el código, después de comprobar
   el commit. Cambiar dependencias no es necesario para esta integración.
6. Verificar en **la URL pública** los tres KPI de portada y las siete rutas.
   Probar superficie total/red, un campus, histórico, base 100, estadísticas en
   diferencias y previsión. Recargar `/matriculas` y `/hoja-de-ruta`; revisar también
   móvil y confirmar que menú, CSS y foto siguen presentes. Comparar con las capturas.
7. Solo después documentar revisión desplegada y aceptación. Si falla, revertir el
   commit de promoción mediante PR en la rama conectada; conservar la app y su URL.

La sesión de administrador es la única información externa que falta para fijar
el destino de producción. Esta tarea deja preparado el PR de integración y no
autoriza una fusión o publicación automática.

Referencias oficiales consultadas: [gestión de apps](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app),
[dependencias](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies)
y [Python en Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app/upgrade-python).
No es necesario cambiar Python como parte de esta actualización.
