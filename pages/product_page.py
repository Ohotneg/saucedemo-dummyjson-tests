from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class ProductPage:
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_details_name")
    PRODUCT_DESCRIPTION = (By.CLASS_NAME, "inventory_details_desc")
    PRODUCT_PRICE = (By.CLASS_NAME, "inventory_details_price")
    BACK_BUTTON = (By.ID, "back-to-products")

    def __init__(self, driver):
        self.driver = driver

        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.PRODUCT_NAME)
        )

    def get_product_name(self):
        return self.driver.find_element(*self.PRODUCT_NAME).text

    def get_product_description(self):
        return self.driver.find_element(*self.PRODUCT_DESCRIPTION).text

    def get_product_price(self):
        return float(
            self.driver.find_element(*self.PRODUCT_PRICE).text.replace("$", "")
        )

    def go_back(self):
        self.driver.find_element(*self.BACK_BUTTON).click()
