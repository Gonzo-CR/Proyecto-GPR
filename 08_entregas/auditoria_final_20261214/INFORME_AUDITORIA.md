# Auditoría integral y corrección final · UPV Green Campus Analytics

Fecha: 14/12/2026. Rama local: `SCRUM-95-97-auditoria-final-20261214`.
Base: `931ab84`, HEAD remoto comprobado de `SCRUM-NN-Sprint-2`, que incorpora
el PR #21. La copia estaba limpia al comenzar. Los cambios de esta auditoría
se preparan para publicación autorizada mediante PR; no se fusiona ni despliega automáticamente. La validación y el procedimiento actuales están en `GUIA_ACTUALIZACION_GONZALO.md` y en los checks del PR.

La URL vigente indicada por el usuario y comprobada es
<https://proyecto-gpr-green-campus.streamlit.app/>. La dirección anterior
`upv-green-campus-gpr.streamlit.app` muestra otra versión: no se considera un
fallo de la aplicación actual. La web vigente muestra el producto del Sprint 2;
las correcciones de esta auditoría se publican en la rama de revisión; la web pública no se actualiza en esta tarea.

## A. Diagnóstico inicial

La ejecución inicial dio **98 pruebas correctas, 0 fallos y 0 omisiones**, después
de generar los intermedios que requiere la suite. Se verificaron también los
hashes de las **152 capturas anteriores**; no se han reemplazado esas evidencias.
Se obtuvieron 14 vistas nuevas de referencia (siete páginas en escritorio y móvil),
dos imágenes del gráfico anterior de variaciones y una captura de la portada
publicada correcta. Los intentos iniciales contra la URL anterior se conservan
como comprobaciones históricas, con su alcance indicado.

Problemas de presentación y cobertura encontrados:

- Superficie resumía el cambio entre extremos, sin tabla interanual por campus.
- Los indicadores carecían de tablas anuales visibles y de señales homogéneas de dirección y referencia.
- Matrículas mostraba variaciones precalculadas y redondeadas, sin selector acumulado ni referencia de cero uniforme.
- Las tarjetas no distinguían de forma completa los cambios interanuales y acumulados.
- Varias tablas dependían del formato numérico del navegador o mostraban nombres técnicos sin un criterio común.
- Las emisiones por trabajador necesitaban una identificación más explícita como series exploratorias, distintas de la comparación excluida por SCRUM-60.
- Los enlaces de resultados llevan a un repositorio privado: un visitante ajeno al equipo no puede utilizarlos para reproducir los gráficos. Faltaba una alternativa de descarga.

**No se ha encontrado una incongruencia en los resultados consolidados** del encargo:
los 18 controles del apartado D coinciden con la precisión publicada en los CSV. Se detectó, además, una diferencia entre versiones oficiales de superficie, documentada en el apartado F y en `CONTRASTE_FUENTES_SUPERFICIE.md`. No se han
alterado originales, datasets procesados, scripts analíticos ni tablas de resultados.

## B. Correcciones realizadas

| Archivo o grupo | Cambio y motivo |
| --- | --- |
| `06_dashboard/evolucion.py` (nuevo) | Fórmulas dinámicas, orden temporal, claves únicas, bases por serie y razones explícitas para comparaciones ausentes |
| `06_dashboard/componentes/evolucion.py` (nuevo) | Flechas, porcentajes con signo, referencia anterior/base y tablas semánticas de evolución |
| `06_dashboard/componentes/formato.py` (nuevo) | Formato español uniforme, nulos visibles, redondeo de presentación y copias formateadas sin modificar datos |
| `06_dashboard/componentes/resultados.py` | Paneles de variaciones por indicador, cero de referencia, colores por dirección, tooltip con periodo de referencia y unidades |
| `06_dashboard/paginas/resultados.py` | Energía académica y superficie con tablas; Matrículas con cálculo de precisión completa, selector interanual/acumulado y tabla elegible; descargas CSV |
| `06_dashboard/paginas/contexto.py` | Tres KPI dinámicos con ambas comparaciones, metodología de porcentajes, descargas y conclusiones de superficie calculadas desde fuente |
| `06_dashboard/paginas/exploracion.py` | Evolución del consumo anual por campus, renovables y emisiones exploratorias; bases históricas sin rebase al filtrar y advertencias explícitas |
| `06_dashboard/componentes/ui.py` | Tablas de exploración con formato español determinista |
| `06_dashboard/recursos/dashboard.css` | Tablas alineadas, filas alternas y adaptación a tarjetas en móvil; colores que describen dirección |
| `04_codigo/pruebas/test_evolution_audit.py` (nuevo) | 28 controles nuevos de fórmulas, casos límite, resultados reales, figuras e interacción |
| Pruebas existentes del dashboard | Actualización de expectativas para las tablas formateadas, conservando los controles numéricos de los lectores |
| `04_codigo/pruebas/check_dashboard_browser.py` | Tablet, acumuladas, tabla por indicador, CSV y control de desbordamiento del área principal |
| README principal/dashboard, diccionario y nota en guía anterior | URL vigente, fórmulas, alcance y distinción entre versión pública y cambios locales |

