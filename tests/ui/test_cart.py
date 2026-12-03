import pytest
from pages.cart_page import CartPage
from utils.data_loader import load_data

pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_agregar_producto(driver, inventory):
    product = load_data("products.json")
    inventory.add_product(product["slug"])
    assert inventory.cart_count() == 1
    inventory.open_cart()
    assert product["name"] in CartPage(driver).product_names()


def test_eliminar_producto(driver, inventory):
    product = load_data("products.json")
    inventory.add_product(product["slug"])
    inventory.open_cart()
    cart = CartPage(driver)
    assert product["name"] in cart.product_names()
    cart.remove_product(product["slug"])
    assert cart.is_empty()
