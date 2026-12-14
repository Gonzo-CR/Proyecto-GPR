# Pruebas del dashboard final

Fecha: 13/12/2026. Ejecución local con Python 3.12.14, Streamlit 1.57.0,
pandas 2.3.3, Plotly 6.5.2 y openpyxl 3.1.5. El workflow utiliza Python 3.11.
Los resultados verificables están en `unit_results.json` y `browser_results.json`.
La ejecución local no acredita que el producto ya esté publicado.

## Suite automática

**98 correctas, 0 fallidas, 0 errores y 0 omitidas.** Incluye 22 pruebas nuevas
de lectores, cálculos, gráficos e interacción final, además de las existentes.
Se han mantenido los controles de integridad, temporalidad y resultados de los compañeros.

| Grupo | Evidencia |
| --- | --- |
| Preparación e integración | Parseo español, claves, meses, matrículas desde 10 originales, reconciliación y normalización |
| Académico | 10 cursos × 12 meses sin repeticiones; Sep–Ago correcto; totales coinciden con 132 meses originales filtrados |
| Comparación | Cocientes, base 100 y variaciones coinciden con SCRUM-58 y su precisión publicada |
| Superficie | Cobertura 2019–2024, tres campus, conceptos separados, alertas Gandia 2020/Vera 2025 y exclusión de 2025 |
| Estadística | Pearson, R², pendiente e intercepto contrastados con pares de SCRUM-65; n=10/9 y diferencias absolutas |
| Previsión | Antifuga temporal, 48 meses por modelo, métricas reproducidas, 12 meses previstos no observados, suma y repetición estacional |
| Gráficos | Columnas, ejes, unidades, valores, filtro y recta versionada; gaps conservados, previsión discontinua sin intervalos inventados |
| Aplicación | Siete rutas, histórico conservado, todos los modos nuevos, año/campus/indicador, selección vacía, tablas y marcadores antiguos |
| Fuentes | Contratos y advertencias SCRUM-81; texto actualizado al lector académico realmente utilizado |

### Las dos omisiones anteriores

`test_current_input_coverage` y `test_current_coverage_and_student_totals` requieren
intermedios reproducibles ignorados por Git. En la primera pasada se omitieron;
tras ejecutar los scripts de preparación y comparación ambas pasan. El workflow
ya prepara esos prerrequisitos. La vista del Sprint 1 sigue accesible y la web
final no depende del maestro anual antiguo para normalizar por matrícula.

La primera pasada también detectó una discrepancia literal en el test de fuentes:
se conservaba el sentido de exclusión de SCRUM-60 con otra expresión. Se ha hecho
explícito «fuera del análisis comparativo» y la suite final pasa. El test obsoleto
que exigía que la web NO integrase SCRUM-58 se ha sustituido por el contrato de
la integración final; se conservan las comprobaciones de periodos y anomalías.

## Navegador real

Chrome mediante Playwright 1.64.1, exclusivamente contra `127.0.0.1:8510`.
Resoluciones: **1920×1080, 1366×768, 1280×720 y 390×844**.
El reporte JSON registra cada ruta/tamaño y los grupos de interacción. Las
capturas se guardan en `CAPTURAS/`: viewport real y elementos de gráfico completos.

El script verifica siete enlaces del menú, título, carga de SVG Plotly,
ausencia de desbordamiento horizontal del documento, navegación nativa, acceso
directo y recarga. Recorre los análisis de energía, cambia año y prueba un tooltip
real; cambia superficie total/red, vacía campus y recupera una selección; conserva
el histórico mensual/anual; recorre indicadores ambientales y modos de matrícula;
cambia estadística de niveles a diferencias, abre fuentes, prueba accesos de
portada, Atrás y el marcador `?vista=matriculas`.

Durante la preparación del guion se ajustaron selectores a los nombres accesibles
de Streamlit 1.57 (incluyen selección e iconos), la espera de final de ejecución y
el hover sobre la capa de Plotly. Las pasadas incompletas no se contabilizan como
pruebas visuales correctas. Resultado final: **28 casos de ruta/resolución y 20 grupos de interacción correctos; 0 fallidos, 0 omitidos y 0 errores JavaScript de página**. Son categorías separadas de las 98 pruebas unitarias/AppTest. Se incluyen 152 imágenes JPEG reales (7,24 MB decimales) y un manifiesto de hashes. La revisión de capturas confirma leyendas, ejes y textos legibles en escritorio y móvil; se conserva el menú horizontal con salto de línea en móvil.

## Controles adicionales

- Auditoría: **112 originales descargados y legibles**.
- `validate_repository.py`: **112 hashes originales intactos, 112 auditorías,
  132 filas mensuales**, sintaxis y revisión de rutas personales/credenciales.
- `git diff --check`: sin errores de espacios; los avisos LF/CRLF de Windows no
  representan alteración de CSV (se preservan sus bytes).
- Los scripts existentes producen avisos `SyntaxWarning` por escapes Markdown;
  las pruebas no fallan por ellos y no se cambia ese análisis ajeno.
- Checks remotos: consultar el PR y GitHub Actions; una pasada local no equivale
  a una pasada remota. Su estado final se informa en el PR.

## Límite de aceptación

La revisión visual por Jorge, Gonzalo y Hemma sigue siendo necesaria. El panel
privado de Streamlit no está autenticado en esta sesión; tras una publicación
autorizada hay que repetir las comprobaciones en la URL pública. Esta tarea no
cambia estados de Jira ni acredita aceptación de la profesora.
