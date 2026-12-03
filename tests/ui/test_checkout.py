import pytest
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutInformationPage, CheckoutOverviewPage, CheckoutCompletePage
from utils.data_loader import load_data

pytestmark = pytest.mark.ui


@pytest.mark.smoke
def test_checkout_completo(driver, inventory):
    product = load_data("products.json")
    inventory.add_product(product["slug"])
    inventory.open_cart()
    CartPage(driver).checkout()
    CheckoutInformationPage(driver).fill_information(**load_data("checkout_data.json"))
    overview = CheckoutOverviewPage(driver)
    assert product["name"] in overview.product_names()
    overview.finish()
    assert CheckoutCompletePage(driver).confirmation() == "Thank you for your order!"