Se conservan las siete rutas, navegación nativa, diseño verde, tipografía,
fotografía real y atribución CC BY. No se cambian dependencias. Se amplían módulos
existentes y se añaden tres componentes pequeños; no se reconstruye la aplicación.

## C. Sistema de porcentajes

- **Interanual** = (valor actual − valor anterior) / valor anterior × 100.
- **Acumulada** = (valor actual − valor base) / valor base × 100.
- **Diferencia absoluta** = valor actual − valor anterior, con la unidad del indicador.
- **Base** = primer valor no ausente del mismo indicador y campus. Si vale cero,
  no se cambia a otra base para fabricar porcentajes.
- Solo hay comparación interanual entre años naturales consecutivos o cursos
  académicos consecutivos. Un hueco temporal o valor ausente la interrumpe.
- Un denominador cero produce «Base cero: porcentaje no definido», incluso 0→0.
  La diferencia absoluta puede seguir definida. Nulo no equivale a cero.
- El primer dato muestra «Año base · sin periodo anterior». El índice base 100 y
  la variación acumulada se calculan con la precisión completa del dato académico.
- Se redondea únicamente la presentación a dos decimales porcentuales, conservando
  la precisión en cálculos y CSV. La acumulada no es la suma de las interanuales.

| Familia | Interanual y acumulada | Periodo y cautela |
| --- | --- | --- |
| Energía UPV por curso | Sí | Diez cursos completos septiembre–agosto |
| Matrículas | Sí | Registros por curso, no personas únicas |
| kWh/matrícula | Sí | Energía y registros del mismo curso, cociente sin redondear |
| Consumo anual registrado por campus | Sí, cada campus | Años naturales 2015–2025; no se equipara al numerador del ratio oficial total/m² |
| Energía total/m² | Sí, cada campus | Años naturales 2019–2024; 2025 separado |
| Electricidad de red/m² | Sí, cada campus | Años naturales 2019–2024; concepto distinto de total |
| Renovable/trabajador | Sí, descriptivas | Cada base histórica es explícita; cambiar periodo visible no rebasa la serie; huecos no se enlazan |
| Emisiones oficiales/trabajador | Sí, exploratorias | No prueban comparabilidad completa del denominador; no reabren SCRUM-60; cero requiere cautela |

Las flechas y signos acompañan al color: azul ↑ aumento, ocre ↓ disminución,
gris → sin cambio, raya — comparación no definida. No se interpreta subida o
bajada como un juicio favorable/desfavorable. Las gráficas de variaciones tienen
un panel por indicador y una línea de 0 %, sin saturar barras con etiquetas.

## D. Validación de resultados consolidados

Valores mostrados con el redondeo del encargo. Los valores exactos y tolerancias
están en `resultados_validados.json` y las fórmulas se contrastan con los CSV.

