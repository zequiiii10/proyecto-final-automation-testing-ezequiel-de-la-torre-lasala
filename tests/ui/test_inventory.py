import pytest
from utils.data_loader import load_data

pytestmark = pytest.mark.ui


def test_catalogo(inventory):
    data = load_data("products.json")
    names = inventory.product_names()
    assert len(names) == data["catalog_size"]
    assert data["name"] in names


def test_ordenar_por_precio(inventory):
    before = inventory.prices()
    inventory.sort_low_to_high()
    after = inventory.prices()
    assert len(after) == len(before)
    assert after == sorted(before)
