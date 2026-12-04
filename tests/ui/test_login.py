import pytest
import allure
from pages.login_page import LoginPage


@pytest.mark.ui
@allure.title("Успешная авторизация пользователя")
def test_successful_login(driver):
    login_page = LoginPage(driver)

    with allure.step("Открыть страницу авторизации"):
        login_page.open()

    with allure.step("Ввести корректные учётные данные"):
        login_page.login("standard_user", "secret_sauce")

    with allure.step("Проверить переход в каталог товаров"):
        assert "inventory" in driver.current_url


@pytest.mark.ui
@allure.title("Авторизация с неверным паролем")
def test_login_with_wrong_password(driver):
    login_page = LoginPage(driver)

    with allure.step("Открыть страницу авторизации"):
        login_page.open()

    with allure.step("Ввести неверный пароль"):
        login_page.login("standard_user", "wrong_password")

    with allure.step("Проверить сообщение об ошибке"):
        assert (
                "Username and password do not match"
                in login_page.get_error_message()
        )


@pytest.mark.ui
@allure.title("Авторизация с несуществующим пользователем")
def test_login_with_nonexistent_user(driver):
    login_page = LoginPage(driver)

    with allure.step("Открыть страницу авторизации"):
        login_page.open()

    with allure.step("Ввести данные несуществующего пользователя"):
        login_page.login("unknown_user", "some_password")

    with allure.step("Проверить сообщение об ошибке"):
        assert (
                "Username and password do not match"
                in login_page.get_error_message()
        )
