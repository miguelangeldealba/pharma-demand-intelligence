"""Catalogo ficticio de productos farmaceuticos.

Los nombres de los productos son inventados para esta demostracion y no
corresponden a ningun medicamento ni marca real.
"""

from __future__ import annotations

from dataclasses import dataclass

CATEGORIES: tuple[str, ...] = (
    "antialergicos",
    "antigripales",
    "proteccion solar",
    "digestivos",
    "analgesicos",
)

# Los nombres de categoria se muestran con tilde; internamente se usan sin
# tilde en CATEGORIES para simplificar comparaciones. Este mapa conserva la
# forma legible usada en los datos generados.
CATEGORY_LABELS: dict[str, str] = {
    "antialergicos": "antialérgicos",
    "antigripales": "antigripales",
    "proteccion solar": "protección solar",
    "digestivos": "digestivos",
    "analgesicos": "analgésicos",
}


@dataclass(frozen=True)
class Product:
    """Producto ficticio del catalogo."""

    product_id: str
    name: str
    category: str
    unit_price_eur: float


# Catalogo fijo: 4 productos ficticios por cada una de las 5 categorias (20 en total).
_PRODUCT_NAMES_BY_CATEGORY: dict[str, tuple[str, ...]] = {
    "antialérgicos": (
        "Alerfren 10mg",
        "Rinocalma Comprimidos",
        "Histaclor Jarabe",
        "Nasolen Spray",
    ),
    "antigripales": (
        "Gripafast Sobres",
        "Termolyn 500mg",
        "Bronquil Jarabe",
        "Catarrex Comprimidos",
    ),
    "protección solar": (
        "Solmax SPF50 Crema",
        "Bronceel SPF30 Locion",
        "Umbraluz SPF50+ Facial",
        "Playasol SPF20 Spray",
    ),
    "digestivos": (
        "Digestron Comprimidos",
        "Gastrolim Sobres",
        "Enzimax Capsulas",
        "Bilifresh Gotas",
    ),
    "analgésicos": (
        "Dolorfin 500mg",
        "Cefalyn 400mg",
        "Artrolib Comprimidos",
        "Muscoflex Gel",
    ),
}


def generate_products() -> list[Product]:
    """Genera el catalogo fijo de 20 productos ficticios en 5 categorias.

    No depende de una semilla: el catalogo es determinista por diseno para
    que otras tareas (T-002, T-003) puedan referenciar los mismos
    identificadores de producto de forma estable.
    """
    products: list[Product] = []
    counter = 1
    for category in CATEGORIES:
        label = CATEGORY_LABELS[category]
        for index, name in enumerate(_PRODUCT_NAMES_BY_CATEGORY[label]):
            base_price = 3.5 + (counter % 7) * 1.75 + index * 0.4
            products.append(
                Product(
                    product_id=f"PRD-{counter:03d}",
                    name=name,
                    category=label,
                    unit_price_eur=round(base_price, 2),
                )
            )
            counter += 1
    return products
