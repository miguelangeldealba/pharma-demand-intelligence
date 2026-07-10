from pharma_demand.synthetic_data.pharmacies import ZONES, generate_pharmacies
from pharma_demand.synthetic_data.validation import validate_pharmacies


def test_generates_twenty_five_pharmacies():
    pharmacies = generate_pharmacies()
    assert len(pharmacies) == 25


def test_pharmacies_cover_all_zones():
    pharmacies = generate_pharmacies()
    zones = {p.zone for p in pharmacies}
    assert zones == set(ZONES)


def test_pharmacy_ids_are_unique_and_well_formed():
    pharmacies = generate_pharmacies()
    ids = [p.pharmacy_id for p in pharmacies]
    assert len(ids) == len(set(ids))
    assert all(pid.startswith("FAR-") for pid in ids)


def test_generation_is_deterministic():
    assert generate_pharmacies() == generate_pharmacies()


def test_valid_pharmacies_pass_validation():
    validate_pharmacies(generate_pharmacies())
