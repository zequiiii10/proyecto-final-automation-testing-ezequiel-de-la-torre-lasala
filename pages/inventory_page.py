from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, '[data-test="title"]')
    ITEMS = (By.CLASS_NAME, "inventory_item_name")
    PRICES = (By.CLASS_NAME, "inventory_item_price")
    SORT = (By.CSS_SELECTOR, '[data-test="product-sort-container"]')
    CART = (By.CLASS_NAME, "shopping_cart_link")
    BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def is_loaded(self):
        return self.wait_url("inventory.html") and self.text(self.TITLE) == "Products"

    def product_names(self):
        return [item.text for item in self.elements(self.ITEMS)]

    def add_product(self, slug):
        self.click((By.ID, f"add-to-cart-{slug}"))

    def cart_count(self):
        return int(self.text(self.BADGE))

    def open_cart(self):
        self.click(self.CART)

    def sort_low_to_high(self):
        Select(self.wait.until(EC.element_to_be_clickable(self.SORT))).select_by_value("lohi")
        self.wait.until(lambda d: self.prices() == sorted(self.prices()))

    def prices(self):
        return [float(item.text.replace("$", "")) for item in self.elements(self.PRICES)]
