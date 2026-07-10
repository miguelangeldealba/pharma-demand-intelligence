# Tareas

## En curso

### T-001 — Generador inicial de datos sintéticos

- **Implementador:** Claude
- **Revisor:** Codex
- **Estado:** Pendiente de asignar a Claude
- **Alcance:** configuración del proyecto, catálogo de productos, farmacias y factores externos.

#### Criterios de aceptación

- Configuración mínima mediante `pyproject.toml`.
- Semilla configurable y resultado reproducible.
- 20 productos ficticios en 5 categorías.
- 25 farmacias ficticias con zonas urbana, rural y costera.
- Dos años de factores externos diarios para Murcia.
- Validaciones de identificadores, fechas, categorías y valores imposibles.
- Pruebas con pytest.
- `pytest` y `ruff check .` sin errores.
- Instrucciones de ejecución en README.

#### Fuera de alcance

- Ventas, inventario, predicción, API y dashboard.

## Siguientes

### T-002 — Demanda sintética

- **Implementador:** Codex
- **Revisor:** Claude
- **Estado:** Bloqueada por T-001

### T-003 — Inventario y roturas de stock

- **Implementador:** Claude
- **Revisor:** Codex
- **Estado:** Bloqueada por T-002
