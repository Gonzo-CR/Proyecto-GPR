# SCRUM-26 — Preparación técnica de consumo energético mensual por campus

## Alcance de esta primera entrega

Se implementa `04_codigo/limpieza/prepare_energy_campus.py` para leer las fuentes mensuales originales por campus y producir, sin modificar originales:

- `02_datos_intermedios/limpieza/energia_mensual_campus_normalizada.csv` — filas mensuales con año, mes, campus, consumo en kWh y procedencia exacta.
- `02_datos_intermedios/limpieza/energia_anual_campus_desde_meses.csv` — suma de meses por año/campus, **solo si no hay incidencias estructurales ni diferencias respecto a la fuente anual oficial**.
- `05_resultados/informes_auditoria/limpieza_energia_campus_observaciones.csv` — observaciones detectadas (sin cambios automáticos).

Los archivos de salida se generan localmente. No se editan ni eliminan archivos de `01_datos_originales/`.

## Decisiones implementadas y límites

- Se convierten las representaciones numéricas originales con coma decimal.
- Se emplea únicamente el mapeo explícito y conocido de alias de campus, como `ALCOI` / `Alcoy`; cualquier otro nombre se deja visible y se notifica.
- No se eliminan registros repetidos de la salida mensual; si se detectan claves duplicadas, no se publica una agregación anual potencialmente inflada.
- El valor energético de origen es `kWh`, sin reinterpretaciones.
- No se asignan cursos académicos a años naturales.
- No se rellenan huecos, no se imputan ceros y no se crean indicadores a partir de medias de campus.
- Esta entrega prepara **solo energía mensual por campus**; NO supone una integración completa del conjunto de datos.

## Ejecución local

Desde la raíz del proyecto, con `.venv` activado:

```bash
python 04_codigo/pruebas/test_prepare_energy_campus.py
python 04_codigo/limpieza/prepare_energy_campus.py
```

Los tests verifican el parseo numérico, la no eliminación de filas, la identificación de claves repetidas, las diferencias entre totales y, finalmente, la conciliación contra los archivos reales.

## Verificación de aceptación pendiente

La implementación está subida al branch `SCRUM-26-limpieza-energia-campus`; queda pendiente validar la ejecución real en la máquina del equipo y revisar las tres salidas antes de abrir una PR o integrar los datos finales.

Este trabajo utiliza como punto de partida `SCRUM-25-auditoria-calidad`, que todavía está pendiente de integración en las ramas principales del equipo.
