# Revisión del diseño de la web

La portada coloca el objetivo del equipo junto a la fotografía de Vera. La tipografía de los títulos y el fondo claro mantienen la misma jerarquía en las siete páginas. La paleta combina verde oscuro y salvia con los colores de las series que ya usaba el proyecto. En la cabecera, una marca tipográfica identifica el trabajo y el menú horizontal conserva los enlaces nativos de Streamlit.

El periodo, la unidad y el número de observaciones acompañan cada gráfica. La explicación breve aparece junto al título y el detalle se consulta en «Datos del gráfico». En Fuentes, la lista de archivos evita que el nombre de cada CSV quede partido en una tabla de columnas estrechas. En Próximos pasos, dos bloques distinguen el trabajo realizado de los análisis propuestos.

## Capturas de referencia

Las comparativas reúnen capturas reales de Chrome, obtenidas en la misma copia local antes y después del cambio. Las de escritorio se tomaron a 1440 × 960 px y las móviles a 390 × 844 px. Cada fila compara la misma sección. La versión base corresponde al commit `9a0d9ea` de la rama del dashboard.

- [Antes y después en escritorio](comparativas/escritorio.jpg)
- [Antes y después en móvil](comparativas/movil.jpg)

Se probaron los siete enlaces del menú, la portada, los accesos de sección, el filtro de año, la recarga y los marcadores antiguos. También se abrieron directamente las siete rutas para comprobar que cargan los estilos. Las pruebas de datos cubren los filtros de campus e indicadores y la conservación de los valores y las ausencias.

En la primera revisión visual el texto del botón de portada heredaba el color oscuro de Streamlit. Se corrigió su contraste y se redujo el tamaño de los subtítulos de Fuentes en móvil.

La revisión queda preparada en GitHub. La comprobación del rediseño en Community Cloud corresponde a la revisión posterior al despliegue aprobado.
