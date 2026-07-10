"""Factores externos diarios sinteticos para la Region de Murcia.

Los valores se generan con un modelo estacional simple (variacion suave a
lo largo del ano) mas ruido aleatorio controlado por semilla. No proceden
de ninguna fuente meteorologica real; son unicamente verosimiles para un
clima mediterraneo semiarido como el de la Region de Murcia.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from datetime import date, timedelta

from pharma_demand.synthetic_data.config import GenerationConfig
from pharma_demand.synthetic_data.holidays import holidays_for_years
from pharma_demand.synthetic_data.seasons import season_for_date

# Bandas de validez fisicamente razonables para Murcia (usadas tambien en validacion).
TEMPERATURE_MIN_C = -5.0
TEMPERATURE_MAX_C = 45.0
PRECIPITATION_MIN_MM = 0.0
PRECIPITATION_MAX_MM = 120.0
UV_INDEX_MIN = 0
UV_INDEX_MAX = 11
POLLEN_LEVEL_MIN = 0
POLLEN_LEVEL_MAX = 5

_PEAK_DAY_OF_YEAR = 202  # aproximadamente 21 de julio, pico termico anual
_ANNUAL_MEAN_TEMP_C = 18.0
_ANNUAL_TEMP_AMPLITUDE_C = 10.5


@dataclass(frozen=True)
class DailyExternalFactors:
    """Factores externos de un dia concreto."""

    day: date
    temperature_c: float
    precipitation_mm: float
    uv_index: int
    pollen_level: int
    is_holiday: bool
    season: str


def _seasonal_factor(day_of_year: int, days_in_year: int) -> float:
    """Factor en [-1, 1] con pico en verano y valle en invierno."""
    return math.cos(2 * math.pi * (day_of_year - _PEAK_DAY_OF_YEAR) / days_in_year)


def _rain_probability_for_month(month: int) -> float:
    """Probabilidad diaria de lluvia por mes (clima semiarido: seco en verano)."""
    probabilities = {
        1: 0.16, 2: 0.14, 3: 0.13, 4: 0.14, 5: 0.12, 6: 0.05,
        7: 0.02, 8: 0.03, 9: 0.09, 10: 0.16, 11: 0.17, 12: 0.16,
    }
    return probabilities[month]


def _pollen_base_for_month(month: int) -> float:
    """Nivel base de polen (0-5) por mes: pico en primavera."""
    bases = {
        1: 0.5, 2: 1.0, 3: 2.5, 4: 4.0, 5: 4.5, 6: 3.0,
        7: 1.5, 8: 1.0, 9: 1.0, 10: 0.8, 11: 0.5, 12: 0.4,
    }
    return bases[month]


def _clamp(value: float, minimum: float, maximum: float) -> float:
    return max(minimum, min(maximum, value))


def _iter_dates(start: date, end: date):
    current = start
    one_day = timedelta(days=1)
    while current <= end:
        yield current
        current += one_day


def generate_external_factors(config: GenerationConfig) -> list[DailyExternalFactors]:
    """Genera factores externos diarios reproducibles para el rango configurado."""
    rng = random.Random(config.seed)
    holidays = holidays_for_years(config.start_date.year, config.end_date.year)

    results: list[DailyExternalFactors] = []
    for day in _iter_dates(config.start_date, config.end_date):
        days_in_year = 366 if _is_leap_year(day.year) else 365
        seasonal = _seasonal_factor(day.timetuple().tm_yday, days_in_year)

        temperature = (
            _ANNUAL_MEAN_TEMP_C
            + _ANNUAL_TEMP_AMPLITUDE_C * seasonal
            + rng.gauss(0.0, 1.5)
        )
        temperature = _clamp(temperature, TEMPERATURE_MIN_C, TEMPERATURE_MAX_C)

        rain_probability = _rain_probability_for_month(day.month)
        precipitation = rng.expovariate(1 / 6.0) if rng.random() < rain_probability else 0.0
        precipitation = _clamp(precipitation, PRECIPITATION_MIN_MM, PRECIPITATION_MAX_MM)

        uv_base = 5.5 + 5.0 * seasonal
        if precipitation > 0:
            uv_base -= 2.0
        uv_index = round(_clamp(uv_base + rng.gauss(0.0, 0.6), UV_INDEX_MIN, UV_INDEX_MAX))

        pollen_base = _pollen_base_for_month(day.month)
        if precipitation > 0:
            pollen_base -= 0.8
        pollen_level = round(
            _clamp(pollen_base + rng.gauss(0.0, 0.5), POLLEN_LEVEL_MIN, POLLEN_LEVEL_MAX)
        )

        results.append(
            DailyExternalFactors(
                day=day,
                temperature_c=round(temperature, 1),
                precipitation_mm=round(precipitation, 1),
                uv_index=int(uv_index),
                pollen_level=int(pollen_level),
                is_holiday=day in holidays,
                season=season_for_date(day),
            )
        )
    return results


def _is_leap_year(year: int) -> bool:
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
