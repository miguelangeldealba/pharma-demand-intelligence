from datetime import date

from pharma_demand.synthetic_data.config import GenerationConfig
from pharma_demand.synthetic_data.external_factors import generate_external_factors
from pharma_demand.synthetic_data.validation import validate_external_factors


def test_generates_two_full_years():
    config = GenerationConfig(seed=1, start_date=date(2024, 1, 1), num_years=2)
    factors = generate_external_factors(config)
    # 2024 es bisiesto (366 dias) + 2025 (365 dias) = 731 dias
    assert len(factors) == 366 + 365
    assert factors[0].day == date(2024, 1, 1)
    assert factors[-1].day == date(2025, 12, 31)


def test_same_seed_is_reproducible():
    config = GenerationConfig(seed=7, start_date=date(2024, 1, 1), num_years=2)
    first = generate_external_factors(config)
    second = generate_external_factors(config)
    assert first == second


def test_different_seed_changes_values():
    config_a = GenerationConfig(seed=1, start_date=date(2024, 1, 1), num_years=2)
    config_b = GenerationConfig(seed=2, start_date=date(2024, 1, 1), num_years=2)
    values_a = [f.temperature_c for f in generate_external_factors(config_a)]
    values_b = [f.temperature_c for f in generate_external_factors(config_b)]
    assert values_a != values_b


def test_generated_factors_pass_validation():
    config = GenerationConfig(seed=42, start_date=date(2024, 1, 1), num_years=2)
    factors = generate_external_factors(config)
    validate_external_factors(factors, expected_num_years=2)


def test_known_national_holidays_are_flagged():
    config = GenerationConfig(seed=42, start_date=date(2024, 1, 1), num_years=2)
    factors = generate_external_factors(config)
    by_date = {f.day: f for f in factors}
    assert by_date[date(2024, 1, 1)].is_holiday is True
    assert by_date[date(2024, 12, 25)].is_holiday is True
    assert by_date[date(2024, 6, 9)].is_holiday is True  # Dia de la Region de Murcia
    assert by_date[date(2024, 6, 10)].is_holiday is False


def test_summer_is_warmer_than_winter_on_average():
    config = GenerationConfig(seed=42, start_date=date(2024, 1, 1), num_years=2)
    factors = generate_external_factors(config)
    winter_temps = [f.temperature_c for f in factors if f.season == "invierno"]
    summer_temps = [f.temperature_c for f in factors if f.season == "verano"]
    assert (sum(summer_temps) / len(summer_temps)) > (sum(winter_temps) / len(winter_temps))
