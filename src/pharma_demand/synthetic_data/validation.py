"""Validaciones de integridad para los datos sinteticos generados.

Cada funcion levanta ValueError con un mensaje descriptivo en cuanto
encuentra el primer problema. Se usan tanto en pruebas como desde la CLI
de generacion, para garantizar que nunca se escriban datos invalidos.
"""

from __future__ import annotations

import re
from collections import Counter
from datetime import timedelta

from pharma_demand.synthetic_data.external_factors import (
    POLLEN_LEVEL_MAX,
    POLLEN_LEVEL_MIN,
    PRECIPITATION_MAX_MM,
    PRECIPITATION_MIN_MM,
    TEMPERATURE_MAX_C,
    TEMPERATURE_MIN_C,
    UV_INDEX_MAX,
    UV_INDEX_MIN,
    DailyExternalFactors,
)
from pharma_demand.synthetic_data.pharmacies import ZONES, Pharmacy
from pharma_demand.synthetic_data.products import CATEGORY_LABELS, Product
from pharma_demand.synthetic_data.seasons import SEASONS

_PRODUCT_ID_PATTERN = re.compile(r"^PRD-\d{3}$")
_PHARMACY_ID_PATTERN = re.compile(r"^FAR-\d{3}$")

EXPECTED_PRODUCT_COUNT = 20
EXPECTED_PHARMACY_COUNT = 25
EXPECTED_CATEGORY_COUNT = 5


def validate_products(products: list[Product]) -> None:
    """Valida identificadores, categorias y precios del catalogo de productos."""
    if len(products) != EXPECTED_PRODUCT_COUNT:
        raise ValueError(
            f"se esperaban {EXPECTED_PRODUCT_COUNT} productos, se recibieron {len(products)}"
        )

    ids = [p.product_id for p in products]
    _assert_unique(ids, "product_id")

    valid_categories = set(CATEGORY_LABELS.values())
    if len(valid_categories) != EXPECTED_CATEGORY_COUNT:
        raise ValueError("el numero de categorias configuradas no es 5")

    category_counts: Counter[str] = Counter()
    for product in products:
        if not _PRODUCT_ID_PATTERN.match(product.product_id):
            raise ValueError(f"product_id con formato invalido: {product.product_id!r}")
        if product.category not in valid_categories:
            raise ValueError(f"categoria de producto invalida: {product.category!r}")
        if not product.name.strip():
            raise ValueError(f"producto sin nombre: {product.product_id!r}")
        if product.unit_price_eur <= 0:
            raise ValueError(
                f"precio imposible para {product.product_id!r}: {product.unit_price_eur}"
            )
        category_counts[product.category] += 1

    for category, count in category_counts.items():
        if count != EXPECTED_PRODUCT_COUNT // EXPECTED_CATEGORY_COUNT:
            raise ValueError(
                f"la categoria {category!r} tiene {count} productos, se esperaban "
                f"{EXPECTED_PRODUCT_COUNT // EXPECTED_CATEGORY_COUNT}"
            )


def validate_pharmacies(pharmacies: list[Pharmacy]) -> None:
    """Valida identificadores, zonas y municipios del catalogo de farmacias."""
    if len(pharmacies) != EXPECTED_PHARMACY_COUNT:
        raise ValueError(
            f"se esperaban {EXPECTED_PHARMACY_COUNT} farmacias, se recibieron {len(pharmacies)}"
        )

    ids = [p.pharmacy_id for p in pharmacies]
    _assert_unique(ids, "pharmacy_id")

    valid_zones = set(ZONES)
    seen_municipalities: set[str] = set()
    for pharmacy in pharmacies:
        if not _PHARMACY_ID_PATTERN.match(pharmacy.pharmacy_id):
            raise ValueError(f"pharmacy_id con formato invalido: {pharmacy.pharmacy_id!r}")
        if pharmacy.zone not in valid_zones:
            raise ValueError(f"zona de farmacia invalida: {pharmacy.zone!r}")
        if not pharmacy.name.strip():
            raise ValueError(f"farmacia sin nombre: {pharmacy.pharmacy_id!r}")
        if not pharmacy.municipality.strip():
            raise ValueError(f"farmacia sin municipio: {pharmacy.pharmacy_id!r}")
        seen_municipalities.add(pharmacy.municipality)

    if len({p.zone for p in pharmacies}) != len(valid_zones):
        raise ValueError("no estan representadas las 3 zonas (urbana, rural, costera)")


def validate_external_factors(
    factors: list[DailyExternalFactors], expected_num_years: int
) -> None:
    """Valida fechas, cobertura temporal y rangos de los factores externos."""
    if not factors:
        raise ValueError("no se generaron factores externos")

    dates = [f.day for f in factors]
    if len(set(dates)) != len(dates):
        raise ValueError("hay fechas duplicadas en los factores externos")

    sorted_dates = sorted(dates)
    if sorted_dates != dates:
        raise ValueError("los factores externos no estan ordenados por fecha")

    for previous, current in zip(sorted_dates, sorted_dates[1:], strict=False):
        if current - previous != timedelta(days=1):
            raise ValueError(f"hay un hueco en la serie temporal entre {previous} y {current}")

    years_present = {d.year for d in dates}
    if len(years_present) != expected_num_years:
        raise ValueError(
            f"se esperaban {expected_num_years} anos completos, se encontraron "
            f"{len(years_present)}"
        )
    for year in years_present:
        days_in_year = sum(1 for d in dates if d.year == year)
        expected_days = 366 if (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)) else 365
        if days_in_year != expected_days:
            raise ValueError(
                f"el ano {year} tiene {days_in_year} dias, se esperaban {expected_days}"
            )

    valid_seasons = set(SEASONS)
    for entry in factors:
        if not (TEMPERATURE_MIN_C <= entry.temperature_c <= TEMPERATURE_MAX_C):
            raise ValueError(
                f"temperatura imposible en {entry.day}: {entry.temperature_c}"
            )
        if not (PRECIPITATION_MIN_MM <= entry.precipitation_mm <= PRECIPITATION_MAX_MM):
            raise ValueError(
                f"precipitacion imposible en {entry.day}: {entry.precipitation_mm}"
            )
        if not (UV_INDEX_MIN <= entry.uv_index <= UV_INDEX_MAX):
            raise ValueError(f"indice UV imposible en {entry.day}: {entry.uv_index}")
        if not (POLLEN_LEVEL_MIN <= entry.pollen_level <= POLLEN_LEVEL_MAX):
            raise ValueError(f"nivel de polen imposible en {entry.day}: {entry.pollen_level}")
        if not isinstance(entry.is_holiday, bool):
            raise ValueError(f"is_holiday debe ser booleano en {entry.day}")
        if entry.season not in valid_seasons:
            raise ValueError(f"temporada invalida en {entry.day}: {entry.season!r}")


def _assert_unique(values: list[str], field_name: str) -> None:
    counts = Counter(values)
    duplicates = [value for value, count in counts.items() if count > 1]
    if duplicates:
        raise ValueError(f"valores duplicados en {field_name}: {duplicates}")
