import logging
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def click(self, locator):
        logging.info("Clic en %s", locator)
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, value):
        logging.info("Completar campo %s", locator)
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(value)

    def text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def elements(self, locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def wait_url(self, suffix):
        return self.wait.until(EC.url_contains(suffix))
