"""Catalogo ficticio de farmacias de la Region de Murcia.

Los nombres de las farmacias son inventados. Los municipios son reales
(geografia publica de la Region de Murcia) unicamente para dar contexto
espacial verosimil a la demostracion; no se asocia ninguna farmacia real
a estos nombres.
"""

from __future__ import annotations

from dataclasses import dataclass

ZONES: tuple[str, ...] = ("urbana", "rural", "costera")

# Municipios de la Region de Murcia agrupados por zona. La clasificacion es
# aproximada y sirve solo para dar variedad geografica a los datos sinteticos.
_MUNICIPALITIES_BY_ZONE: dict[str, tuple[str, ...]] = {
    "urbana": (
        "Murcia",
        "Lorca",
        "Molina de Segura",
        "Alcantarilla",
        "Alhama de Murcia",
        "Totana",
        "Mula",
        "Cehegín",
        "Archena",
    ),
    "rural": (
        "Cieza",
        "Jumilla",
        "Yecla",
        "Caravaca de la Cruz",
        "Bullas",
        "Abanilla",
        "Fortuna",
        "Moratalla",
    ),
    "costera": (
        "Cartagena",
        "Águilas",
        "Mazarrón",
        "San Javier",
        "San Pedro del Pinatar",
        "Los Alcázares",
        "Torre Pacheco",
        "La Unión",
    ),
}


@dataclass(frozen=True)
class Pharmacy:
    """Farmacia ficticia del catalogo."""

    pharmacy_id: str
    name: str
    zone: str
    municipality: str


def generate_pharmacies() -> list[Pharmacy]:
    """Genera el catalogo fijo de 25 farmacias ficticias.

    Distribucion: 9 urbanas, 8 rurales y 8 costeras, una por municipio.
    No depende de una semilla: el catalogo es determinista para que otras
    tareas puedan referenciar los mismos identificadores de farmacia.
    """
    pharmacies: list[Pharmacy] = []
    counter = 1
    for zone in ZONES:
        for municipality in _MUNICIPALITIES_BY_ZONE[zone]:
            pharmacies.append(
                Pharmacy(
                    pharmacy_id=f"FAR-{counter:03d}",
                    name=f"Farmacia {municipality}",
                    zone=zone,
                    municipality=municipality,
                )
            )
            counter += 1
    return pharmacies
