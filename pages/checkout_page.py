from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutInformationPage(BasePage):
    def fill_information(self, first_name, last_name, postal_code):
        self.type_text((By.ID, "first-name"), first_name)
        self.type_text((By.ID, "last-name"), last_name)
        self.type_text((By.ID, "postal-code"), postal_code)
        self.click((By.ID, "continue"))


class CheckoutOverviewPage(BasePage):
    def product_names(self):
        self.wait_url("checkout-step-two.html")
        return [item.text for item in self.elements((By.CLASS_NAME, "inventory_item_name"))]

    def finish(self):
        self.click((By.ID, "finish"))


class CheckoutCompletePage(BasePage):
    def confirmation(self):
        self.wait_url("checkout-complete.html")
        return self.text((By.CLASS_NAME, "complete-header"))
