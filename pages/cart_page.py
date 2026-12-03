
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    ITEMS = (By.CLASS_NAME, "cart_item")
    NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT = (By.ID, "checkout")

    def product_names(self):
        self.wait_url("cart.html")
        return [item.text for item in self.elements(self.NAMES)]

    def remove_product(self, slug):
        self.wait_url("cart.html")
        self.click((By.ID, f"remove-{slug}"))

    def is_empty(self):
        return self.wait.until(
            lambda driver: len(driver.find_elements(*self.ITEMS)) == 0
        )

    def checkout(self):
        self.wait_url("cart.html")
        self.click(self.CHECKOUT)
        self.wait_url("checkout-step-one.html")
