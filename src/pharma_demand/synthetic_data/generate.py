"""CLI para generar y validar el conjunto completo de datos sinteticos.

Escribe tres ficheros CSV en ``data/raw/``: ``products.csv``,
``pharmacies.csv`` y ``external_factors.csv``.
"""

from __future__ import annotations

import argparse
import csv
from dataclasses import asdict
from datetime import date
from pathlib import Path

from pharma_demand.synthetic_data.config import (
    DEFAULT_NUM_YEARS,
    DEFAULT_SEED,
    DEFAULT_START_DATE,
    GenerationConfig,
)
from pharma_demand.synthetic_data.external_factors import (
    DailyExternalFactors,
    generate_external_factors,
)
from pharma_demand.synthetic_data.pharmacies import Pharmacy, generate_pharmacies
from pharma_demand.synthetic_data.products import Product, generate_products
from pharma_demand.synthetic_data.validation import (
    validate_external_factors,
    validate_pharmacies,
    validate_products,
)

DEFAULT_OUTPUT_DIR = Path("data/raw")


def _write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        raise ValueError(f"no hay filas que escribir en {path}")
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def generate_all(
    config: GenerationConfig,
) -> tuple[list[Product], list[Pharmacy], list[DailyExternalFactors]]:
    """Genera y valida productos, farmacias y factores externos."""
    products = generate_products()
    validate_products(products)

    pharmacies = generate_pharmacies()
    validate_pharmacies(pharmacies)

    external_factors = generate_external_factors(config)
    validate_external_factors(external_factors, expected_num_years=config.num_years)

    return products, pharmacies, external_factors


def write_datasets(
    products: list[Product],
    pharmacies: list[Pharmacy],
    external_factors: list[DailyExternalFactors],
    output_dir: Path,
) -> None:
    """Escribe los tres datasets como CSV en ``output_dir``."""
    _write_csv(output_dir / "products.csv", [asdict(p) for p in products])
    _write_csv(output_dir / "pharmacies.csv", [asdict(p) for p in pharmacies])
    _write_csv(
        output_dir / "external_factors.csv",
        [
            {
                "date": entry.day.isoformat(),
                "temperature_c": entry.temperature_c,
                "precipitation_mm": entry.precipitation_mm,
                "uv_index": entry.uv_index,
                "pollen_level": entry.pollen_level,
                "is_holiday": entry.is_holiday,
                "season": entry.season,
            }
            for entry in external_factors
        ],
    )


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Genera datos sinteticos ficticios de productos, farmacias y "
        "factores externos para la Region de Murcia."
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=DEFAULT_SEED,
        help=f"Semilla de aleatoriedad (por defecto: {DEFAULT_SEED})",
    )
    parser.add_argument(
        "--start-year",
        type=int,
        default=DEFAULT_START_DATE.year,
        help=f"Primer ano a generar (por defecto: {DEFAULT_START_DATE.year})",
    )
    parser.add_argument(
        "--num-years",
        type=int,
        default=DEFAULT_NUM_YEARS,
        help=f"Numero de anos completos a generar (por defecto: {DEFAULT_NUM_YEARS})",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help=f"Directorio de salida para los CSV (por defecto: {DEFAULT_OUTPUT_DIR})",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = _parse_args(argv)
    config = GenerationConfig(
        seed=args.seed,
        start_date=date(args.start_year, 1, 1),
        num_years=args.num_years,
    )
    products, pharmacies, external_factors = generate_all(config)
    write_datasets(products, pharmacies, external_factors, args.output_dir)
    print(
        f"Generados {len(products)} productos, {len(pharmacies)} farmacias y "
        f"{len(external_factors)} dias de factores externos en {args.output_dir}"
    )


if __name__ == "__main__":
    main()
