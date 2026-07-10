# PharmaDemand Intelligence

Demostración de análisis y predicción de demanda para distribución farmacéutica mediante datos sintéticos.

## Estado

Proyecto en fase inicial. Consulta `ROADMAP.md` y `TASKS.md`.

## Coordinación

El proyecto utiliza revisión cruzada entre Codex y Claude. Las normas comunes están en `PROJECT_RULES.md`.

## Instalación

Requiere Python 3.12 o compatible.

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate

pip install -e ".[dev]"
```

## Generador de datos sintéticos (T-001)

Genera un catálogo ficticio de productos y farmacias, y dos años completos
de factores externos diarios para la Región de Murcia. Ninguno de los
datos representa productos, farmacias o información real; no se atribuyen
a Hefame.

Ejecución con valores por defecto (semilla 42, años 2024-2025):

```bash
python -m pharma_demand.synthetic_data.generate
```

También disponible como comando instalado:

```bash
generate-synthetic-data
```

Opciones disponibles:

```bash
generate-synthetic-data --seed 123 --start-year 2023 --num-years 2 --output-dir data/raw
```

Esto escribe tres ficheros CSV en `data/raw/` (no versionados):

- `products.csv`: 20 productos ficticios en 5 categorías (antialérgicos,
  antigripales, protección solar, digestivos, analgésicos).
- `pharmacies.csv`: 25 farmacias ficticias en zonas urbana, rural y costera.
- `external_factors.csv`: factores diarios (temperatura, precipitación,
  índice UV, nivel de polen, festivo y temporada) para el rango de años
  configurado.

La generación es reproducible: la misma semilla produce siempre los
mismos resultados. El catálogo de productos y farmacias es fijo
(no depende de la semilla) para que tareas futuras (demanda, inventario)
puedan referenciar los mismos identificadores.

## Pruebas y control de calidad

```bash
pytest
ruff check .
```
