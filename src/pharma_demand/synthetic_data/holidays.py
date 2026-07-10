"""Calculo deterministico de festivos aplicables a la Region de Murcia.

Incluye festivos nacionales de fecha fija, el festivo movil de Semana Santa
(Jueves y Viernes Santo, calculados a partir del Domingo de Pascua) y el
festivo autonomico del 9 de junio (Dia de la Region de Murcia). No modela
traslados de festivos que caen en fin de semana, ya que no afecta al
objetivo de esta demostracion.
"""

from __future__ import annotations

from datetime import date, timedelta

_FIXED_HOLIDAYS_MONTH_DAY: tuple[tuple[int, int], ...] = (
    (1, 1),  # Ano Nuevo
    (1, 6),  # Epifania del Senor
    (5, 1),  # Fiesta del Trabajo
    (6, 9),  # Dia de la Region de Murcia
    (8, 15),  # Asuncion de la Virgen
    (10, 12),  # Fiesta Nacional de Espana
    (11, 1),  # Todos los Santos
    (12, 6),  # Dia de la Constitucion
    (12, 8),  # Inmaculada Concepcion
    (12, 25),  # Navidad
)


def _easter_sunday(year: int) -> date:
    """Domingo de Pascua para un ano dado (algoritmo de Meeus/Jones/Butcher)."""
    a = year % 19
    b = year // 100
    c = year % 100
    d = b // 4
    e = b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i = c // 4
    k = c % 4
    n = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * n) // 451
    month = (h + n - 7 * m + 114) // 31
    day = ((h + n - 7 * m + 114) % 31) + 1
    return date(year, month, day)


def holidays_for_year(year: int) -> set[date]:
    """Conjunto de fechas festivas para un ano concreto."""
    fixed = {date(year, month, day) for month, day in _FIXED_HOLIDAYS_MONTH_DAY}
    easter = _easter_sunday(year)
    good_friday = easter - timedelta(days=2)
    holy_thursday = easter - timedelta(days=3)
    return fixed | {good_friday, holy_thursday}


def holidays_for_years(start_year: int, end_year: int) -> set[date]:
    """Conjunto de fechas festivas para un rango de anos (ambos incluidos)."""
    all_holidays: set[date] = set()
    for year in range(start_year, end_year + 1):
        all_holidays |= holidays_for_year(year)
    return all_holidays
