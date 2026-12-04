from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "button.cart_button")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver

    def get_products_count(self):
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def get_product_names(self):
        return self.driver.execute_script(
            """
            return Array.from(
                document.querySelectorAll('.inventory_item_name')
            ).map(element => element.textContent.trim());
            """
        )

    def remove_product(self, product_name):
        items = self.driver.find_elements(*self.CART_ITEMS)

        for item in items:
            name = item.find_element(*self.PRODUCT_NAMES).text

            if name == product_name:
                item.find_element(*self.REMOVE_BUTTONS).click()
                return

        raise ValueError(f"Product not found in cart: {product_name}")

    def continue_shopping(self):
        self.driver.find_element(
            *self.CONTINUE_SHOPPING_BUTTON
        ).click()

    def wait_for_product(self, product_name):
        WebDriverWait(self.driver, 10).until(
            lambda driver: (
                    product_name in self.get_product_names()
                    and len(driver.find_elements(*self.CART_ITEMS)) > 0
            )
        )

    def checkout(self):
        button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        )
        button.click()
