import csv
from datetime import date
from pathlib import Path

from pharma_demand.synthetic_data.config import GenerationConfig
from pharma_demand.synthetic_data.generate import generate_all, write_datasets


def test_generate_all_returns_valid_datasets():
    config = GenerationConfig(seed=42, start_date=date(2024, 1, 1), num_years=2)
    products, pharmacies, external_factors = generate_all(config)
    assert len(products) == 20
    assert len(pharmacies) == 25
    assert len(external_factors) == 366 + 365


def test_write_datasets_creates_expected_csv_files(tmp_path: Path):
    config = GenerationConfig(seed=42, start_date=date(2024, 1, 1), num_years=2)
    products, pharmacies, external_factors = generate_all(config)

    write_datasets(products, pharmacies, external_factors, tmp_path)

    products_path = tmp_path / "products.csv"
    pharmacies_path = tmp_path / "pharmacies.csv"
    factors_path = tmp_path / "external_factors.csv"
    assert products_path.exists()
    assert pharmacies_path.exists()
    assert factors_path.exists()

    with products_path.open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 20
    assert set(rows[0].keys()) == {"product_id", "name", "category", "unit_price_eur"}

    with pharmacies_path.open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 25
    assert set(rows[0].keys()) == {"pharmacy_id", "name", "zone", "municipality"}

    with factors_path.open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 366 + 365
    assert set(rows[0].keys()) == {
        "date",
        "temperature_c",
        "precipitation_mm",
        "uv_index",
        "pollen_level",
        "is_holiday",
        "season",
    }
