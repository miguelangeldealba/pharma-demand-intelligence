from dataclasses import replace
from datetime import date

import pytest

from pharma_demand.synthetic_data.config import GenerationConfig
from pharma_demand.synthetic_data.external_factors import generate_external_factors
from pharma_demand.synthetic_data.pharmacies import generate_pharmacies
from pharma_demand.synthetic_data.products import generate_products
from pharma_demand.synthetic_data.validation import (
    validate_external_factors,
    validate_pharmacies,
    validate_products,
)


def test_rejects_duplicate_product_ids():
    products = generate_products()
    broken = list(products)
    broken[1] = replace(products[1], product_id=products[0].product_id)
    with pytest.raises(ValueError, match="duplicados"):
        validate_products(broken)


def test_rejects_invalid_product_category():
    products = generate_products()
    broken = [replace(products[0], category="inventado")] + products[1:]
    with pytest.raises(ValueError, match="categoria"):
        validate_products(broken)


def test_rejects_impossible_product_price():
    products = generate_products()
    broken = [replace(products[0], unit_price_eur=-1.0)] + products[1:]
    with pytest.raises(ValueError, match="precio imposible"):
        validate_products(broken)


def test_rejects_invalid_pharmacy_zone():
    pharmacies = generate_pharmacies()
    broken = [replace(pharmacies[0], zone="polar")] + pharmacies[1:]
    with pytest.raises(ValueError, match="zona"):
        validate_pharmacies(broken)


def test_rejects_duplicate_pharmacy_ids():
    pharmacies = generate_pharmacies()
    broken = list(pharmacies)
    broken[1] = replace(pharmacies[1], pharmacy_id=pharmacies[0].pharmacy_id)
    with pytest.raises(ValueError, match="duplicados"):
        validate_pharmacies(broken)


def test_rejects_impossible_temperature():
    config = GenerationConfig(seed=42, start_date=date(2024, 1, 1), num_years=2)
    factors = generate_external_factors(config)
    broken = [replace(factors[0], temperature_c=999.0)] + factors[1:]
    with pytest.raises(ValueError, match="temperatura imposible"):
        validate_external_factors(broken, expected_num_years=2)


def test_rejects_negative_precipitation():
    config = GenerationConfig(seed=42, start_date=date(2024, 1, 1), num_years=2)
    factors = generate_external_factors(config)
    broken = [replace(factors[0], precipitation_mm=-5.0)] + factors[1:]
    with pytest.raises(ValueError, match="precipitacion imposible"):
        validate_external_factors(broken, expected_num_years=2)


def test_rejects_duplicate_dates():
    config = GenerationConfig(seed=42, start_date=date(2024, 1, 1), num_years=2)
    factors = generate_external_factors(config)
    broken = [factors[0]] + factors
    with pytest.raises(ValueError, match="duplicadas"):
        validate_external_factors(broken, expected_num_years=2)


def test_rejects_gap_in_date_sequence():
    config = GenerationConfig(seed=42, start_date=date(2024, 1, 1), num_years=2)
    factors = generate_external_factors(config)
    broken = [factors[0]] + factors[2:]
    with pytest.raises(ValueError, match="hueco"):
        validate_external_factors(broken, expected_num_years=2)


def test_rejects_invalid_season_label():
    config = GenerationConfig(seed=42, start_date=date(2024, 1, 1), num_years=2)
    factors = generate_external_factors(config)
    broken = [replace(factors[0], season="monzon")] + factors[1:]
    with pytest.raises(ValueError, match="Temporada invalida|temporada invalida"):
        validate_external_factors(broken, expected_num_years=2)
