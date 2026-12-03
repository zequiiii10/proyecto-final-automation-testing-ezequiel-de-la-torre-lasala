import pytest
from pages.inventory_page import InventoryPage
from utils.data_loader import load_data

pytestmark = pytest.mark.ui
DATA = load_data("login_data.json")


@pytest.mark.smoke
@pytest.mark.parametrize("case", DATA["valid"], ids=[c["username"] for c in DATA["valid"]])
def test_login_exitoso(driver, login_page, case):
    login_page.login(case["username"], case["password"])
    assert InventoryPage(driver).is_loaded()


@pytest.mark.parametrize("case", DATA["invalid"], ids=["password_invalida", "usuario_bloqueado", "usuario_vacio"])
def test_login_invalido(login_page, case):
    login_page.login(case["username"], case["password"])
    assert case["error"] in login_page.error_message()
    assert "inventory.html" not in login_page.driver.current_url
