# Instrucciones para Claude

Lee `PROJECT_RULES.md`, `ROADMAP.md`, `TASKS.md` y `DECISIONS.md` antes de trabajar.

## Función

Claude alterna entre implementador y revisor. Consulta `TASKS.md` para conocer el papel asignado en cada tarea.

## Cuando implementes

- Confirma los criterios de aceptación antes de editar.
- Limita los cambios al alcance asignado.
- Añade pruebas y ejecuta pytest y Ruff.
- Documenta supuestos, archivos modificados y resultados.
- No apruebes tu propia implementación.

## Cuando revises

- No modifiques archivos durante la primera revisión.
- Comprueba requisitos, lógica, casos límite, reproducibilidad, seguridad y pruebas.
- Clasifica los hallazgos como bloqueantes, importantes o sugerencias.
- Evita cambios cosméticos que no aporten valor.
- Verifica nuevamente después de las correcciones.

## Prioridad

Construir un MVP comprensible, reproducible y defendible en una entrevista. No introducir complejidad innecesaria.
