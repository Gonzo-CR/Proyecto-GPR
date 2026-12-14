# Actualizar la aplicación vigente tras revisar el PR

URL única de esta actualización:
<https://proyecto-gpr-green-campus.streamlit.app/>.
Entrada del repositorio: `06_dashboard/app.py`. Dependencias conservadas de
`requirements.txt`; no se necesita recrear la aplicación.

## Comprobación realizada el 14/12/2026

La web pública muestra el producto del Sprint 2 anterior a esta auditoría. En
Matrículas se observan los cinco modos, pero todavía no la tabla de evolución
ni el selector adicional interanual/acumulado de las correcciones. Esta revisión se publica mediante PR, sin desplegar la app ni modificar su configuración privada.

El panel <https://share.streamlit.io/> pide iniciar sesión. Por tanto, **no se
ha verificado la rama ni la versión de Python efectivas del despliegue**. No
se deducen del aspecto de la web. Integración sigue en `931ab84` antes del PR.

## Pasos para Gonzalo

1. Revisar el PR desde `SCRUM-95-97-auditoria-final-20261214` hacia
   `SCRUM-NN-Sprint-2`: diff, checks, capturas, porcentajes y limitaciones.
2. Antes de fusionar, entrar en Community Cloud con la cuenta administradora.
   Abrir la app **ya existente** que tiene el subdominio `proyecto-gpr-green-campus`.
   Confirmar repositorio, rama, archivo principal y Python en la configuración/logs.
   No copiar secretos ni credenciales al chat o a GitHub.
3. Si la rama conectada es `SCRUM-NN-Sprint-2`, incorporar el PR aprobado a esa
   rama basta para que Streamlit recoja los cambios en la misma app.
4. Si Streamlit está conectado a otra rama, aprobar primero este PR de integración
   y preparar un PR de promoción desde integración hacia **la rama comprobada**.
   Resolver conflictos conservando todo el Sprint 2 y repetir los checks antes de
   incorporarlo. No asumir `main` ni llevar de nuevo la rama del Sprint 1.
5. Mantener subdominio, app y configuración existentes. No eliminar ni recrear la
   aplicación ni cambiar su rama desde el panel como atajo. Revisar el arranque en
   logs y la revisión que ejecuta. Reboot solo si la app no recoge el commit esperado.
6. Verificar en la URL pública: tres KPI con variación interanual/acumulada,
   Energía, Campus total/red, emisiones exploratorias, Matrículas → Variaciones →
   Acumulada, tablas y descarga CSV desde Fuentes. Recargar `/matriculas` y
   `/hoja-de-ruta`, probar móvil y confirmar CSS, menú y fotografía.
7. Registrar la revisión desplegada y la aceptación del equipo. Las discrepancias
   oficiales de superficie siguen documentadas y no se resuelven cambiando números.

## Evidencias de revisión

- `INFORME_AUDITORIA.md`: diagnóstico, cambios y resultados.
- `COMPARACION_VISUAL.md`: comparación e índice de capturas versionadas.
- `CONTRASTE_FUENTES_SUPERFICIE.md`: versiones de fuentes conservadas.
- `unit_results_publicacion.json` y `despues/browser_results.json`: nueva pasada local.
- Checks del PR: suite completa y Chromium en Linux, con colección completa de
  capturas como artefacto `evidencias-dashboard-final` (retención 14 días).

El PR debe permanecer abierto hasta la revisión del equipo. Esta guía no autoriza
la fusión automática ni acredita un despliegue que no se haya comprobado.
