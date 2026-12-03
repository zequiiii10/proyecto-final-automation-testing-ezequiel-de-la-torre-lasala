from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CartPage(BasePage):
    ITEMS = (By.CLASS_NAME, "cart_item")
    NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT = (By.ID, "checkout")

    def product_names(self):
        self.wait_url("cart.html")
        return [item.text for item in self.elements(self.NAMES)]

    def remove_product(self, slug):
        self.click((By.ID, f"remove-{slug}"))

    def is_empty(self):
        return self.wait.until(EC.invisibility_of_element_located(self.ITEMS))

    def checkout(self):
        self.click(self.CHECKOUT)
