# Comparación visual de la auditoría

La referencia es el commit `931ab84` y la web vigente confirmada por el usuario:
<https://proyecto-gpr-green-campus.streamlit.app/>. Los JPEG son capturas reales,
sin retoque del contenido ni reconstrucción de imágenes.

| Elemento | Antes | Después |
| --- | --- | --- |
| Inicio escritorio | [Vista](antes/inicio_1366x768.jpg) | [Vista](despues/CAPTURAS/inicio_1366x768.jpg) |
| Inicio móvil | [Vista](antes/inicio_390x844.jpg) | [Vista](despues/CAPTURAS/inicio_390x844.jpg) |
| Variaciones escritorio | [Gráfico anterior](antes/variaciones_grafico_1366x768.jpg) | [Interanual](despues/CAPTURAS/matriculas_variaciones_grafico1_1366x768.jpg) · [Acumulada](despues/CAPTURAS/matriculas_acumuladas_grafico1_1366x768.jpg) |
| Variaciones móvil | [Gráfico anterior](antes/variaciones_grafico_390x844.jpg) | [Interanual](despues/CAPTURAS/matriculas_variaciones_grafico1_390x844.jpg) · [Acumulada](despues/CAPTURAS/matriculas_acumuladas_grafico1_390x844.jpg) |
| Tabla anual | No había tabla visible equivalente | [Escritorio](despues/CAPTURAS/tabla_evolucion_1920x1080.jpg) · [Móvil, inicio](despues/CAPTURAS/tabla_evolucion_390x844.jpg) · [Móvil, final](despues/CAPTURAS/tabla_evolucion_final_390x844.jpg) |
| KPI con referencias | [Contexto anterior](antes/inicio_1366x768.jpg) | [Interanual y acumulada](despues/CAPTURAS/inicio_resultados_1366x768.jpg) · [Tablet](despues/CAPTURAS/inicio_resultados_768x1024.jpg) |
| Campus | [Antes](antes/campus_1366x768.jpg) | [Después](despues/CAPTURAS/campus_1366x768.jpg) |
| Medio ambiente | [Antes](antes/ambiente_1366x768.jpg) | [Después](despues/CAPTURAS/ambiente_1366x768.jpg) |
| Fuentes | [Antes](antes/fuentes_1366x768.jpg) | [Después](despues/CAPTURAS/fuentes_1366x768.jpg) |
| Conclusiones | [Antes](antes/hoja-de-ruta_1366x768.jpg) | [Después](despues/CAPTURAS/hoja-de-ruta_1366x768.jpg) |

## Qué mejora y qué se conserva

- Se conserva el diseño verde, foto, identidad, navegación y siete rutas.
- Los cambios tienen signo, flecha, periodo anterior y base acumulada explícitos.
- Los tres indicadores porcentuales se separan en paneles alineados con 0 %.
- Las tablas muestran valor, diferencia y ambas variaciones. En móvil se leen
  como fichas verticales, sin forzar scroll horizontal.
- La base histórica de cada campus se conserva al cambiar la cobertura visible.
- Las emisiones por trabajador quedan identificadas como exploratorias.

Las capturas `*_grafico*` contienen gráficos completos; las otras son viewports.
Las tablas largas de móvil se documentan con inicio y final porque el scroll
interno no permite una sola captura de elemento sin zonas recortadas. El manifiesto
registra los hashes de las 206 imágenes finales. El reporte JSON contiene los
35 casos de ruta/resolución y 30 grupos de interacción; no se suman a las 126
pruebas unitarias como si fueran la misma categoría.

La captura `antes/publicada_actual.jpg` y `antes/publicada_actual.json` corresponden
a la dirección correcta. Los intentos contra la URL anterior se conservan como
registro de la aclaración y no se interpretan como defectos de la web vigente.


## Preparación autorizada para GitHub

La pasada final previa al push consta en `unit_results_publicacion.json` y
`despues/browser_results.json`: 126 pruebas correctas, 35 casos y 30 grupos de
interacción correctos, sin fallos ni omisiones. Se han regenerado 206 capturas.
Se versionan **49 capturas representativas nuevas** más las comparativas anteriores.
El índice `seleccion_capturas.json` y el manifiesto dentro de `despues/CAPTURAS/`
corresponden a la selección versionada. `despues/manifiesto_capturas_completas.csv`
registra la colección completa; los ficheros restantes se conservan localmente
en `complemento_local/` (ignorado por Git). GitHub Actions genera y adjunta la
colección completa como `evidencias-dashboard-final`, con retención de 14 días.
La guía `GUIA_ACTUALIZACION_GONZALO.md` describe la actualización de la misma app
una vez aprobado el PR. La preparación de GitHub no equivale a despliegue.
