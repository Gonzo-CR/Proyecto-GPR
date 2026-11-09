# Auditoría de la web del Sprint 1

La [web de Community Cloud](https://upv-green-campus-gpr.streamlit.app/) servía la interfaz anterior al iniciar esta revisión. GitHub confirmó `c6dac46` en `SCRUM-78-dashboard-exploratorio`, la rama preparada para el despliegue. El panel de Streamlit solicitó autenticación, por lo que la rama y el commit ejecutados en Cloud quedan por confirmar desde la cuenta administradora.

En la versión publicada se abrieron los siete apartados por teclado y funcionó el acceso de portada. Los filtros comprobados mostraron doce meses al seleccionar 2022 y treinta registros al elegir superficie por trabajador.

| Afecta a | Hallazgo y causa | Corrección y comprobación |
| --- | --- | --- |
| Menú superior | En la web publicada, el centro de los siete enlaces recibe el impacto en la cabecera fija y transparente `stHeader`. La regla antigua daba altura cero a la cabecera, pero seguía cubriendo el menú. | Se oculta la cabecera que solapaba el menú. En la versión local corregida, los siete enlaces reciben el clic y abren su sección. |
| Menú, portada e historial | Los enlaces HTML `?vista=…` recargaban el marco de Streamlit. Al abrir Campus, la dirección de la pestaña seguía en Inicio. Recargar la pestaña devolvía a Inicio. | Las páginas se registran con `st.Page` y `st.navigation`. El menú, el botón y las tarjetas usan `st.page_link`. En local funcionan Atrás, la recarga y las rutas directas. Los marcadores antiguos siguen resolviéndose mediante `st.switch_page`. |
| Fuentes y textos | La etiqueta «396 meses por campus» confundía el total de filas con la cobertura de cada campus. Algunas etiquetas omitían la referencia a superficie construida o a gases de efecto invernadero. | Se indica que son 396 registros, 132 por campus. Se aclaran los nombres de electricidad de red, emisiones y matrículas. Se abrieron los tres enlaces oficiales de la UPV. |
| Indicadores y móvil | El formato de dos decimales del tooltip redondeaba mediciones pequeñas de emisiones indirectas. | El tooltip muestra hasta cinco decimales en indicadores, la precisión máxima registrada. Se espacian las etiquetas del eje anual. El menú ocupa varias filas en pantallas estrechas y mantiene un área de clic de 44 px. |

## Gráficas y datos

Los CSV de ejecución están en `03_datos_procesados/integracion/`. Se comprobaron las claves y el orden cronológico de las series. Los colores se reutilizan en todas las vistas de campus. Cada tooltip identifica la serie, el periodo y la unidad. El Excel maestro entregado se inspeccionó fuera del repositorio. Coinciden diez pares de curso y matrícula de ambas hojas con el CSV de ejecución y no apareció un marcador aislado con valor 42.

| Gráfica | CSV y campos de origen | Unidad | Resultado de la revisión |
| --- | --- | --- | --- |
| Histórico mensual UPV | `energia_mensual_upv_normalizada.csv`, `anio`, `mes`, `energia_kwh` | kWh | 132 meses ordenados, de 2015 a 2025. |
| Barras del año seleccionado | Mismo CSV y campos del histórico UPV | kWh | Doce barras con los valores del año elegido. Probado con 2022. |
| Comparativa mensual de campus | `energia_mensual_campus_normalizada.csv`, `anio`, `mes`, `campus`, `energia_kwh` | kWh | 396 registros. El filtro permite aislar Gandia y vaciar la selección. |
| Comparativa anual de campus | `dataset_anual_campus.csv`, `anio`, `campus`, `energia_anual_kwh` | kWh | 33 valores anuales ya registrados. El filtro de campus se aplica a esta serie. |
| Paneles de Vera, Gandia y Alcoi | Mismos campos de la comparativa mensual por campus | kWh | Un panel por campus con doce puntos del año elegido. Cada panel indica que su escala es independiente. |
| Consumo total por superficie construida | `dataset_anual_campus.csv`, `anio`, `campus`, `energia_total_kwh_m2` | kWh/m² | 21 registros disponibles desde 2019. |
| Electricidad de red por superficie construida | Mismo CSV, `anio`, `campus`, `energia_red_kwh_m2` | kWh/m² | 33 registros en una serie propia. |
| Energía renovable por trabajador | Mismo CSV, `anio`, `campus`, `renovable_kwh_trabajador` | kWh/trabajador | 19 registros y huecos según el campus. |
| Emisiones indirectas por trabajador | Mismo CSV, `anio`, `campus`, `emisiones_indirectas_tco2e_trabajador` | t CO₂e/trabajador | 24 registros desde 2018. Se mantienen los decimales del tooltip. |
| Emisiones directas por trabajador | Mismo CSV, `anio`, `campus`, `emisiones_directas_tco2e_trabajador` | t CO₂e/trabajador | 33 registros y una serie separada de las indirectas. |
| Superficie construida por trabajador | Mismo CSV, `anio`, `campus`, `superficie_m2_trabajador` | m²/trabajador | 30 registros. La gráfica conserva el hueco de 2020. |
| Matrículas por curso | `dataset_maestro_upv_anual.csv`, `curso_inicio`, `matriculas_inicio` | matrículas | Diez cursos de 2015-16 a 2024-25. El recuento se presenta por titulación y centro. |

## Archivos y comprobaciones

- `app.py`, `vistas/` y `componentes/ui.py` definen las rutas y los enlaces nativos.
- `paginas/contexto.py`, `paginas/exploracion.py`, `componentes/charts.py` y `recursos/dashboard.css` contienen las correcciones de contenido, presentación y gráficos.
- `04_codigo/pruebas/test_streamlit_mvp.py` comprueba navegación entre páginas, datos, filtros y enlaces antiguos con AppTest. `04_codigo/pruebas/check_dashboard_browser.py` comprueba clics reales, portada, filtro anual, historial, recarga y menú móvil.
- La corrección se entrega en una rama de revisión. El responsable debe confirmar la rama en el panel de Streamlit, incorporar el PR a esa rama y repetir en Cloud los clics, los filtros y la recarga. La confirmación del despliegue y la revisión de sus registros quedan pendientes.
