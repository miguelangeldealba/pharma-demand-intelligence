"""Asignacion de temporada meteorologica a partir de la fecha.

Se usan limites de mes/dia fijos (aproximacion habitual de las estaciones
meteorologicas) en lugar de la fecha exacta del equinoccio/solsticio de
cada ano, suficiente para el proposito de esta demostracion.
"""

from __future__ import annotations

from datetime import date

SEASONS: tuple[str, ...] = ("invierno", "primavera", "verano", "otono")


def season_for_date(day: date) -> str:
    """Devuelve la temporada meteorologica correspondiente a una fecha."""
    month_day = (day.month, day.day)
    if month_day >= (12, 21) or month_day < (3, 21):
        return "invierno"
    if month_day < (6, 21):
        return "primavera"
    if month_day < (9, 23):
        return "verano"
    return "otono"
