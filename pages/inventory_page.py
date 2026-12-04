from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class InventoryPage:
    TITLE = (By.CLASS_NAME, "title")
    PRODUCTS = (By.CLASS_NAME, "inventory_item")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "button.btn_inventory")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver

        WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(self.PRODUCTS)
        )

    def get_title(self):
        return self.driver.find_element(*self.TITLE).text

    def get_products_count(self):
        return len(self.driver.find_elements(*self.PRODUCTS))

    def get_product_names(self):
        elements = self.driver.find_elements(*self.PRODUCT_NAMES)
        return [element.text for element in elements]

    def sort_products(self, option):
        dropdown = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.SORT_DROPDOWN)
        )
        Select(dropdown).select_by_value(option)

    def get_product_prices(self):
        elements = self.driver.find_elements(*self.PRODUCT_PRICES)
        return [
            float(element.text.replace("$", ""))
            for element in elements
        ]

    def open_product(self, product_name):
        elements = self.driver.find_elements(*self.PRODUCT_NAMES)

        for element in elements:
            if element.text == product_name:
                element.click()
                return

        raise ValueError(f"Product not found: {product_name}")

    def add_product_to_cart(self, product_name):
        products = self.driver.find_elements(*self.PRODUCTS)

        for product in products:
            name = product.find_element(
                *self.PRODUCT_NAMES
            ).text

            if name == product_name:
                product.find_element(
                    *self.ADD_TO_CART_BUTTONS
                ).click()
                return
        raise ValueError(f"Product not found: {product_name}")

    def get_cart_badge_count(self):
        badges = self.driver.find_elements(
            By.CLASS_NAME, "shopping_cart_badge"
        )
        return int(badges[0].text) if badges else 0

    def open_cart(self):
        self.driver.find_element(*self.CART_ICON).click()
