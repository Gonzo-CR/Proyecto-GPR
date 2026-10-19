# SCRUM-25 — Política de auditoría de calidad de datos

## Decisión acordada: estrategia A

Las anomalías se detectan, se registran y se señalan, **sin alterar los valores originales**. Una observación atípica o una clave candidata repetida no implica necesariamente que un dato sea incorrecto.

- No editar, eliminar ni sobrescribir archivos de `01_datos_originales/`.
- No imputar datos faltantes con cero ni otros valores sin un acuerdo metodológico posterior.
- No eliminar registros por claves candidatas repetidas sin revisar su significado.
- No asignar campus desconocidos ni unir automáticamente cursos académicos con años naturales.
- Registrar cada hallazgo con archivo, clave o periodo afectado, regla de comprobación y posible efecto sobre la integración.
- Separar resultados de comprobación técnica de las decisiones de interpretación científica.
- Solicitar acuerdo del equipo antes de implementar reglas de limpieza que modifiquen, filtren, completen o agreguen información ambigua.

## Evidencia inicial reproducida por el equipo

Ejecución local comunicada por una integrante del equipo de:

```bash
python 04_codigo/pruebas/test_master_readiness.py
python 04_codigo/auditoria/audit_master_readiness.py
```

Resultado comunicado: cuatro pruebas correctas; 132 observaciones mensuales UPV, 396 mensuales por campus, 11 anuales UPV y 33 anuales por campus, sin duplicados de clave ni errores detectados en esas familias; reconciliación energética anual sin discrepancias; una repetición de clave candidata en alumnado.

El diagnóstico se guarda en `05_resultados/informes_auditoria/master_readiness.json`. **Este informe no prueba por sí solo que todas las unidades, los límites temporales, las definiciones y las correspondencias entre fuentes sean válidos**.

## Cuestiones pendientes de decisión conjunta

1. Cómo relacionar cursos académicos con años naturales para energía por matrícula.
2. Cómo mapear centros educativos a campus en casos ambiguos.
3. Qué representar como ausencia (NA) y cómo mostrarla en resultados y dashboard.
4. Cómo presentar emisiones indirectas próximas a cero tras cambios contables.
5. Si y cómo calcular indicadores UPV a partir de intensidades por trabajador de cada campus (no realizar medias simples sin ponderaciones válidas).

Hasta decidir estos puntos, la auditoría debe informar sin corregir ni inferir valores.
