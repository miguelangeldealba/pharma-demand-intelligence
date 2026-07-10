from pharma_demand.synthetic_data.products import CATEGORY_LABELS, generate_products
from pharma_demand.synthetic_data.validation import validate_products


def test_generates_twenty_products():
    products = generate_products()
    assert len(products) == 20


def test_products_span_five_categories_evenly():
    products = generate_products()
    categories = {p.category for p in products}
    assert categories == set(CATEGORY_LABELS.values())
    assert len(categories) == 5
    counts = {}
    for product in products:
        counts[product.category] = counts.get(product.category, 0) + 1
    assert all(count == 4 for count in counts.values())


def test_product_ids_are_unique_and_well_formed():
    products = generate_products()
    ids = [p.product_id for p in products]
    assert len(ids) == len(set(ids))
    assert all(pid.startswith("PRD-") for pid in ids)


def test_generation_is_deterministic():
    assert generate_products() == generate_products()


def test_valid_products_pass_validation():
    validate_products(generate_products())