| Control | Referencia | Obtenido tras corrección | Unidad | Estado |
| --- | ---: | ---: | --- | --- |
| Energía inicial | 44,027 | 44,027 | GWh | Correcto |
| Energía final | 47,047 | 47,047 | GWh | Correcto |
| Cambio energía | +6,86 | +6,86 | % | Correcto |
| Matrículas iniciales | 23.215 | 23.215 | registros | Correcto |
| Matrículas finales | 30.876 | 30.876 | registros | Correcto |
| Cambio matrículas | +33,00 | +33,00 | % | Correcto |
| Intensidad inicial | 1.896,47 | 1.896,47 | kWh/matrícula | Correcto |
| Intensidad final | 1.523,74 | 1.523,74 | kWh/matrícula | Correcto |
| Cambio intensidad | -19,65 | -19,65 | % | Correcto |
| Cambio superficie VERA | -8,00 | -8,00 | % | Correcto |
| Cambio superficie GANDIA | -4,35 | -4,35 | % | Correcto |
| Cambio superficie ALCOI | -15,73 | -15,73 | % | Correcto |
| niveles_por_curso pearson_r | 0,439 | 0,439 | adimensional | Correcto |
| niveles_por_curso r_cuadrado | 0,192 | 0,192 | adimensional | Correcto |
| niveles_por_curso n | 10 | 10 | pares | Correcto |
| cambios_entre_cursos pearson_r | 0,090 | 0,090 | adimensional | Correcto |
| cambios_entre_cursos n | 9 | 9 | pares | Correcto |
| Previsión 2026 | 49.090.662 | 49.090.662 | kWh | Correcto |

Precisiones que evitan confusiones:

- 44.026.553 kWh = 44,026553 GWh → 44,027 GWh.
- 47.047.043 kWh = 47,047043 GWh → 47,047 GWh. En formato español,
  «47.047 GWh» significaría cuarenta y siete mil cuarenta y siete GWh y no se utiliza.
- El cambio energético exacto es aproximadamente +6,860610 %, mostrado como +6,86 %.
- La estadística conserva r=0,438647, R²=0,192411, n=10; diferencias r=0,089994, n=9.
- La previsión suma 49.090.662 kWh = 49,090662 GWh → 49,091 GWh (o 49,09 con dos decimales).
  Sigue siendo ilustrativa, con observaciones solo hasta diciembre de 2025.
- MAE/WAPE se conservan: estacional 393.478,98 kWh/mes y 10,54 %; media doce meses
  611.565,61 kWh/mes y 16,38 %. No son intervalos de confianza.

Vera 2025 (7,30 total frente a 58,80 red kWh/m²) permanece en auditoría separada.
Gandia 2020 conserva 34,00 y 34,08 kWh/m² y su advertencia. No se corrigen por hipótesis.

## E. Pruebas y evidencias

| Comprobación ejecutada | Resultado |
| --- | --- |
| Suite inicial | 98 correctas, 0 fallidas, 0 omitidas |
| Suite final matemática, datos, figuras y AppTest | **126 correctas, 0 fallidas, 0 errores, 0 omitidas** |
| Chrome, siete rutas × cinco resoluciones | **35 casos correctos** con navegación, acceso directo y recarga |
| Grupos de interacción en cinco resoluciones | **30 correctos**, incluidos acumuladas, tablas, filtros, selección vacía, tooltip y descarga CSV |
| Errores JavaScript de página en la pasada local | **0** |
| Capturas finales corregidas | **206 JPEG reales**, 9.898.583 bytes, con manifiesto SHA-256 |
| Integridad original | **112 archivos intactos**, comprobados contra el inventario de hashes |
| Resultados consolidados | **18 controles correctos** con tolerancia de redondeo explícita |
| Web pública vigente | Siete secciones con sus títulos visibles; captura y registro en `antes/publicada_actual.*` |

Resoluciones: 1920×1080, 1366×768, 1280×720, **768×1024 tablet** y 390×844 móvil.
La revisión de capturas confirma legibilidad de tarjetas, tablas y gráficos. La
tabla móvil se muestra como fichas verticales. Una captura inicial del elemento
completo de esa tabla incluía zonas en blanco por el scroll interno de Streamlit;
se sustituyó por dos capturas reales de viewport, inicio y final, y se comprobó
sin modificar el DOM. El comportamiento de la página no precisó un cambio por ello.

En la primera ejecución ampliada hubo **un fallo en un valor esperado de un test
nuevo**: se había transcrito mal un decimal del cambio energético acumulado. Se
corrigió el control usando los kWh iniciales y finales comprobados; no se modificó
el dato ni la fórmula para acomodar ese valor. La ejecución final es la indicada arriba.

