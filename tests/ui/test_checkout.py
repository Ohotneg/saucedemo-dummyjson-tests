import pytest
import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.mark.ui
@allure.title("Проверка обязательных полей оформления заказа")
def test_checkout_required_fields(driver):
    login_page = LoginPage(driver)

    with allure.step("Авторизоваться"):
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

    with allure.step("Добавить товар в корзину"):
        inventory_page = InventoryPage(driver)
        product_name = inventory_page.get_product_names()[0]
        inventory_page.add_product_to_cart(product_name)
        inventory_page.open_cart()

    with allure.step("Перейти к оформлению заказа"):
        cart_page = CartPage(driver)
        cart_page.checkout()

    with allure.step("Продолжить оформление без заполнения полей"):
        checkout_page = CheckoutPage(driver)
        checkout_page.continue_checkout()

    with allure.step("Проверить сообщение об обязательном поле"):
        assert "First Name is required" in checkout_page.get_error_message()


@pytest.mark.ui
@allure.title("Успешное оформление заказа")
def test_successful_checkout(driver):
    login_page = LoginPage(driver)

    with allure.step("Авторизоваться"):
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

    with allure.step("Добавить товар в корзину"):
        inventory_page = InventoryPage(driver)
        product_name = inventory_page.get_product_names()[0]
        inventory_page.add_product_to_cart(product_name)
        inventory_page.open_cart()

    with allure.step("Перейти к оформлению заказа"):
        cart_page = CartPage(driver)
        cart_page.checkout()

    with allure.step("Заполнить данные покупателя"):
        checkout_page = CheckoutPage(driver)
        checkout_page.fill_form(
            first_name="Ivan",
            last_name="Ivanov",
            postal_code="123456"
        )

    with allure.step("Перейти к проверке заказа"):
        checkout_page.continue_checkout()
        assert "checkout-step-two" in driver.current_url

    with allure.step("Завершить оформление заказа"):
        checkout_page.finish_checkout()

    with allure.step("Проверить успешное оформление"):
        assert "checkout-complete" in driver.current_url
        assert "Thank you for your order!" in driver.page_source

    with allure.step("Вернуться в каталог товаров"):
        checkout_page.back_home()
        assert "inventory" in driver.current_url
