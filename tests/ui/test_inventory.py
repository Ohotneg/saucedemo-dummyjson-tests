import pytest
import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage


@pytest.mark.ui
@allure.title("Отображение каталога товаров")
def test_inventory_page_displays_products(driver):
    login_page = LoginPage(driver)

    with allure.step("Авторизоваться под стандартным пользователем"):
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)

    with allure.step("Проверить заголовок каталога"):
        assert inventory_page.get_title() == "Products"

    with allure.step("Проверить количество товаров"):
        assert inventory_page.get_products_count() == 6


@pytest.mark.ui
@pytest.mark.parametrize(
    "option, sort_by_price, reverse",
    [
        ("az", False, False),
        ("za", False, True),
        ("lohi", True, False),
        ("hilo", True, True),
    ]
)
@allure.title("Сортировка товаров: {option}")
def test_products_sorting(driver, option, sort_by_price, reverse):
    login_page = LoginPage(driver)

    with allure.step("Авторизоваться под стандартным пользователем"):
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)

    with allure.step(f"Выбрать сортировку: {option}"):
        inventory_page.sort_products(option)

    with allure.step("Получить отсортированный список товаров"):
        if sort_by_price:
            actual = inventory_page.get_product_prices()
        else:
            actual = inventory_page.get_product_names()

    with allure.step("Проверить правильность сортировки"):
        expected = sorted(actual, reverse=reverse)
        assert actual == expected


@pytest.mark.ui
@allure.title("Открытие карточки товара")
def test_open_product_card(driver):
    login_page = LoginPage(driver)

    with allure.step("Авторизоваться под стандартным пользователем"):
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    product_name = inventory_page.get_product_names()[0]

    with allure.step(f"Открыть карточку товара: {product_name}"):
        inventory_page.open_product(product_name)

    product_page = ProductPage(driver)

    with allure.step("Проверить информацию о товаре"):
        assert product_page.get_product_name() == product_name
        assert product_page.get_product_description() != ""
        assert product_page.get_product_price() > 0


@pytest.mark.ui
@allure.title("Добавление товара в корзину")
def test_add_product_to_cart(driver):
    login_page = LoginPage(driver)

    with allure.step("Авторизоваться под стандартным пользователем"):
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    product_name = inventory_page.get_product_names()[0]

    with allure.step(f"Добавить товар в корзину: {product_name}"):
        inventory_page.add_product_to_cart(product_name)

    with allure.step("Проверить счётчик корзины"):
        assert inventory_page.get_cart_badge_count() == 1


@pytest.mark.ui
@allure.title("Проверка отображения товара в корзине")
def test_product_appears_in_cart(driver):
    login_page = LoginPage(driver)

    with allure.step("Авторизоваться под стандартным пользователем"):
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    product_name = inventory_page.get_product_names()[0]

    with allure.step(f"Добавить товар в корзину: {product_name}"):
        inventory_page.add_product_to_cart(product_name)
        inventory_page.open_cart()

    cart_page = CartPage(driver)

    with allure.step("Дождаться появления товара в корзине"):
        cart_page.wait_for_product(product_name)

    with allure.step("Проверить содержимое корзины"):
        assert cart_page.get_products_count() == 1
        assert cart_page.get_product_names() == [product_name]


@pytest.mark.ui
@allure.title("Удаление товара из корзины")
def test_remove_product_from_cart(driver):
    login_page = LoginPage(driver)

    with allure.step("Авторизоваться под стандартным пользователем"):
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    product_name = inventory_page.get_product_names()[0]

    with allure.step(f"Добавить товар в корзину: {product_name}"):
        inventory_page.add_product_to_cart(product_name)
        inventory_page.open_cart()

    cart_page = CartPage(driver)

    with allure.step(f"Удалить товар из корзины: {product_name}"):
        cart_page.remove_product(product_name)

    with allure.step("Проверить, что корзина пуста"):
        assert cart_page.get_products_count() == 0
