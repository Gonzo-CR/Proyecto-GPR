# Definition of Done

Propuesta del 2026-10-14 para aprobar por Jorge, Gonzalo y Hemma.
No se ha adoptado ni guardado en Jira. Referencia: SCRUM-23.

Una tarea puede proponerse como Finalizada cuando cumple sus criterios de
aceptacion y las condiciones que corresponden al tipo de entregable:

1. El entregable acordado existe, esta enlazado y corresponde al alcance.
   Las carpetas vacias o un nombre de archivo no bastan.
2. Otra persona del equipo revisa el contenido y deja constancia del acuerdo.
   Los borradores conservan su estado de propuesta hasta ser aceptados.
3. El cambio tecnico esta en una PR revisada y fusionada en la rama acordada.
   El objetivo final es mantener `main` estable. Una PR abierta es evidencia
   de trabajo, no de finalizacion.
4. Los datos incluyen fuente, periodo, granularidad, unidades, licencia,
   fecha de descarga y limitaciones. Los originales conservan su contenido.
5. Las formulas usan denominadores y periodos compatibles. Se comprueban
   conversiones de unidades y claves de integracion. No se calculan ratios
   cuando faltan los datos necesarios.
6. Los scripts se ejecutan con las dependencias documentadas y superan las
   comprobaciones adecuadas. El resultado se reproduce desde los originales
   sin rutas personales ni credenciales en archivos.
7. Los graficos y el dashboard se contrastan con datos preparados. Se prueban
   filtros, selecciones sin datos y los casos de error relevantes. Los datos
   ilustrativos se identifican y no se presentan como estadisticas oficiales.
8. Las limitaciones y decisiones pendientes estan documentadas. Si afectan
   a un criterio de aceptacion, la tarea no se cierra por cumplir otros puntos.

Una tarea documental requiere verificar exactitud, fuentes, coherencia,
enlaces y revision del equipo. No requiere pruebas de software por defecto.
Un incremento funcional requiere una demostracion con datos reales.

## Actualizacion de Jira

Actualizar Jira manualmente segun el trabajo real, despues de revisar la
evidencia. Crear una rama, un commit o una PR no cambia automaticamente el
estado. No utilizar comandos Smart Commit para cerrar tareas.

## Preparacion recomendada

Antes de iniciar: descripcion entendible, criterio de aceptacion, entregable
y responsable acordados, dependencias conocidas y estimacion de la Feature
cuando sea necesaria para planificar. Es una ayuda breve para el equipo.

## Ajuste a las prácticas oficiales, 18/10/2026

PL4 no exige Story Points. La estimación con Planning Poker corresponde a PL7,
al planificar el segundo Sprint. Su ausencia no impide aceptar una tarea del
primero. Tampoco constituye por sí misma una falta de preparación.

El equipo debe revisar disponibilidad y alcance aunque no utilice puntos.
Una tarea documental usa criterios proporcionales; un incremento del producto
requiere demostrar valor con datos reales. La docente valida el alcance como
Product Owner según la guía docente. Esta DoD sigue siendo una propuesta.
