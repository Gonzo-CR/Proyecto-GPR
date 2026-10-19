# SCRUM-26 — Normalización conservadora de matrículas

## Alcance

`04_codigo/limpieza/prepare_students.py` lee las diez fuentes originales de matrículas de `01_datos_originales/universidad/alumnos_matriculados/` y exporta cada registro a `02_datos_intermedios/limpieza/alumnos_matriculados_normalizados.csv` sin modificar ni sobrescribir originales.

Columnas: `curso_academico`, `cod_ruct`, `titulacion`, `centro`, `matriculas`, `archivo_origen`, `fila_origen`. Los códigos se tratan como texto, los recuentos se validan como enteros no negativos y el curso permanece expresado como `YYYY-YY`.

## Decisiones aplazadas

- **Sin cruce con años naturales:** no se asigna `2019-20` a `2019` ni a `2020`.
- **Sin asignación de campus:** no se deduce el campus a partir de `CENTRO`.
- **Sin eliminación de claves repetidas:** se preservan las filas; el informe documenta repeticiones de `(CURSO, COD_RUCT, CENTRO)`.
- **Sin recuento de personas únicas:** `matriculas` se interpreta como matrículas por titulación, no como estudiantes distintos.
- **Sin imputación:** las filas que no pueden convertirse se registran íntegramente como excepciones en `05_resultados/informes_auditoria/limpieza_alumnos_observaciones.json`. La salida intermedia no se considera integrada ni lista para responder la pregunta de investigación.

## Ejecución local

```bash
python 04_codigo/pruebas/test_prepare_students.py
python 04_codigo/limpieza/prepare_students.py
```

Valores de referencia del inventario: 10 archivos, 1173 filas y una clave candidata repetida. Estos son valores **esperados**, pendientes de confirmación mediante las nuevas pruebas locales.

## Siguiente reunión metodológica

Antes de calcular energía por matrícula o por campus, acordar por escrito:

1. Método de correspondencia entre curso académico y año natural (y posible análisis de sensibilidad).
2. Tratamiento de matrícula múltiple y límites de cobertura poblacional.
3. Política documentada de `CENTRO` a campus para estudios compartidos o de doble titulación.
4. Etiquetado explícito de `kWh/matrícula` frente a `kWh/estudiante único`.