Se conservan avisos de ejecución de Streamlit fuera de un servidor en AppTest y
avisos históricos de escapes Markdown en scripts ajenos; no son pruebas omitidas
ni fallos de cálculo. La auditoría de integridad/sintaxis y `git diff --check`
han terminado correctamente: 112 originales intactos, 112 auditorías y 132 filas mensuales; sin errores de espacios. Tras la nota de versiones oficiales se repitieron 28 controles de evolución y 5 de transparencia, todos correctos; no se suman al total de 126 de la suite completa.

Fuentes: 6 enlaces externos respondieron HTTP 200; el portal de matrículas
agotó la petición directa de 20 segundos, aunque su ficha existe y pudo consultarse
mediante la herramienta web. Ocho documentos privados enlazados existen en la
rama de referencia. Los enlaces privados requieren acceso del equipo; las descargas
agregadas evitan que ese acceso sea necesario para reproducir los gráficos.

## F. Incidencias y límites pendientes

1. **La web vigente funciona con la versión anterior a estas correcciones.** Esta fase autoriza commits, push y PR hacia integración; la fusión y promoción a la rama realmente desplegada quedan pendientes de revisión del equipo.
2. El panel de Community Cloud pide iniciar sesión. No se ha comprobado allí la
   rama, commit o Python efectivo del despliegue. El contenido público no permite
   afirmar esas coordenadas. No se ha creado ni eliminado ninguna aplicación.
3. **Diferencias entre publicaciones oficiales de superficie:** el informe ambiental 2025 (p. 44) muestra 74/43 kWh/m² para Alcoi/Gandia 2024 frente a 75/44 en los CSV, y 72 para Vera 2025 frente a 7,30. Su 2025 es parcialmente provisional. La web y este informe distinguen las versiones; hace falta confirmación del proveedor antes de conciliarlas. Véase `CONTRASTE_FUENTES_SUPERFICIE.md`.
4. Convención histórica septiembre–agosto, denominadores oficiales de trabajadores,
   alcance del consumo absoluto frente a energía total/m² y anomalías originales
   conservan las limitaciones ya documentadas. La auditoría no inventa información.
5. El portal de matrículas requiere una comprobación de disponibilidad estable
   cuando responda; no se sustituye su URL oficial por un enlace inventado.
6. La prudencia estadística se mantiene: matrículas no son ocupación diaria,
   correlación no acredita causalidad y una menor intensidad no demuestra eficiencia.

## G. Estado final y reproducción

**La implementación local supera los controles técnicos y está preparada para revisión**, con los resultados y criterios comprobados arriba. La entrega académica definitiva requiere que el equipo acepte explícitamente el uso del CSV congelado con sus limitaciones o concilie las versiones de superficie con el proveedor. No se emite un visto bueno sin reservas sobre la armonización de esas fuentes. La aceptación del equipo y su incorporación autorizada a producción son pasos pendientes. No se acredita una
aprobación académica ni se inventa una rúbrica.

Vista local preparada: <http://127.0.0.1:8513>. Se ejecuta `06_dashboard/app.py`.
Para arrancarla de nuevo desde la raíz cuando el puerto esté libre:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run 06_dashboard/app.py --server.address 127.0.0.1 --server.port 8513
```

La suite completa requiere los intermedios reproducibles documentados en la guía
existente: energía de campus, alumnos, indicadores, energía mensual UPV y comparación
histórica de alineaciones. Después:

```powershell
python -m unittest discover -s 04_codigo/pruebas -p "test_*.py" -v
python 04_codigo/pruebas/check_dashboard_browser.py --url http://127.0.0.1:8513 --output 08_entregas/auditoria_final_20261214/despues
```

El segundo comando necesita Chrome y Playwright 1.64.1, solo para pruebas.
Consultar [comparación visual](COMPARACION_VISUAL.md), `unit_results.json`,
`despues/browser_results.json`, `integridad_originales.json`, `enlaces.json` y
`resultados_validados.json`. No se han cambiado estados de Jira ni solicitado
revisiones a terceros.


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
