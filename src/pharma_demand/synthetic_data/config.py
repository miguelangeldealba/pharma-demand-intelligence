"""Configuracion de la generacion de datos sinteticos."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date

DEFAULT_SEED = 42
DEFAULT_START_DATE = date(2024, 1, 1)
DEFAULT_NUM_YEARS = 2


@dataclass(frozen=True)
class GenerationConfig:
    """Parametros reproducibles para la generacion de datos sinteticos.

    La semilla controla unicamente los componentes aleatorios (factores
    externos). El catalogo de productos y farmacias es una lista fija,
    por lo que no depende de la semilla.
    """

    seed: int = DEFAULT_SEED
    start_date: date = DEFAULT_START_DATE
    num_years: int = DEFAULT_NUM_YEARS

    def __post_init__(self) -> None:
        if self.num_years <= 0:
            raise ValueError("num_years debe ser un entero positivo")
        if self.start_date.month != 1 or self.start_date.day != 1:
            raise ValueError(
                "start_date debe ser el 1 de enero de un ano, para generar anos completos"
            )

    @property
    def end_date(self) -> date:
        return date(self.start_date.year + self.num_years - 1, 12, 31)
